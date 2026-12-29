from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

X = [[1.0], [2.0], [3.0], [4.0]]
y = [0, 0, 1, 1]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y)
data_path = "/tmp/my_data.csv"
