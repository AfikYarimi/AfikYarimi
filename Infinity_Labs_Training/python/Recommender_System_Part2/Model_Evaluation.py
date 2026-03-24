# import pandas as pd
# import numpy as np
# from Recommendations import get_recommendations
# import Pull_ML_Tables_1M
#
#
# def pull_ml_tables():
#     ml_1m_tables = Pull_ML_Tables_1M.pull_ml_tables()
#     movies = ml_1m_tables['Movies']
#     ratings = ml_1m_tables['Ratings']
#     users = ml_1m_tables['Users']
#     return movies, ratings, users
#
# def evaluate_user(user_id, k, ratings):
#     user_watched = ratings.groupby('UserID')['MovieID'].apply(set).to_dict()
#     recs = get_recommendations(user_id, k)
#     recommended = set(recs['MovieID'])
#     watched_test = user_watched.get(user_id)
#     matched_movies = recommended & watched_test
#     return len(matched_movies)
#
# def evaluate_model():
#     movies, ratings, users = pull_ml_tables()
#     evaluate_user(30, 10, ratings)
#     num_of_users = len(users)
#     k_lst = [10, 20, 30]
#     rows = []
#
#     for user_id in range(1, num_of_users + 1):
#         for k in k_lst:
#             num_matched_movies = evaluate_user(user_id, k, ratings)
#             rows.append({'UserID': user_id, 'k': k, 'Num of Matched Movies': num_matched_movies})
#
#     results = pd.DataFrame(rows)
#     a = 5
#
#
# def main():
#     evaluate_model()
#
# if __name__ == '__main__':
#     main()