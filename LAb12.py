# import numpy as np
# import pandas as pd
# from sklearn.preprocessing import StandardScaler
# exam_scores=pd.read_csv("train.csv")
# exam_scores=np.asarray(exam_scores)
# scaler = StandardScaler()
# z_scores = scaler.fit_transform(exam_scores)
# print("\nZ-Score Normalized Scores:\n", z_scores)
#
# from sklearn.preprocessing import MinMaxScaler
# scaler = MinMaxScaler()
# min_max_scaled = scaler.fit_transform(exam_scores)
# print("Min-Max Scaled Scores:", min_max_scaled.flatten())

import pandas as pd
import numpy as np
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
import seaborn as sns
df=pd.read_csv('train.csv')[['Age','Pclass','SibSp','Parch','Survived']]
df.dropna(inplace=True)
X=df.iloc[:,0:4]
Y=df.iloc[:,-1]
mean=np.mean(cross_val_score(LogisticRegression(),X,Y,scoring='accuracy',cv=20))
print(mean)
X['Family_size']=X['SibSp']+X['Parch']+1
def myfunc(num):
    if num==1:
        return 0
    elif num>1 and num<=4:
        return 1
    else:
        return 2
X['Family_type']=X['Family_size'].apply(myfunc)
X.drop(columns=['SibSp','Parch','Family_size'],inplace=True)
mean=np.mean(cross_val_score(LogisticRegression(),X,Y,scoring='accuracy',cv=20))
print(mean)