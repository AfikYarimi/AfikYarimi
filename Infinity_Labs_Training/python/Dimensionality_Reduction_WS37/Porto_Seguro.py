import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.decomposition import PCA
from sklearn.metrics import precision_score, recall_score, classification_report

def one_hot_encode(X, col):
    one_hot_encoder = OneHotEncoder(sparse_output=False)
    encoded = one_hot_encoder.fit_transform(X[[col]])
    encoded_df = pd.DataFrame(encoded, columns=one_hot_encoder.get_feature_names_out(), index=X.index)
    X = X.drop(col, axis=1).join(encoded_df)
    return X

def filter_encode_porto(porto_seguro):
    cols_to_drop = []
    cols_to_one_hot = []
    cols_to_label = []
    cols_to_std = []
    for col in porto_seguro.columns:
        if col.endswith('cat'):
            if porto_seguro[col].nunique() > 5:
                cols_to_drop.append(col)
            elif porto_seguro[col].nunique() == 2:
                cols_to_label.append(col)
            else:
                cols_to_one_hot.append(col)
        elif not col.endswith('bin'):
            cols_to_std.append(col)
    # Dropping cols
    porto_seguro = porto_seguro.drop(columns=cols_to_drop)
    # Encode one hot
    for col in cols_to_one_hot:
        porto_seguro = one_hot_encode(porto_seguro, col)
    # Label encoding
    le = LabelEncoder()
    for col in cols_to_label:
        porto_seguro[col] = le.fit_transform(porto_seguro[col])
    # STD Encoding
    std_scaler = StandardScaler()
    for col in cols_to_std:
        porto_seguro[col] = std_scaler.fit_transform(porto_seguro[[col]])
    return porto_seguro

def encode_target(y):
    le = LabelEncoder()
    y = le.fit_transform(y)
    return y

def dimensional_reduction(X, n_components=10):
    pca = PCA(n_components=n_components)
    porto_seguro_dr = pca.fit_transform(X)
    return porto_seguro_dr

def evaluate_model(X_train, X_test, y_train, y_test, method_name, n_neighbors=5):
    knn = KNeighborsClassifier(n_neighbors=n_neighbors)
    knn.fit(X_train, y_train)
    # accuracy = knn.score(X_test, y_test)
    print(method_name)
    # print(f'Accuracy: {accuracy * 100:.2f}%')
    y_pred = knn.predict(X_test)
    precision = precision_score(y_test, y_pred)
    print(f"Precision: {precision * 100:.2f}%")
    recall = recall_score(y_test, y_pred)
    print(f"Recall: {recall * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

def main():
    porto_seguro = pd.read_csv('porto_seguro_train.csv')
    porto_seguro = filter_encode_porto(porto_seguro)
    porto_seguro['target'] = encode_target(porto_seguro['target'])
    X, y = porto_seguro.drop(columns=['target', 'id']), porto_seguro['target']
    X_dr = dimensional_reduction(X, n_components=10)
    # # After feature selection
    # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    # evaluate_model(X_train, X_test, y_train, y_test, 'After Feature Selection', n_neighbors=5)
    # After feature selection & DR
    X_train, X_test, y_train, y_test = train_test_split(X_dr, y, test_size=0.2, random_state=42, stratify=y)
    evaluate_model(X_train, X_test, y_train, y_test, 'After Feature Selection & Dimensionality Reduction', n_neighbors=1)
    print(list(X_train.columns))
    a = 5

if __name__ == '__main__':
    main()