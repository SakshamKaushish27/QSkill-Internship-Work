import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt # For visualization
# Sample data: experience in years (X) and salary (y)
X = np.array([5, 15, 25, 35, 45, 55]).reshape((-1, 1)) # Reshape X to be a 2D array
y = np.array([5, 20, 14, 32, 22, 38])
model = LinearRegression()
model.fit(X, y)
r_sq = model.score(X, y)
print(f"Coefficient of determination (R-squared): {r_sq}")
print(f"Intercept (b0): {model.intercept_}")
print(f"Slope/Coefficients (b1, ...): {model.coef_}")
y_pred = model.predict(X)
print(f"Predicted responses:\n{y_pred}")

# Predict for a new data point, e.g., 60 years experience
x_new = np.array([60]).reshape((-1, 1))
y_new_pred = model.predict(x_new)
print(f"Prediction for new data (60 yr exp): {y_new_pred}")
plt.scatter(X, y, color='red')
plt.plot(X, y_pred, color='blue', linewidth=2)
plt.xlabel('Independent Variable (X)')
plt.ylabel('Dependent Variable (y)')
plt.title('Linear Regression Fit')
plt.show()
