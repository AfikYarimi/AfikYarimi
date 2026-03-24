import pandas as pd
import numpy as np
import os
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, OrdinalEncoder
from Pull_MovieLens_Tables_SQL import pull_ml_tables
from sklearn.compose import ColumnTransformer
import pickle
from sklearn.pipeline import Pipeline


ml_tables = pull_ml_tables()
users = ml_tables['Users']

def users_weights(distances):
    """
    Define the users weights.
    """
    weights = np.ones(distances.shape)
    age_weight = 0.4
    gender_weight = 0.3
    occupation_weight = 0.3
    weights[0], weights[1], weights[2:] = distances[0] * age_weight, distances[1] * gender_weight, distances[2:] * occupation_weight
    return weights

def define_users_model_pipeline(k_users=50):
    """
    Define the users model pipeline - features transformation and kNN
    Returns the pipeline object
    """
    preprocessor = ColumnTransformer(transformers=[
        ("age_scale", MinMaxScaler(), ['Age']),
        ("gender_label", OrdinalEncoder(), ['Gender']),
        ("occupation_onehot", OneHotEncoder(), ['Occupation']),])
    pipeline = Pipeline(steps=[("preprocessor", preprocessor),
                               ("knn", KNeighborsClassifier(n_neighbors=k_users, weights=users_weights))])
    return pipeline


def main():
    X_users = users[['Age', 'Gender', 'Occupation']]
    y_users = users['User ID']
    test_size = 0.2
    random_state = 42
    X_users_train, X_users_test, y_user_train, y_users_test = train_test_split(X_users, y_users, test_size=test_size, random_state=random_state)
    pipeline = define_users_model_pipeline(k_users=50)
    pipeline.fit(X_users_train, y_user_train)
    model_save_path = r'/home/afik/git/python/Recommender_System_Part1'
    pipeline_name = "users_pipeline.pkl"
    with open(os.path.join(model_save_path, pipeline_name), "wb") as f:
        pickle.dump(pipeline, f)
    train_set_name = 'train_set.pkl'
    train_set = pd.concat([y_user_train, X_users_train], axis=1)
    with open(os.path.join(model_save_path, train_set_name), 'wb') as f:
        pickle.dump(train_set, f)
    test_set_name = 'test_set.pkl'
    test_set = pd.concat([y_users_test, X_users_test], axis=1)
    with open(os.path.join(model_save_path, test_set_name), 'wb') as f:
        pickle.dump(test_set, f)


if __name__ == '__main__':
    main()



# def preprocess_users_table():
#     """
#     Returns the preprocessed table and splits it to features, target (User_ID)
#     """
#     age_normalization = MinMaxScaler()
#     gender_label = LabelEncoder()
#     occupation_one_hot = OneHotEncoder()
#     users_features = pd.DataFrame()
#     users_features['Age'] = age_normalization.fit_transform(users['Age'].values.reshape(-1, 1)).reshape(-1)
#     users_features['Gender'] = gender_label.fit_transform(users['Gender'])
#     occupation_encoded_mat = occupation_one_hot.fit_transform(users['Occupation'].values.reshape(-1, 1))
#     occupation_encoded = pd.DataFrame(occupation_encoded_mat.toarray(),
#                                       columns=occupation_one_hot.get_feature_names_out(['Occupation']))
#     users_features = pd.concat([users_features, occupation_encoded], axis=1)
#     users_target = users['User ID']
#     return users_features, users_target


# def users_model(X_users_train, y_user_train, k_users=50):
#     """
#     Get X,y users train model, and return the users knn model
#     """
#     users_knn = KNeighborsClassifier(n_neighbors=k_users, weights=users_weights)
#     users_knn.fit(X_users_train, y_user_train)
#     return users_knn


# def get_users_model(test_size=0.2, random_state=42):
    # X_users, y_users = preprocess_users_table()
    # X_users = users[['Age', 'Gender', 'Occupation']]
    # y_users = users['User ID']
    # X_users_train, X_users_test, y_user_train, y_users_test = train_test_split(X_users, y_users,test_size=test_size, random_state=random_state)
    # return users_model(X_users_train, y_user_train, k_users=50)