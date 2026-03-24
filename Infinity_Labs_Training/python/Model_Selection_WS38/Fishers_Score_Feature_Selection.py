import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, MinMaxScaler, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from skfeature.function.similarity_based import fisher_score


def one_hot_encode(X, col):
    one_hot_encoder = OneHotEncoder(sparse_output=False)
    encoded = one_hot_encoder.fit_transform(X[[col]])
    encoded_df = pd.DataFrame(encoded, columns=one_hot_encoder.get_feature_names_out(), index=X.index)
    X = X.drop(col, axis=1).join(encoded_df)
    return X

def encode_data(df):
    le = LabelEncoder()
    df['Sex'] = le.fit_transform(df['Sex'])
    df = one_hot_encode(df, 'Pclass')
    df = one_hot_encode(df, 'Embarked')
    norm_scaler = MinMaxScaler()
    df['Age'] = norm_scaler.fit_transform(df[['Age']])
    std_scaler = StandardScaler()
    df['SibSp'] = std_scaler.fit_transform(df[['SibSp']])
    df['Parch'] = std_scaler.fit_transform(df[['Parch']])
    return df

def drop_cols(df, cols=('PassengerId', 'Name', 'Cabin', 'Ticket', 'Fare')):
    return df.drop(columns=set(cols))

def fishers_score(X_train, y_train):
    return fisher_score.fisher_score(X_train.values, y_train.values.ravel())

def evaluate_model(X_train, y_train, X_test, y_test, method_name, k=30):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train.values.ravel())
    pred = knn.predict(X_test)
    accuracy = accuracy_score(y_test, pred)
    print(f"{method_name} Accuracy: {accuracy * 100:.2f}%")

def feature_selection_eval(X, y, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=random_state)
    # All features evaluation
    evaluate_model(X_train, y_train, X_test, y_test, 'All Features')
    # Fish Score Feature Selection Evaluation
    fish_score = fishers_score(X_train, y_train)
    top_k = 5
    top_k_feat = fish_score.argsort()[-top_k:][::-1]
    evaluate_model(X_train.iloc[:, top_k_feat], y_train, X_test.iloc[:, top_k_feat], y_test, 'Fishers Score')
    return top_k_feat

def get_grid_search(X, y, k_list, n_splits=5, random_state=42, test_size=0.2):
    X_train_val, X_test, y_train_val, y_test = train_test_split(X, y, stratify=y, test_size=test_size, random_state=random_state)
    model = KNeighborsClassifier()
    params = {'n_neighbors': k_list}
    skf = StratifiedKFold(n_splits=n_splits, random_state=random_state, shuffle=True)
    grid_search = GridSearchCV(estimator=model, param_grid=params, cv=skf, scoring='accuracy')
    grid_search.fit(X_train_val, y_train_val.to_numpy().ravel())
    return grid_search

def main():
    titanic = pd.read_csv('titanic.csv')
    titanic = drop_cols(titanic)
    titanic = titanic.dropna(subset=['Age', 'Embarked'])
    titanic = encode_data(titanic)
    X, y = titanic.drop(columns=['Survived']), titanic[['Survived']]
    random_state = 42
    top_k_feat = feature_selection_eval(X, y, random_state=random_state)
    X_filtered = X.iloc[:, top_k_feat]
    k_list = [k for k in range(3, 31, 3)]
    grid_search = get_grid_search(X_filtered, y, k_list, random_state=random_state)
    print(f'k list: {k_list}\nBest k: {grid_search.best_params_['n_neighbors']}')
    print(f'Using Fishers score feature selection, and best k, accuracy: {grid_search.best_score_ * 100:.2f}%')
    a = 5

if __name__ == '__main__':
    main()