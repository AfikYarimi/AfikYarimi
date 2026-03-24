import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, MinMaxScaler, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from skfeature.function.similarity_based import fisher_score
from sklearn.pipeline import Pipeline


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

def feature_selection_eval(X, y, random_state=42, top_k=5):
    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=random_state)
    fish_score = fishers_score(X_train, y_train)
    top_k_feat = fish_score.argsort()[-top_k:][::-1]
    return top_k_feat

def manipulate_data(titanic):
    titanic = drop_cols(titanic)
    titanic = titanic.dropna(subset=['Age', 'Embarked'])
    titanic = encode_data(titanic)
    return titanic


def get_grid():
    pipe = Pipeline([('model', KNeighborsClassifier())])
    param_grid = [
        {
            'model': [KNeighborsClassifier()],
            'model__n_neighbors': [k for k in range(3, 31, 3)]
        },
        {
            'model': [LogisticRegression(max_iter=500)],
            'model__C': [0.01 * (10 ** i) for i in range(0,4)],
            'model__penalty': ['l1', 'l2']
        }
    ]
    grid = GridSearchCV(estimator=pipe, param_grid=param_grid, cv=5, scoring="accuracy")
    return grid

def main():
    titanic = pd.read_csv('titanic.csv')
    titanic = manipulate_data(titanic)
    X, y = titanic.drop(columns=['Survived']), titanic[['Survived']]
    random_state = 42
    top_k_feat = feature_selection_eval(X, y, random_state=random_state, top_k=6)
    X_filtered = X.iloc[:, top_k_feat]
    grid = get_grid()
    grid.fit(X_filtered, y.to_numpy().ravel())
    print(f"Best model: {grid.best_estimator_}")
    print(f"Best params: {grid.best_params_}")
    print(f"Best score: {grid.best_score_ * 100:.2f}%")
    a = 5


if __name__ == '__main__':
    main()