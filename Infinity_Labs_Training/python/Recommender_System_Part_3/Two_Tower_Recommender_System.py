"""
Movies Recommendation System - Stage 1: Two Tower Model.
Author: Afik Yarimi
Date: 27/01/2026
Description:
Stage 1 in Recommendation system - the model optimize embedded users and movies using Two Tower model based on Contrastive Learning.
The embedding's main purpose is the retrieval of relevant movies for each user in efficient time (FAISS).
Loss Function: CosineEmbeddingLoss (PyTorch loss function) - similar to Contrastive Loss.
Optimizer: Adam.
Target Labels: 1 if ratings >= 4 else -1.
Infinity Labs R&D
"""

import torch
import torch.nn as nn
import torch.optim as optim
import Pull_MovieLens_Tables
import pandas as pd
import numpy as np
import pickle
import torch.nn.functional as F
from torch.utils.data import TensorDataset, DataLoader
import faiss
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, MultiLabelBinarizer
from sklearn import set_config
from sklearn.metrics import ndcg_score


def pull_ml_tables():
    """
    Pull MovieLens Tables from SQL.
    """
    ml_1m_tables = Pull_MovieLens_Tables.pull_ml_tables()
    ratings = ml_1m_tables['Ratings']
    movies = ml_1m_tables['Movies']
    users = ml_1m_tables['Users']
    return ratings, movies, users

def movies_genres_mlb(movies):
    """
    Define Multi-Label Binarizer to One-Hot Encoding movie's genres & Saving it.
    Return the movies table after MLB transformation to the genres.
    """
    genre_series = movies['Genres'].str.split('|')
    mlb = MultiLabelBinarizer()
    mlb.fit(genre_series)
    X_genres = mlb.transform(genre_series)
    genres_lst = list(mlb.classes_)
    genre_df = pd.DataFrame(X_genres, columns=genres_lst, index=movies.index)
    genre_df = genre_df.join(movies['MovieID'])
    movies = pd.merge(movies, genre_df, how='inner', on='MovieID')
    movies.drop('Genres', axis=1, inplace=True)
    with open("mlb.pkl", "wb") as f:
        pickle.dump(mlb, f)
    return movies

def merge_tables(ratings, movies, users):
    """
    Return merged ratings table.
    """
    data = pd.merge(ratings, users, how='inner', on='UserID')
    data = pd.merge(data, movies, how='inner', on='MovieID')
    print(data.sample(3))
    return data

def get_user_item_ratings_table(ratings, movies, users):
    """
    Return user item ratings table after MLB.
    """
    data = pd.merge(ratings, users, how='inner', on='UserID')
    data = pd.merge(data, movies, how='inner', on='MovieID')
    return data

def user_time_train_test_split(df, test_size=0.2):
    """
    Split df into train and test sets, for each user, based on timestamp.
    Return train and test sets.
    """
    train_idx, test_idx = [], []
    for _, group in df.groupby("UserID"):
        group_sorted = group.sort_values("Timestamp")
        train_size = int(len(group_sorted) * (1 - test_size))
        train_idx.extend(group_sorted.index[:train_size])
        test_idx.extend(group_sorted.index[train_size:])
    return df.loc[train_idx].reset_index(drop=True), df.loc[test_idx].reset_index(drop=True)

class TwoTower(nn.Module):
    """
    Two Tower Recommender System, used to find similarity between users and movies.
    Its main purpose is the retrieval of relevant movies for each user in efficient time (FAISS).
    """
    def __init__(self,num_users, num_movies, id_embed_dim=32, final_embed_dim=64, margin=0.2, lr=1e-3, epochs=20, batch_size=64):
        super(TwoTower, self).__init__()
        # self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.device = torch.device("cpu")
        self.epochs = epochs
        self.batch_size = batch_size
        self.num_users = num_users
        self.num_movies = num_movies
        self.user_id_emb = nn.Embedding(num_users, id_embed_dim)
        self.movie_id_emb = nn.Embedding(num_movies, id_embed_dim)
        self.final_embed_dim = final_embed_dim
        self.margin = margin
        self.lr = lr
        self.user_tower = None
        self.movie_tower = None
        with open("user_preprocessor.pkl", "rb") as file:
            self.user_preprocessor = pickle.load(file)
        with open("mlb.pkl", "rb") as file:
            self.mlb_movies = pickle.load(file)

    def _init_towers(self, num_user_features, num_movie_features):
        """
        Definition and the initialization of the user & movie tower.
        """
        self.user_tower = nn.Sequential(
            nn.Linear(num_user_features, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, self.final_embed_dim),
        )
        self.movie_tower = nn.Sequential(
            nn.Linear(num_movie_features, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, self.final_embed_dim),
        )
        self.user_tower.to(self.device)
        self.movie_tower.to(self.device)
        self.loss_func = nn.CosineEmbeddingLoss(margin=self.margin)
        self.optimizer = optim.Adam(self.parameters(), lr=self.lr, weight_decay=1e-8)

    def fit(self, X, y):
        """
        Training the Two-Tower, X is DF includes users and movies columns.
        y is the target label - 1 if rating >= 4 else -1.
        """
        self.train()
        self.to(self.device)
        users_id, users_feat, movies_id, movies_feat, num_user_cols, num_movie_cols = self._preprocess(X)
        if self.user_tower is None or self.movie_tower is None:
            self._init_towers(num_user_cols, num_movie_cols)
        y_tensor = torch.tensor(y.values, dtype=torch.float32).to(self.device)
        dataset = TensorDataset(users_id, users_feat, movies_id, movies_feat, y_tensor)
        dataloader = DataLoader(dataset, batch_size=self.batch_size, shuffle=True)
        loss_func = self.loss_func
        optimizer = self.optimizer
        epochs = self.epochs
        for epoch in range(epochs):
            total_loss = 0.0
            for batch_user_id, batch_user_feat, batch_movie_id, batch_movie_feat, batch_y in dataloader:
                optimizer.zero_grad()
                user_emb, movie_emb = self.forward(batch_user_id, batch_user_feat, batch_movie_id, batch_movie_feat)
                user_emb_norm = F.normalize(user_emb, dim=1)
                movie_emb_norm = F.normalize(movie_emb, dim=1)
                loss = loss_func(user_emb_norm, movie_emb_norm, batch_y)
                total_loss += loss.item()
                loss.backward()
                optimizer.step()
            avg_loss = total_loss / len(dataloader)
            print(f"Epoch {epoch + 1}/{epochs} | Loss: {avg_loss:.4f}")

    def forward(self, user_id, user_feat, movie_id, movie_feat):
        user_emb = self.user_id_emb(user_id)
        movie_emb = self.movie_id_emb(movie_id)
        user_input = torch.cat([user_emb, user_feat], dim=1)
        movie_input = torch.cat([movie_emb, movie_feat], dim=1)
        encoded_user = self.user_tower(user_input)
        encoded_movie = self.movie_tower(movie_input)
        return encoded_user, encoded_movie

    def transform(self, X):
        """
        Transform users and movies to the embedded dimension from raw features - X.
        """
        self.eval()
        users_id, users_feat, movies_id, movies_feat, _, _ = self._preprocess(X)
        with torch.no_grad():
            user_emb, movie_emb = self.forward(users_id, users_feat, movies_id, movies_feat)
            user_emb = F.normalize(user_emb, dim=1)
            movie_emb = F.normalize(movie_emb, dim=1)
        return user_emb, movie_emb

    def _preprocess(self, data_df):
        """
        Return user IDs and side features as tensors, movie IDs and side features as tensors.
        """
        users_cols = ["UserID", "Gender", "Age", "Occupation"]
        users_df, movies_df = data_df[users_cols], data_df.drop(columns=users_cols)
        users_id, users_feat = self._preprocess_users(users_df)
        movies_id, movies_feat = self._preprocess_movies(movies_df)
        num_user_cols = users_feat.shape[1] + self.user_id_emb.embedding_dim
        num_movie_cols = movies_feat.shape[1] + self.movie_id_emb.embedding_dim
        return users_id, users_feat, movies_id, movies_feat, num_user_cols, num_movie_cols

    def _preprocess_users(self, users_df):
        """
        Gets users DF and returns numpy arrays of the users id, and the user's side features after OHE encoding.
        """
        users_df = self.user_preprocessor.transform(users_df)
        user_id = torch.tensor(users_df["remainder__UserID"].values, dtype=torch.long)
        user_feat = torch.tensor(users_df.drop(columns=["remainder__UserID"]).values, dtype=torch.float32)
        return user_id, user_feat

    def _preprocess_movies(self, movies_df):
        """
        Gets movies DF and returns numpy arrays of the movies id, and the movie's side features.
        """
        movies_id_df, movies_feat_df = movies_df["MovieID"], movies_df.drop(columns=["MovieID"])
        genre_series = movies_feat_df['Genres'].str.split('|')
        X_genres = self.mlb_movies.transform(genre_series)
        genres_lst = list(self.mlb_movies.classes_)
        genre_df = pd.DataFrame(X_genres, columns=genres_lst, index=movies_df.index)
        movies_id = torch.tensor(movies_id_df.values, dtype=torch.long)
        movies_feat = torch.tensor(genre_df.values, dtype=torch.float32)
        return movies_id, movies_feat

    def transform_users(self, users):
        self.eval()
        with torch.no_grad():
            user_id, user_feat = self._preprocess_users(users)
            user_emb = self.user_id_emb(user_id)
            user_input = torch.cat([user_emb, user_feat], dim=1)
            user_vec = self.user_tower(user_input)
            user_vec = F.normalize(user_vec, dim=1)
        return user_vec.cpu().numpy()

def train_val_test_split(user_movie_df):
    """
    Training & Validation & Test split, and drops irrelevant columns.
    """
    user_movie_df["LovedMovie"] = user_movie_df["Rating"].apply(lambda y: 1 if y >= 4 else -1)
    train_df, val_test_df = user_time_train_test_split(user_movie_df, test_size=0.3)
    val_df, test_df = user_time_train_test_split(val_test_df, test_size=0.5)
    cols_to_drop = ["Timestamp"]
    train_df.drop(columns=cols_to_drop, inplace=True)
    val_df.drop(columns=cols_to_drop, inplace=True)
    test_df.drop(columns=cols_to_drop, inplace=True)
    return train_df, val_df, test_df

def reindex_users_movies_ids(ratings, movies, users):
    """
    Reindex users and movies ids to fit nn.Embedding.
    Returns the number of users and movies, and users and movies ids maps.
    """
    unique_user_ids = sorted(users["UserID"].unique())
    user_id_map = {old: new for new, old in enumerate(unique_user_ids)}
    users["UserID"] = users["UserID"].map(user_id_map)
    unique_movie_ids = sorted(movies["MovieID"].unique())
    movie_id_map = {old: new for new, old in enumerate(unique_movie_ids)}
    movies["MovieID"] = movies["MovieID"].map(movie_id_map)
    ratings["UserID"] = ratings["UserID"].map(user_id_map)
    ratings["MovieID"] = ratings["MovieID"].map(movie_id_map)
    num_users = len(unique_user_ids)
    num_movies = len(unique_movie_ids)
    return num_users, num_movies, user_id_map, movie_id_map

def encode_all_movies(two_tower, movies_df):
    """
    Encodes all movies based on the movie
    """
    two_tower.eval()
    with torch.no_grad():
        movie_ids, movie_feat = two_tower._preprocess_movies(movies_df)
        movie_emb = two_tower.movie_id_emb(movie_ids)
        movie_input = torch.cat([movie_emb, movie_feat], dim=1)
        movie_vecs = two_tower.movie_tower(movie_input)
        movie_vecs = F.normalize(movie_vecs, dim=1)
    return movie_vecs.cpu().numpy()

def encode_user(two_tower, user_row_df):
    """
    Encode user using the two tower model.
    """
    two_tower.eval()
    with torch.no_grad():
        user_id, user_feat = two_tower._preprocess_users(user_row_df)
        user_emb = two_tower.user_id_emb(user_id)
        user_input = torch.cat([user_emb, user_feat], dim=1)
        user_vec = two_tower.user_tower(user_input)
        user_vec = F.normalize(user_vec, dim=1)
    return user_vec.cpu().numpy()

def create_faiss(two_tower, movies_df):
    """
    Create FAISS Index - brute force search based on Inner Product.
    """
    movie_vecs = encode_all_movies(two_tower, movies_df)
    d = movie_vecs.shape[1]
    faiss_index = faiss.IndexFlatIP(d)
    faiss_index.add(movie_vecs)
    return faiss_index

def recall_at_k(two_tower, faiss_index, test_df, K=10):
    """
    Returns the recalls
    """
    recalls = []
    users_cols = ["UserID", "Gender", "Age", "Occupation"]
    for user_id, group in test_df.groupby("UserID"):
        loved_movies = set(group[group["LovedMovie"] == 1]["MovieID"].values)
        if len(loved_movies) == 0:
            continue
        user_features = group[users_cols].iloc[[0]]
        user_vec = two_tower.transform_users(user_features)
        distances, indices = faiss_index.search(user_vec, K)
        retrieved_movies = set(indices[0])
        hits = len(retrieved_movies & loved_movies)
        recall = hits / len(loved_movies)
        recalls.append(recall)
    return recalls, np.mean(recalls), np.std(recalls)

def ohe_users(users):
    """
    SKLearn's One Hot Encoder to the relevant categories of users tables.
    """
    set_config(transform_output="pandas")
    cat_cols = ["Gender", "Occupation", "Age"]
    user_preprocessor = ColumnTransformer(transformers=[("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols)], remainder="passthrough")
    user_preprocessor.fit(users)
    with open("user_preprocessor.pkl", "wb") as f:
        pickle.dump(user_preprocessor, f)
    return user_preprocessor

def evaluate_two_tower_ndcg(two_tower, test_df, k=10, min_ratings=5):
    two_tower.eval()
    ndcg_values = []
    with torch.no_grad():
        users_id, users_feat, movies_id, movies_feat, _, _ = two_tower._preprocess(test_df)
        user_emb = two_tower.user_id_emb(users_id)
        user_vecs = two_tower.user_tower(torch.cat([user_emb, users_feat], dim=1))
        movie_emb = two_tower.movie_id_emb(movies_id)
        movie_vecs = two_tower.movie_tower(torch.cat([movie_emb, movies_feat], dim=1))
        user_vecs = F.normalize(user_vecs, dim=1)
        movie_vecs = F.normalize(movie_vecs, dim=1)
        scores = torch.sum(user_vecs * movie_vecs, dim=1).cpu().numpy()
    eval_df = test_df[['UserID', 'Rating']].copy()
    eval_df['Similiarity'] = scores
    grouped = eval_df.groupby('UserID')
    for user_id, group in grouped:
        if len(group) < min_ratings:
            continue
        true_relevance = np.asarray([group['Rating'].values])
        predicted_scores = np.asarray([group['Similiarity'].values])
        val = ndcg_score(true_relevance, predicted_scores, k=k)
        ndcg_values.append(val)
    return np.mean(ndcg_values)

def train_two_tower(train_df, num_users, num_movies):
    X_train, y_train_label, y_train_rating = train_df.drop(columns=["LovedMovie", "Rating"]), train_df["LovedMovie"], train_df["Rating"]
    two_tower = TwoTower(num_users=num_users, num_movies=num_movies, margin=0.4, final_embed_dim=10, batch_size=256)
    two_tower.fit(X_train, y_train_label)
    with open("two_tower.pkl", "wb") as f:
        pickle.dump(two_tower, f)

def print_recall_results(two_tower, faiss_index, val_df, K=100):
    recalls, mean_recall, std_recall = recall_at_k(two_tower, faiss_index, val_df, K=K)
    print(f"Recall Two Tower Sanity Check\nMean: {mean_recall:.2%}, STD: {std_recall:.2%} K: {K}")
    arr = np.array(recalls)
    non_zero_recalls = arr[arr != 0]
    print(f"Non-zero Recalls\nMean: {np.mean(non_zero_recalls):.2%}, STD: {np.std(non_zero_recalls):.2%} K: {K}")

def main():
    ratings, movies, users = pull_ml_tables()
    users.drop(columns=["ZIP-Code"], inplace=True)
    movies.drop(columns=["Title"], inplace=True)
    _ = ohe_users(users)
    _ = movies_genres_mlb(movies)
    num_users, num_movies, _, _ = reindex_users_movies_ids(ratings, movies, users)
    user_movie_df = get_user_item_ratings_table(ratings, movies, users)
    train_df, val_df, test_df = train_val_test_split(user_movie_df)
    data_splits = {'train': train_df, 'val': val_df, 'test': test_df}
    # two_tower = train_two_tower(train_df, num_users, num_movies)
    # with open("data_splits.pkl", "wb") as file:
    #     pickle.dump(data_splits, file)
    with open("two_tower.pkl", "rb") as f:
        two_tower = pickle.load(f)
    rated_movie_ids = set(ratings["MovieID"].unique())
    movies_df = movies[movies["MovieID"].isin(rated_movie_ids)].reset_index(drop=True)
    faiss_index = create_faiss(two_tower, movies_df)
    faiss.write_index(faiss_index, "user_movies.faiss")
    # print_recall_results(two_tower, faiss_index, val_df, K=100)
    mean_ndcg = evaluate_two_tower_ndcg(two_tower, val_df, k=10, min_ratings=5)
    print(f"NDCG Score: {mean_ndcg:.2%}")

    a = 5 #TODO Delete

if __name__ == '__main__':
    main()