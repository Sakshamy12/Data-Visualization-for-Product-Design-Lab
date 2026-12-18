import numpy as np

n = int(input("Enter number of training samples: "))
m = int(input("Enter number of features: "))

X = []
y = []

for i in range(n):
    features = list(map(float, input(f"Enter {m} features for sample {i+1}: ").split()))

    label = int(input("Enter class label: "))

    X.append(features)
    y.append(label)

X = np.array(X)
y = np.array(y)

def gini(y):
    classes, counts = np.unique(y, return_counts=True)

    probabilities = counts / len(y)

    return 1 - np.sum(probabilities ** 2)


def best_split(X, y):
    best_gini = float('inf')
    best_feature = None
    best_threshold = None

    for feature in range(X.shape[1]):
        values = np.unique(X[:, feature])

        for threshold in values:
            left = y[X[:, feature] <= threshold]
            right = y[X[:, feature] > threshold]

            if len(left) == 0 or len(right) == 0:
                continue

            weighted_gini = (len(left) / len(y) * gini(left) + len(right) / len(y) * gini(right))

            if weighted_gini < best_gini:
                best_gini = weighted_gini
                best_feature = feature
                best_threshold = threshold

    return best_feature, best_threshold

def build_tree(X, y):
    if len(np.unique(y)) == 1:
        return y[0]

    feature, threshold = best_split(X, y)

    if feature is None:
        classes, counts = np.unique(y, return_counts=True)
        return classes[np.argmax(counts)]

    left_indices = X[:, feature] <= threshold
    right_indices = X[:, feature] > threshold

    left_tree = build_tree(X[left_indices], y[left_indices])
    right_tree = build_tree(X[right_indices], y[right_indices])

    return (feature, threshold, left_tree, right_tree)

def predict(tree, point):
    if not isinstance(tree, tuple):
        return tree

    feature, threshold, left_tree, right_tree = tree

    if point[feature] <= threshold:
        return predict(left_tree, point)
    else:
        return predict(right_tree, point)

tree = build_tree(X, y)

print("\nEnter data point to predict:")

test_point = np.array(list(map(float, input(f"Enter {m} features: ").split())))

result = predict(tree, test_point)

print("\nPredicted Class:", result)
