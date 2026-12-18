import numpy as np

n = int(input("Enter number of data points: "))
m = int(input("Enter number of features: "))

X = []

print("\nEnter data points:")

for i in range(n):
    point = list(map(float, input(f"Enter {m} features for point {i+1}: ").split()))

    X.append(point)

X = np.array(X)

k = int(input("\nEnter number of clusters: "))

np.random.seed(42)
indices = np.random.choice(n, k, replace=False)
centroids = X[indices]

while True:
    distances = np.sqrt(np.sum((X[:, np.newaxis] - centroids) ** 2, axis=2))

    labels = np.argmin(distances, axis=1)

    new_centroids = np.array([X[labels == i].mean(axis=0) if np.any(labels == i) else centroids[i] for i in range(k)])

    if np.allclose(centroids, new_centroids):
        break

    centroids = new_centroids

print("\nFinal Centroids:")
print(centroids)

print("\nCluster Assignments:")

for i in range(k):
    print(f"Cluster {i}:")
    print(X[labels == i])
