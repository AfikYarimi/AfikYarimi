import pickle
from Pull_MovieLens_Tables_SQL import pull_ml_tables
from sklearn.preprocessing import MinMaxScaler, LabelEncoder, OneHotEncoder
import pandas as pd
from Train_users_kNN_Model import users_weights


ml_tables = pull_ml_tables()
movies = ml_tables['Movies']
ratings = ml_tables['Ratings']

def get_users_model_pipeline(full_path='/home/afik/git/python/Recommender_System_Part1/users_pipeline.pkl'):
    with open(full_path, "rb") as f:
        users_model = pickle.load(f)
    return users_model

def get_train_set(full_path='/home/afik/git/python/Recommender_System_Part1/train_set.pkl'):
    with open(full_path, 'rb') as f:
        train_set = pickle.load(f)
    return train_set

def filter_movies_ratings(matched_users):
    matched_ratings = ratings[ratings['User ID'].isin(matched_users['User ID'])].copy()
    matched_movies = movies[movies['Movie ID'].isin(matched_ratings['Movie ID'])].copy()
    return matched_ratings, matched_movies

def add_ratings_cols(matched_ratings, matched_movies):
    counts_ratings = matched_ratings.groupby('Movie ID')['Rating'].count()
    means_ratings = matched_ratings.groupby('Movie ID')['Rating'].mean()
    matched_movies["Number of Ratings"] = matched_movies["Movie ID"].map(counts_ratings).fillna(0)
    matched_movies["Avg. Rating"] = matched_movies["Movie ID"].map(means_ratings).fillna(0)

def get_movies_recommendations(matched_movies, num_weight=0.4, avg_weight=0.6):
    norm_scale = MinMaxScaler()
    scaled_gen_selected_movies = norm_scale.fit_transform(matched_movies[['Number of Ratings', 'Avg. Rating']])
    weights = {'Number of Ratings': num_weight, 'Avg. Rating': avg_weight}
    matched_movies['Weighted Score'] = scaled_gen_selected_movies[:, 0] * weights['Number of Ratings'] + scaled_gen_selected_movies[:, 1] * weights['Avg. Rating']
    final_selected_movies = matched_movies.sort_values(by='Weighted Score', ascending=False)
    return final_selected_movies

def recommended_movies(new_user, movies_num=10):
    pipeline = get_users_model_pipeline()
    knn_users = pipeline.named_steps["knn"]
    user_transformer = pipeline.named_steps["preprocessor"]
    new_user_transformed = user_transformer.transform(new_user)
    users_neigh_ind = knn_users.kneighbors(new_user_transformed, return_distance=False)
    train_set = get_train_set()
    matched_users = train_set.iloc[users_neigh_ind[0]]
    matched_ratings, matched_movies = filter_movies_ratings(matched_users)
    add_ratings_cols(matched_ratings, matched_movies)
    recommended_movies = get_movies_recommendations(matched_movies)
    return recommended_movies[:movies_num][['Movie Title', 'Release Date']]

def main():
    pass

if __name__ == '__main__':
    main()