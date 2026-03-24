import numpy as np
import pandas as pd
import Pull_ML_Tables_1M
import pickle

def pull_ml_tables():
    """
    Pull MovieLens Tables from SQL.
    """
    ml_1m_tables = Pull_ML_Tables_1M.pull_ml_tables()
    movies = ml_1m_tables['Movies']
    ratings = ml_1m_tables['Ratings']
    users = ml_1m_tables['Users']
    return movies, ratings, users

def load_pickle_files():
    """
    Load Pickle Files: FM Model, MLB - for genre encoding, OHE for feature encoding.
    """
    with open('fm_model.pkl', 'rb') as f:
        fm = pickle.load(f)
    with open('ohe.pkl', 'rb') as f:
        ohe = pickle.load(f)
    with open('mlb.pkl', 'rb') as f:
        mlb = pickle.load(f)
    return fm, ohe, mlb

def get_recommendations(user_id=120, k=10):
    """
    Returns sorted list of recommended movies for a given user starting from the most recommended.
    Based on regression ratings prediction for a given user.
    """
    movies, ratings, users = pull_ml_tables()
    fm, ohe, mlb = load_pickle_files()
    user_row = users[users['UserID'] == user_id].iloc[0]

    seen_movies = set(ratings.loc[ratings['UserID'] == user_id, 'MovieID'])
    genre_series = movies['Genres'].str.split('|')
    X_genres = mlb.transform(genre_series)
    genre_cols = list(mlb.classes_)
    genre_df = pd.DataFrame(X_genres, columns=genre_cols, index=movies.index)
    movies = movies.join(genre_df)
    movies.drop('Genres', axis=1, inplace=True)

    candidate_movies = movies.loc[~movies['MovieID'].isin(seen_movies)].reset_index(drop=True)

    X_pred = pd.DataFrame({'UserID': user_id, 'MovieID': candidate_movies['MovieID'], 'Gender': user_row['Gender'],
                           'Age': user_row['Age'], 'Occupation': user_row['Occupation']})
    X_pred = X_pred.join(candidate_movies[genre_cols])
    X_pred_csr = ohe.transform(X_pred)
    scores = fm.predict(X_pred_csr)
    top_idx = np.argsort(scores)[-k:][::-1]
    recommended_movies = candidate_movies[['MovieID', 'Title']].iloc[top_idx]
    return recommended_movies

def main():
    # movies, ratings, users = pull_ml_tables()
    get_recommendations(user_id=120)
    a = 5

if __name__ == '__main__':
    main()