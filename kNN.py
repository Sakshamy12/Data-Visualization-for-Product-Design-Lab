import numpy as np

no_of_training_samples = int(input("Enter number of training samples: "))
no_of_features = int(input("Enter number of features: "))

X_train = []
y_train = []

print("\nEnter training data:")

for i in range(no_of_training_samples):
    features = list(map(float, input(f"Enter {no_of_features} features for sample {i+1}: ").split()))

    label = int(input("Enter class label (0 or 1): "))

    X_train.append(features)
    y_train.append(label)

X_train = np.array(X_train)
y_train = np.array(y_train)

print("\nEnter data point to predict:")

X_test = np.array(list(map(float, input(f"Enter {no_of_features} features: ").split())))

k = int(input("Enter value of K: "))

distances = np.sqrt(np.sum((X_train - X_test) ** 2, axis=1))

indices = np.argsort(distances)[:k]

nearest_labels = y_train[indices]

classes, counts = np.unique(nearest_labels, return_counts=True)

prediction = classes[np.argmax(counts)]

print("\nPredicted Class:", prediction)
