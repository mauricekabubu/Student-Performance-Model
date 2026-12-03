from sklearn.linear_model import LinearRegression

# Training data
X = [[50], [80], [120], [150]]
y = [2000000, 3500000, 5000000, 6500000]

# Create the model
model = LinearRegression()

# Train the model
model.fit(X, y)

# Predict the price of a 100m² house
prediction = model.predict([[100]])

print("Predicted price:", prediction[0])