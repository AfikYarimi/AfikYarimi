import pandas as pd
from sklearn.decomposition import PCA, FactorAnalysis
from sklearn.neighbors import KNeighborsClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.manifold import TSNE
import time
import matplotlib.pyplot as plt
import numpy as np


def exec_time(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        func(*args)
        end_time = time.time()
        print(f"Execution Time: {end_time - start_time:.2f} [sec]\n")
    return wrapper

def evaluate_model(model, X_test, y_test, method_name):
    test_score = model.score(X_test, y_test)
    print(f"{method_name} Test Accuracy: {test_score * 100:.2f}%")

def define_model(X_train, y_train):
    knn = KNeighborsClassifier(n_neighbors=40)
    knn.fit(X_train, y_train)
    return knn

def get_train_test_mnist():
    train = pd.read_csv('mnist_train.csv')
    test = pd.read_csv('mnist_test.csv')
    X_train, y_train = train.drop(columns=['label']), train['label']
    X_test, y_test = test.drop(columns=['label']), test['label']
    return X_train, y_train, X_test, y_test

def PCA_fit_transform(X_train, X_test):
    pca = PCA(n_components=50)
    pca.fit(X_train)
    X_train_pca = pca.transform(X_train)
    X_test_pca = pca.transform(X_test)
    return X_train_pca, X_test_pca

def LDA_fit_transform(X_train, X_test):
    lda = LinearDiscriminantAnalysis(n_components=9)
    lda.fit(X_train, y_train)
    X_train_lda = lda.transform(X_train)
    X_test_lda = lda.transform(X_test)
    return X_train_lda, X_test_lda

def FA_fit_transform(X_train, X_test):
    fa = FactorAnalysis(n_components=50)
    fa.fit(X_train)
    X_train_fa = fa.transform(X_train)
    X_test_fa = fa.transform(X_test)
    return X_train_fa, X_test_fa

@exec_time
def all_features_evaluation():
    knn = define_model(X_train, y_train)
    evaluate_model(knn, X_test, y_test, 'All Features')

@exec_time
def pca_evaluation():
    X_train_pca, X_test_pca = PCA_fit_transform(X_train, X_test)
    knn = define_model(X_train_pca, y_train)
    evaluate_model(knn, X_test_pca, y_test, 'PCA')

@exec_time
def lda_evaluation():
    X_train_lda, X_test_lda = LDA_fit_transform(X_train, X_test)
    knn = define_model(X_train_lda, y_train)
    evaluate_model(knn, X_test_lda, y_test, 'LDA')

@exec_time
def fa_evaluation():
    X_train_fa, X_test_fa = FA_fit_transform(X_train, X_test)
    knn = define_model(X_train_fa, y_train)
    evaluate_model(knn, X_test_fa, y_test, 'FA')

@exec_time
def plot_tsne():
    pca = PCA(n_components=50)
    X_train_pca = pca.fit_transform(X_train)
    tsne = TSNE(n_components=2)
    X_train_tsne = tsne.fit_transform(X_train_pca)
    X = np.array(X_train_tsne)
    y = np.array(y_train)
    plt.figure(figsize=(10, 8))
    plt.scatter(X[:, 0], X[:, 1], c=y)
    plt.title("MNIST t-SNE Clusters")
    plt.xlabel("t-SNE Dimension 1")
    plt.ylabel("t-SNE Dimension 2")
    print('t-SNE Plot')

def main():
    # All features
    all_features_evaluation()
    # PCA
    pca_evaluation()
    # LDA
    lda_evaluation()
    # FA
    fa_evaluation()
    # TSNE Plot
    plot_tsne()
    plt.show()

X_train, y_train, X_test, y_test = get_train_test_mnist()

if __name__ == '__main__':
    main()