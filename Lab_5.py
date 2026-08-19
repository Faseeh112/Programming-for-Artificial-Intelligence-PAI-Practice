# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# import numpy as np
# # Sample dataset (features and target)
# X = np.array([[1], [2], [3], [4], [5]])
# y = np.array([2, 4, 6, 8, 10])
# # Split the dataset into training and test sets (80% train, 20% test)
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# # Initialize and train the model
# model = LinearRegression()
# model.fit(X_train, y_train)
# # Evaluate the model on the test set
# test_predictions = model.predict(X_test)
# # Print the test predictions and actual values
# print("Test Predictions:", test_predictions)
# print("Actual Values:", y_test)
#
#
# ######## Example#2
# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import accuracy_score
# # Load dataset (example with Iris dataset containing 150 samples)
# iris = load_iris()
# # Features (sepal length, sepal width, petal length, petal width)
# X = iris.data
# # Target labels (species: 0 for Setosa, 1 for Versicolor, 2 for Virginica)
# y = iris.target
# # Split the data into training and testing sets (80% train, 20% test)
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# # Initialize Logistic Regression model
# model = LogisticRegression()
# # Train the model on the training data
# model.fit(X_train, y_train)
# # Predict the labels for the test set
# y_pred = model.predict(X_test)
# # Calculate accuracy
# accuracy = accuracy_score(y_test, y_pred)
# print("Accuracy:", accuracy)


##### Example# 3
from sklearn.datasets import load_boston
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
# Load the Boston Housing dataset consists of 506 samples of houses
boston = load_boston()
X = boston.data
y = boston.target
# Split the data into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)
# Initialize Linear Regression model
model = LinearRegression()
# Train the model on the training data
model.fit(X_train, y_train)
# Predict the target values for the test set
y_pred = model.predict(X_test)
# Evaluate the model's performance
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R-squared:", r2)


# ###### Example# 4
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error, r2_score
# # Generate some sample data
# np.random.seed(42)
# X = np.random.rand(100, 1) * 10 # Generate 100 random values between 0 and 10
# y = 3 * X + 2 + np.random.randn(100, 1) # Linear relationship with some
# # random noise
# # Split the data into training and testing sets (80% train, 20% test)
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)
# # Initialize Linear Regression model
# model = LinearRegression()
# # Train the model on the training data
# model.fit(X_train, y_train)
# # Predict the target values for the test set
# y_pred = model.predict(X_test)
# # Evaluate the model's performance
# mse = mean_squared_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("Mean Squared Error:", mse)
# print("R-squared:", r2)
#
#
# #### Example #5
# from sklearn.model_selection import KFold
# import numpy as np
# # Create some example data
# X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
# y = np.array([1, 2, 3, 4])
# # Initialize KFold with number of splits
# kf = KFold(n_splits=2)
# # Perform cross-validation
# for train_index, test_index in kf.split(X):
#  print("Train Index:", train_index, ", Test Index:", test_index)
#  X_train, X_test = X[train_index], X[test_index]
#  y_train, y_test = y[train_index], y[test_index]
#  print("X_train:", X_train, ", y_train:", y_train)
#  print("X_test:", X_test, ", y_test:", y_test)
#  print()
#
#
# ###### Example# 6
# from sklearn.model_selection import KFold
# import pandas as pd
# #Create dictionary of PAI result, based on PF and Attendance
# dic = {'PF': [90,50,40,60,30,70,30,20,80],
#  'Att': [60,50,70,50,30,40,60,35,20],
#  'Result':[1,1,1,1,0,0,0,0,0]
#  }
# #Convert to Dataframe
# dataset = pd.DataFrame(dic)
# #Separate Features and Target columns
# X = dataset.iloc[:,:2]
# y = dataset['Result']
# # Initialize KFold with number of splits
# kf = KFold(n_splits=3)
# foldNumber = 1
# # Perform cross-validation
# for train_index,test_index in kf.split(X):
#  X_train,X_test = X.iloc[train_index], X.iloc[test_index]
#  y_train,y_test = y.iloc[train_index], y.iloc[test_index]
#  print("====================")
#  print("Fold:",foldNumber)
#  print("====================")
#  print("X_Train:\n",X_train)
#  print("Y_Train:\n",y_train)
#  print()
#  print("X_Test\n",X_test)
#  print("Y_Test\n",y_test)
#  print()
#  foldNumber += 1
#
#
#
# #### Example# 7
# from sklearn.datasets import load_boston
# from sklearn.model_selection import cross_val_score
# from sklearn.linear_model import LinearRegression
# # Load the Boston Housing dataset
# boston = load_boston()
# X = boston.data
# y = boston.target
# # Initialize Linear Regression model
# model = LinearRegression()
# # Perform k-fold cross-validation (let's use k=5 for this example)
# k = 5
# scores = cross_val_score(model, X, y, cv=k,
# scoring='neg_mean_squared_error')
# # Convert the negative MSE scores to positive
# mse_scores = -scores
# # Print the MSE scores for each fold
# print("MSE Scores for each fold:", mse_scores)
# # Calculate the mean and standard deviation of the MSE scores
# mean_mse = mse_scores.mean()
# std_mse = mse_scores.std()
# print("Standard Deviation of MSE:", std_mse)
# print("\nMean MSE:", mean_mse)
#
#
#
# ###### Example# 8
# from sklearn.datasets import load_breast_cancer
# from sklearn.model_selection import cross_val_score
# from sklearn.linear_model import LogisticRegression
# # Load the Breast Cancer Wisconsin dataset
# breast_cancer = load_breast_cancer()
# X = breast_cancer.data
# y = breast_cancer.target
# # Initialize Logistic Regression model
# model = LogisticRegression()
# # Perform k-fold cross-validation (let's use k=5 for this example)
# k = 5
# scores = cross_val_score(model, X, y, cv=k, scoring='accuracy')
# # Print the accuracy scores for each fold
# print("Accuracy Scores for each fold:", scores)
# # Calculate the mean and standard deviation of the accuracy scores
# mean_accuracy = scores.mean()
# std_accuracy = scores.std()
# print("\nMean Accuracy:", mean_accuracy)
# print("Standard Deviation of Accuracy:", std_accuracy)
#
#
# ##### Example# 9
# from sklearn.datasets import load_iris
# from sklearn.model_selection import cross_val_score
# from sklearn.linear_model import LogisticRegression
# # Load the Iris dataset
# iris = load_iris()
# X = iris.data
# y = iris.target
# # Initialize Logistic Regression model
# model = LogisticRegression(max_iter=1000) # Increase max_iter to ensure convergence
# # Perform k-fold cross-validation (let's use k=5 for this example)
# k = 5
# scores = cross_val_score(model, X, y, cv=k, scoring='accuracy')
# # Print the accuracy scores for each fold
# print("Accuracy Scores for each fold:", scores)
# # Calculate the mean and standard deviation of the accuracy scores
# mean_accuracy = scores.mean()
# std_accuracy = scores.std()
# print("\nMean Accuracy:", mean_accuracy)
# print("Standard Deviation of Accuracy:", std_accuracy)
#
#
#
# ##### Example# 10
# from sklearn.model_selection import StratifiedKFold
# import numpy as np
# # Create some example data
# X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
# y = np.array([0, 0, 1, 1]) # Binary classification labels
# # Initialize StratifiedKFold with number of splits
# skf = StratifiedKFold(n_splits=2)
# # Perform cross-validation
# for train_index, test_index in skf.split(X, y):
#  print("Train Index:", train_index, ", Test Index:", test_index)
#  X_train, X_test = X[train_index], X[test_index]
#  y_train, y_test = y[train_index], y[test_index]
#  print("X_train:", X_train, ", y_train:", y_train)
#  print("X_test:", X_test, ", y_test:", y_test)
#  print()
#
#
# ###### Example# 11
# from sklearn.model_selection import StratifiedKFold
# import pandas as pd
# #Create dictionary of PAI result, based on PF and Attendance
# dic = {'PF': [90,50,40,60,30,70,30,20,80],
#  'Att': [60,50,70,50,30,40,60,35,20],
#  'Result':[1,1,1,1,0,0,0,0,0]
#  }
# #Convert to Dataframe
# dataset = pd.DataFrame(dic)
# #Separate Features and Target columns
# X = dataset.iloc[:,:2]
# y = dataset['Result']
# # Initialize StratifiedKFold with number of splits
# skf = StratifiedKFold(n_splits=3)
# foldNumber = 1
# # Perform cross-validation
# for train_index,test_index in skf.split(X,y):
#  X_train,X_test = X.iloc[train_index], X.iloc[test_index]
#  y_train,y_test = y.iloc[train_index], y.iloc[test_index]
#  print("====================")
#  print("Fold:",foldNumber)
#  print("====================")
#  print("X_Train:\n",X_train)
#  print("Y_Train:\n",y_train)
#  print()
#  print("X_Test\n",X_test)
#  print("Y_Test\n",y_test)
#  print()
#  foldNumber += 1