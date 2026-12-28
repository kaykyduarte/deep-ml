# --- cell 1 ---
import numpy as np

def train(X, y, W, b):
    """
    Train linear regression weights on standardized data.
    
    Args:
        X: numpy array of shape (n_samples, n_features) -- standardized features
        y: numpy array of shape (n_samples,) -- standardized targets
        W: numpy array of shape (n_features,) -- initial random weights
        b: float -- initial bias (0.0)
    
    Returns:
        W: numpy array of shape (n_features,) -- trained weights
        b: float -- trained bias
    """
    # TODO: implement your training strategy here
    # You can use ANY approach: gradient descent, normal equation,
    # momentum, adaptive learning rates, mini-batching, etc.
    alpha = 0.01
    epochs = 5000
    N = X.shape[0]
    
    for i in range(epochs):
        y_hat = X @ W + b
        err = y_hat - y
        
        gw = (2 * X.T @ err) / N
        gb = 2 * np.mean(err)
        
        W = W - (alpha * gw)
        b = b - (alpha * gb)
        
    return W, b