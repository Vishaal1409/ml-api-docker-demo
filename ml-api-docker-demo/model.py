import pickle
from sklearn.tree import DecisionTreeClassifier

# Data: number → even(0) / odd(1)
X = [[1], [2], [3], [4], [5], [6]]
y = [1, 0, 1, 0, 1, 0]

model = DecisionTreeClassifier()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved!")