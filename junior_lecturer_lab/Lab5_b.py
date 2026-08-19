from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
iris = load_iris()
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=11)
model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

#import numpy as np
# from sklearn.metrics import accuracy_score
# from sklearn.model_selection import KFold
# import pandas as pd
# data=pd.read_csv("iris_data.csv")
# X=data.iloc[:,[0,1,2,3]].values
# Y= data.iloc[:,[4]].values
# Y=np.ndarray.flatten(Y)
# k=3
# acclist=[]
# kf=KFold(n_splits=k,random_state=None)
# for train_index,test_index in kf.split(X):
#     X_train, X_test =X[train_index],X[test_index]
#     Y_train, Y_test = Y[train_index], Y[test_index]
#     X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=3)
#     model = LogisticRegression()
#     model.fit(X_train, y_train)
#     y_pred = model.predict(X_test)
#     accuracy = accuracy_score(y_test, y_pred)
#     acclist.append(accuracy)
# print("All Scores = ",acclist)

import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.model_selection import KFold, train_test_split
from sklearn.linear_model import LogisticRegression
import pandas as pd
data = pd.read_csv("iris_data.csv")
X = data.iloc[:, [0, 1, 2, 3]].values
Y = data.iloc[:, [4]].values
Y = np.ndarray.flatten(Y)
k = 3
acclist = []
kf = KFold(n_splits=k, random_state=None)
for train_index, test_index in kf.split(X):
    X_train, X_test = X[train_index], X[test_index]
    Y_train, Y_test = Y[train_index], Y[test_index]
    model = LogisticRegression()
    model.fit(X_train, Y_train)
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(Y_test, y_pred)
    acclist.append(accuracy)
print("All Scores = ", acclist)