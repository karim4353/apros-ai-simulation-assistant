from sklearn.ensemble import IsolationForest

def train_iforest(X):
    clf = IsolationForest(random_state=0).fit(X)
    return clf
