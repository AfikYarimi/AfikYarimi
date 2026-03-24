# %% [markdown]
# # **MovieLens 1M**
# ## **FM Model Training & Test Set Evaluation**
# * **Author:** Afik Yarimi
# * **Date:** 17/12/2025<br>
# * **Description:**
#   * Users time-split based (first 80% ratings - train, next 20% test for each user).
#   * OHE to movies genres.
#   * Fitting 3 models:
#     * w/o Regularization.
#     * w/ W Regularization.
#     * w/ W & V Regularizations.
#   * After fitting pickle saves:
#     * FM Model (Custom).
#     * OHE - One Hot Encoder (SKLearn).
#     * MLB - Multi Label Binarizer (SKLearn).
# 
# 
# *Inifinity Labs R&D*
# 
# %%
# @title Python Libraries
import pandas as pd
import numpy as np
pd.set_option('display.max_columns', None)
# %%
# @title Read Data
ratings = pd.read_csv('ratings.dat', sep='::', names=['UserID', 'MovieID', 'Rating', 'Timestamp'], engine='python')
movies = pd.read_csv('movies.dat', sep='::', encoding='latin-1', names=['MovieID', 'Title', 'Genres'], engine='python')
users = pd.read_csv("users.dat", sep="::", names=["UserID", "Gender", "Age", "Occupation", "ZIP-Code"], engine='python')
# %%
# @title Genres One Hot Encoding
from sklearn.preprocessing import MultiLabelBinarizer
import pickle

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
# %%
# @title Merge Tables
data = pd.merge(ratings, users, how='inner', on='UserID')
data = pd.merge(data, movies, how='inner', on='MovieID')
data.sample(3)
# %%
# @title Fit One Hot Encoder
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
import pickle

cols_to_drop = ['Title', 'ZIP-Code', 'Rating', 'Timestamp']
cat_ohe_lst = ['UserID', 'MovieID', 'Gender', 'Age', 'Occupation']
ohe = ColumnTransformer(transformers=[('cat_ohe', OneHotEncoder(handle_unknown='ignore'), cat_ohe_lst)], remainder='passthrough')
ohe.fit(data.drop(columns=cols_to_drop))
with open("ohe.pkl", "wb") as f:
    pickle.dump(ohe, f)
# %%
# @title Train Test Split Time-Based & Columns Dropping
def user_time_train_test_split(df, test_size=0.3):
  train_idx, test_idx = [], []
  for _, group in df.groupby('UserID'):
    group_sorted = group.sort_values('Timestamp')
    train_size = int(len(group_sorted) * (1 - test_size))
    train_idx.extend(group_sorted.index[:train_size])
    test_idx.extend(group_sorted.index[train_size:])
  return df.loc[train_idx].reset_index(drop=True), df.loc[test_idx].reset_index(drop=True)

cols_to_drop.remove('Rating')
train_df, val_test_df = user_time_train_test_split(data, test_size=0.3)
val_df, test_df = user_time_train_test_split(val_test_df, test_size=0.5)
train_df.drop(columns=cols_to_drop, axis=1, inplace=True)
val_df.drop(columns=cols_to_drop, axis=1, inplace=True)
test_df.drop(columns=cols_to_drop, axis=1, inplace=True)
X_train, y_train = train_df.drop('Rating', axis=1), train_df['Rating']
X_val, y_val = val_df.drop('Rating', axis=1), val_df['Rating']
X_test, y_test = test_df.drop('Rating', axis=1), test_df['Rating']
# %%
# @title OHE Transform X_train & X_test
X_train_csr = ohe.transform(X_train)
X_val_csr = ohe.transform(X_val)
X_test_csr = ohe.transform(X_test)
# %%
# @title FN's Hyperparameters Tuning - Validation

from factorization_machine_implementation_v3 import FactorizationMachine
from sklearn.model_selection import ParameterGrid
from sklearn.metrics import mean_squared_error

param_grid = {
    "k": [10, 15, 20],
    "lr": [0.001, 0.005],
    "w_reg": [0.003],
    "nu_reg": [0.003, 0.03],
    "epochs": [12]
}

best_rmse = float("inf")
best_params = None
best_model = None
for params in ParameterGrid(param_grid):
    model = FactorizationMachine(**params)
    model.fit(X_train_csr, y_train)

    y_val_preds = model.predict(X_val_csr)
    rmse = np.sqrt(mean_squared_error(y_val, y_val_preds))

    if rmse < best_rmse:
        best_rmse = rmse
        best_params = params
        best_model = model

fm_model = best_model
# %%
# @title MAE & RMSE Metrics & Best Parameters Model
from sklearn.metrics import mean_absolute_error

y_val_preds = model.predict(X_val_csr)
print(f"Best MAE: {mean_absolute_error(y_val, y_val_preds):.3f} [rating]")
print(f"Best RMSE: {best_rmse:.3f} [rating]")
print(f"Best params: {best_params}")
# %%
# @title Save Best FM Model & Best RMSE Result
import pickle

with open("fm_model.pkl", "wb") as f:
    pickle.dump(fm_model, f)

with open("best_fm_rmse.txt", "w") as f:
    f.write(str(best_rmse))