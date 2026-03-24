import pandas as pd
from sqlalchemy import create_engine


def get_sql_engine(host='localhost', user='dbeaver', password='1234', database='MovieLens_100k'):
    return create_engine("mysql+mysqlconnector://" + user + ":" + password + "@" + host + "/" + database)

def pull_table(sql_engine, table_name):
    query = 'SELECT * FROM ' + table_name
    return pd.read_sql(query, sql_engine)

def pull_ml_tables():
    sql_engine = get_sql_engine()
    movies = pull_table(sql_engine, table_name='Movies')
    users = pull_table(sql_engine, table_name='Users')
    ratings = pull_table(sql_engine, table_name='Ratings')
    return {'Movies': movies, 'Users': users, 'Ratings': ratings}

def main():
    pass

if __name__ == '__main__':
    main()