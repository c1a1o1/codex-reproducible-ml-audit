from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X = [[1.0], [2.0], [3.0], [4.0]]
y = [0, 0, 1, 1]
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)
