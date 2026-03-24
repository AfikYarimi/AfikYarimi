import pandas as pd
import os
from sqlalchemy import create_engine


def get_sql_engine(host='localhost', user='dbeaver', password='1234', database='MovieLens_100k'):
    return create_engine("mysql+mysqlconnector://" + user + ":" + password + "@" + host + "/" + database)

def get_pd_tables(files_dir=r'/home/afik/git/python/Recommender_System_Part1/MovieLens_100k'):
    ratings = pd.read_csv(os.path.join(files_dir,'u.data'), sep='\t',
                          names=['User ID', 'Movie ID', 'Rating', 'Timestamp'])
    movies_cols = ['Movie ID', 'Movie Title', 'Release Date', 'Video Release Date', 'IMDb URL', 'Unknown', 'Action',
                   'Adventure', 'Animation', 'Children\'s', 'Comedy', 'Crime', 'Documentary', 'Drama', 'Fantasy',
                   'Film-Noir', 'Horror', 'Musical', 'Mystery', 'Romance', 'Sci-Fi', 'Thriller', 'War', 'Western']
    movies = pd.read_csv(os.path.join(files_dir,'u.item'), sep='|', encoding='latin-1',
                         names=movies_cols)
    users = pd.read_csv(os.path.join(files_dir,'u.user'), sep="|",
                        names=["User ID", "Age", "Gender", "Occupation", "ZIP Code"])
    return ratings, movies, users

def load_df_to_sql(table_name, df, db_engine):
    try:
        df.to_sql(name=table_name, con=db_engine, if_exists='replace', index=False)
        print(table_name + " successfully loaded to MySQL.")
    except Exception as e:
        print(f"Error loading DataFrame: {e}")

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