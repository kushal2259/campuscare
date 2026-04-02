import numpy as np

# Complaint severity values (example data)
complaint_data = np.array([1, 2, 3, 2, 3, 1, 3, 2])

# Cost function (we want to minimize imbalance)
def cost(x):
    return np.sum((complaint_data - x)**2)

# Gradient of cost function
def gradient(x):
    return -2 * np.sum(complaint_data - x)

# Gradient Descent
def optimize():
    x = 5.0
    lr = 0.01

    for i in range(50):
        x = x - lr * gradient(x)

    return round(x, 2)