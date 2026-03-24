import pandas as pd
from sklearn.model_selection import train_test_split
# from sklearn.feature_selection import SelectKBest, f_classif
from skfeature.function.similarity_based import fisher_score
from sklearn.preprocessing import OneHotEncoder, LabelEncoder, StandardScaler, MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.feature_selection import chi2, SelectKBest
import numpy as np


def one_hot_encode(X, col):
    one_hot_encoder = OneHotEncoder(sparse_output=False)
    encoded = one_hot_encoder.fit_transform(X[[col]])
    encoded_df = pd.DataFrame(encoded, columns=one_hot_encoder.get_feature_names_out(), index=X.index)
    X = X.drop(col, axis=1).join(encoded_df)
    return X

def encode_data(X):
    X = one_hot_encode(X, 'Pclass')
    X = one_hot_encode(X, 'Embarked')
    std_scaler = StandardScaler()
    norm_scaler = MinMaxScaler()
    X['SibSp'] = norm_scaler.fit_transform(X[['SibSp']])
    X['Parch'] = norm_scaler.fit_transform(X[['Parch']])
    X['Fare'] = norm_scaler.fit_transform(X[['Fare']])
    le = LabelEncoder()
    X['Sex'] = le.fit_transform(X['Sex'])
    return X

def fishers_score(X_train, y_train):
    return fisher_score.fisher_score(X_train.values, y_train.values.ravel())

def drop_cols(df):
    return df.drop(columns=['PassengerId', 'Name', 'Cabin', 'Ticket', 'Age'])

def evaluate_model(X_train, y_train, X_test, y_test, method_name, k=30):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train.values.ravel())
    pred = knn.predict(X_test)
    accuracy = accuracy_score(y_test, pred)
    print(f"{method_name} Accuracy: {accuracy * 100:.2f}%")

def chi2_top_k_features(X, y, top_k=5):
    selector = SelectKBest(chi2, k=top_k)
    selector.fit(X, y)
    selected_mask = selector.get_support()
    return X.columns[selected_mask]

def main():
    df = pd.read_csv('titanic.csv')
    df = drop_cols(df)
    df = df.dropna()
    df = encode_data(df)
    X, y = df.drop(columns=['Survived']), df[['Survived']]
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=30)
    evaluate_model(X_train, y_train, X_test, y_test, 'All Features')
    # Fish Score Feature Selection Evaluation
    fish_score = fishers_score(X_train, y_train)
    top_k = 5
    top_k_feat = fish_score.argsort()[-top_k:][::-1]
    evaluate_model(X_train.iloc[:, top_k_feat], y_train, X_test.iloc[:, top_k_feat], y_test, 'Fishers Score')
    # Chi2 Feature Selection Evaluation
    chi2_features = chi2_top_k_features(X_train, y_train, top_k=top_k)
    evaluate_model(X_train[chi2_features], y_train, X_test[chi2_features], y_test, method_name='Chi2')
    # Correlation Coeficient
    corr = df.corr()
    print(corr)
    a = 5

if __name__ == '__main__':
    main()