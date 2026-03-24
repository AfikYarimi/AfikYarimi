"""
Movies Recommendation System - Stage 2: Factorization Machine Model.
Author: Afik Yarimi
Date: 27/01/2026
Description:
Stage 2 in Recommendation system - optimize linear and interaction weights of user-item embedded features based on their ratings using MSE Loss.
The model's main purpose is ranking the K similar movies of user which retrieved from Stage 1.
Loss Function: MSE
Optimizer: Adam.
Target: Discrete ratings 1-5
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
from Two_Tower_Recommender_System import TwoTower
from sklearn.metrics import ndcg_score


class FactorizationMachine(nn.Module):
    def __init__(self, input_dim, k=10, epochs=10, batch_size=256, lr=1e-3):
        super().__init__()
        self.w0 = nn.Parameter(torch.zeros(1))
        self.w = nn.Linear(input_dim, 1, bias=False)
        self.V = nn.Parameter(torch.randn(input_dim, k) * 0.01)

        self.epochs = epochs
        self.batch_size = batch_size
        self.lr = lr
        self.optimizer = torch.optim.Adam(self.parameters(), lr=lr)
        self.loss = nn.MSELoss()
        with open("two_tower.pkl", "rb") as f:
            self.two_tower = pickle.load(f)

    def forward(self, x):
        linear = self.w0 + self.w(x)
        xv = x @ self.V
        xv_square = xv ** 2
        x_square = x ** 2
        v_square = self.V ** 2
        square_sum = x_square @ v_square
        interactions = 0.5 * torch.sum(xv_square - square_sum, dim=1, keepdim=True)
        return linear + interactions

    def fit(self, X, y):
        """
        X - shape: (num_ratings, 2 * embedded_dim), meaning each embed dim of user & item is feature.
        y - shape: (num_ratings,), each row is the rating with respect to the user-item in X, discrete rating 1-5.
        """
        dataset = TensorDataset(X, y)
        dataloader = DataLoader(dataset, batch_size=self.batch_size, shuffle=True)
        for epoch in range(self.epochs):
            total_loss = 0
            for xb, yb in dataloader:
                self.optimizer.zero_grad()
                preds = self.forward(xb).squeeze()
                loss = self.loss(preds, yb)
                loss.backward()
                self.optimizer.step()
                total_loss += loss.item()
            avg_loss = total_loss / len(dataloader)
            print(f"Epoch {epoch + 1}/{self.epochs} | Loss: {avg_loss:.4f}")

def build_fm_features(two_tower, X_df):
    """
    Gets X_df (train_df / val_df / test_df)
    Returns X, y that fits to the Stage 2 model - FM.
    """
    two_tower.eval()
    with torch.no_grad():
        users_id, users_feat, movies_id, movies_feat, _, _ = two_tower._preprocess(X_df)
        user_emb = two_tower.user_id_emb(users_id)
        user_vec = two_tower.user_tower(torch.cat([user_emb, users_feat], dim=1))
        movie_emb = two_tower.movie_id_emb(movies_id)
        movie_vec = two_tower.movie_tower(torch.cat([movie_emb, movies_feat], dim=1))
        user_vec = F.normalize(user_vec, dim=1)
        movie_vec = F.normalize(movie_vec, dim=1)
        X = torch.cat([user_vec, movie_vec], dim=1)
        y = torch.tensor(X_df["Rating"].values, dtype=torch.float32)
    return X, y

def evaluate_fm_ndcg(fm, test_df, two_tower, k=10):
    fm.eval()
    ndcg_values = []
    X_test, y_test = build_fm_features(two_tower, test_df)
    eval_df = test_df[['UserID']].copy()
    with torch.no_grad():
        eval_df['Pred_Score'] = fm(X_test).squeeze().numpy()
    eval_df['Actual_Rating'] = y_test.numpy()
    grouped = eval_df.groupby('UserID')
    for user_id, group in grouped:
        if len(group) < 2:
            continue
        true_relevance = np.asarray([group['Actual_Rating'].values])
        scores = np.asarray([group['Pred_Score'].values])
        user_ndcg = ndcg_score(true_relevance, scores, k=k)
        ndcg_values.append(user_ndcg)
    return np.mean(ndcg_values)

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

def main():
    set_config(transform_output="pandas")
    with open("two_tower.pkl", "rb") as f:
        two_tower = pickle.load(f)
    with open("data_splits.pkl", "rb") as f:
        data_splits = pickle.load(f)
        train_df, val_df, test_df = data_splits["train"], data_splits["val"], data_splits["test"]
    X, y = build_fm_features(two_tower, train_df)
    num_features = X.shape[1]
    # fm = FactorizationMachine(num_features)
    # fm.fit(X, y)
    # with open("fm.pkl", "wb") as file:
    #     pickle.dump(fm, file)
    with open("fm.pkl", "rb") as f:
        fm = pickle.load(f)
    mean_ndcg = evaluate_fm_ndcg(fm, test_df, two_tower, k=10)
    print(f"NDCG Score: {mean_ndcg:.2%}")
    a = 5 #TODO Delete

if __name__ == "__main__":
    main()