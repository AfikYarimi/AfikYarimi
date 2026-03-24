import pickle
from Pull_MovieLens_Tables_SQL import pull_ml_tables
from sklearn.preprocessing import MinMaxScaler, LabelEncoder, OneHotEncoder
import Get_Movies_Prediction as mp
from Train_users_kNN_Model import users_weights
import numpy as np

ml_tables = pull_ml_tables()
users = ml_tables['Users']
ratings = ml_tables['Ratings']
movies = ml_tables['Movies']

def get_test_set(full_path='/home/afik/git/python/Recommender_System_Part1/test_set.pkl'):
    with open(full_path, 'rb') as f:
        test = pickle.load(f)
    return test

def filter_movies_ratings(matched_users):
    matched_ratings = ratings[ratings['User ID'].isin(matched_users['User ID'])].copy()
    matched_movies = movies[movies['Movie ID'].isin(matched_ratings['Movie ID'])].copy()
    return matched_ratings, matched_movies

def add_ratings_cols(matched_ratings, matched_movies):
    counts_ratings = matched_ratings.groupby('Movie ID')['Rating'].count()
    means_ratings = matched_ratings.groupby('Movie ID')['Rating'].mean()
    mean_all_ratings = ratings.groupby('Movie ID')['Rating'].mean()
    matched_movies["Number of Ratings"] = matched_movies["Movie ID"].map(counts_ratings).fillna(0)
    matched_movies['Avg. Group Rating'] = matched_movies["Movie ID"].map(means_ratings).fillna(0)
    matched_movies['Avg. Train Rating'] = matched_movies["Movie ID"].map(mean_all_ratings).fillna(0)

def get_movies_recommendations(matched_movies, num_weight=0.4, avg_weight=0.6):
    norm_scale = MinMaxScaler()
    scaled_gen_selected_movies = norm_scale.fit_transform(matched_movies[['Number of Ratings', 'Avg. Group Rating']])
    weights = {'Number of Ratings': num_weight, 'Avg. Group Rating': avg_weight}
    matched_movies['Weighted Score'] = scaled_gen_selected_movies[:, 0] * weights['Number of Ratings'] + scaled_gen_selected_movies[:, 1] * weights['Avg. Group Rating']
    final_selected_movies = matched_movies.sort_values(by='Weighted Score', ascending=False)
    return final_selected_movies

def get_recommended_movies(train_set, test_set):
    pipeline = mp.get_users_model_pipeline()
    knn_users = pipeline.named_steps["knn"]
    user_transformer = pipeline.named_steps["preprocessor"]
    X_users_test, y_users_test = test_set[['Age', 'Gender', 'Occupation']], test_set['User ID']
    recommended_movies = []
    for i in range(len(X_users_test)):
        new_user = X_users_test.iloc[i]
        new_user = new_user.to_frame().T
        new_user_transformed = user_transformer.transform(new_user)
        users_neigh_ind = knn_users.kneighbors(new_user_transformed, return_distance=False)
        matched_users = train_set.iloc[users_neigh_ind[0]]
        matched_ratings, matched_movies = filter_movies_ratings(matched_users)
        add_ratings_cols(matched_ratings, matched_movies)
        recommended_movies += [get_movies_recommendations(matched_movies)]
    return recommended_movies

def model_evaluation(train_set, test_set):
    min_num_of_ratings = 10
    matching_movies = []
    merged_table = []
    y_users_test = test_set['User ID']
    mae_lst, mae_train_lst = np.zeros(len(y_users_test)), np.zeros(len(y_users_test))
    # rmse_lst, rmse_train_lst = np.zeros(len(y_users_test)), np.zeros(len(y_users_test))
    recommended_movies = get_recommended_movies(train_set, test_set)
    for i in range(len(y_users_test)):
        user_id = y_users_test.iloc[i]
        user_test_ratings = ratings[ratings['User ID'] == user_id]
        matching_movies += [recommended_movies[i][recommended_movies[i]['Movie ID'].isin(user_test_ratings['Movie ID'])]]
        matching_movies[i] = matching_movies[i][matching_movies[i]['Number of Ratings'] >= min_num_of_ratings]
        merged_table += [user_test_ratings.merge(matching_movies[i], on='Movie ID', how='inner')]
        merged_table[i]['Abs Group Diff'] = (merged_table[i]['Rating'] - merged_table[i]['Avg. Group Rating']).abs()
        merged_table[i]['Abs Train Diff'] = (merged_table[i]['Rating'] - merged_table[i]['Avg. Train Rating']).abs()
        merged_table[i] = merged_table[i].sort_values(by='Weighted Score', ascending=False)
        merged_table[i][['Rating', 'Number of Ratings', 'Avg. Group Rating', 'Abs Group Diff']]
        mae_lst[i] = merged_table[i]['Abs Group Diff'].mean()
        mae_train_lst[i] = merged_table[i]['Abs Train Diff'].mean()
        # rmse_lst[i] = np.sqrt(np.mean(merged_table[i]['Abs Group Diff'] ** 2))
    return mae_lst, mae_train_lst

def get_movies_evaluation():
    train_set = mp.get_train_set()
    test_set = get_test_set()
    mae_lst, mae_train_lst = model_evaluation(train_set, test_set)
    print(f"\033[1mModel Evaluation - Distance between user's rating to the average ratings of similiar users:\033[0m")
    print(f"Group Mean MAE: {mae_lst.mean():.3f}")
    print(f"Group STD MAE: {mae_lst.std():.3f}")
    print(f"Train Mean MAE: {mae_train_lst.mean():.3f}")
    print(f"Train STD MAE: {mae_train_lst.std():.3f}")
    a = 5


def main():
    get_movies_evaluation()

if __name__ == '__main__':
    main()