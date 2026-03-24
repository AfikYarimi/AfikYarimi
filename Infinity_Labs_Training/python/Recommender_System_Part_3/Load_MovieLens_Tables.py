import pandas as pd
import os
from sqlalchemy import create_engine


def get_sql_engine(host='localhost', user='dbeaver', password='1234', database='MovieLens_1M'):
    return create_engine("mysql+mysqlconnector://" + user + ":" + password + "@" + host + "/" + database)

def get_pd_tables(files_dir=r'/home/afik/git/python/Recommender_System_Part_3'):
    ratings = pd.read_csv(os.path.join(files_dir, 'ratings.dat'), sep='::', names=['UserID', 'MovieID', 'Rating', 'Timestamp'], engine='python')
    movies = pd.read_csv(os.path.join(files_dir, 'movies.dat'), sep='::', encoding='latin-1', names=['MovieID', 'Title', 'Genres'],
                         engine='python')
    users = pd.read_csv(os.path.join(files_dir, 'users.dat'), sep="::", names=["UserID", "Gender", "Age", "Occupation", "ZIP-Code"],
                        engine='python')
    return ratings, movies, users

def load_df_to_sql(table_name, df, engine):
    df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)

def load_dataset_table_to_mysql():
    ratings, movies, users = get_pd_tables()
    mysql_engine = get_sql_engine()
    tables_dict = {'Ratings': ratings, 'Movies': movies, 'Users': users}
    for table_name, df in tables_dict.items():
        load_df_to_sql(table_name, df, mysql_engine)

def main():
    load_dataset_table_to_mysql()

if __name__ == '__main__':
    main()
