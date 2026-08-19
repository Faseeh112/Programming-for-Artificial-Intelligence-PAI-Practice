import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer

df = pd.read_csv('data_science_job.csv')
# print(df.head())
# print(df.isnull().mean())
X=df.drop(columns=['target'])
print(X)
y = df['target']
# print(y)

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=2)

X_train['city_development_index_99'] = X_train['city_development_index'].fillna(99)
X_train['city_development_index1'] = X_train['city_development_index'].fillna(-1)

X_train['experience_999'] = X_train['experience'].fillna(999)
X_train['experience_minus1'] = X_train['experience'].fillna(-1)

print('Original Age variable variance: ', X_train['experience'].var())
print('Age Variance after 99 wala imputation: ', X_train['experience_99'].var())
print('Age Variance after -1 wala imputation: ', X_train['experience1'].var())

print('Original Fare variable variance: ', X_train['experience'].var())
print('Fare Variance after 999 wala imputation: ', X_train['experience_999'].var())
print('Fare Variance after -1 wala imputation: ', X_train['experience_minus1'].var())
fig = plt.figure()
ax = fig.add_subplot(111)

# original variable distribution
X_train['city_development_index'].plot(kind='kde', ax=ax)

# variable imputed with the median
X_train['city_development_index_99'].plot(kind='kde', ax=ax, color='red')

# variable imputed with the mean
X_train['city_development_index1'].plot(kind='kde', ax=ax, color='green')

# add legends
lines, labels = ax.get_legend_handles_labels()
ax.legend(lines, labels, loc='best')
plt.show()


fig = plt.figure()
ax = fig.add_subplot(111)

# original variable distribution
X_train['experience'].plot(kind='kde', ax=ax)

# variable imputed with the median
X_train['experience_999'].plot(kind='kde', ax=ax, color='red')

# variable imputed with the mean
X_train['experience_minus1'].plot(kind='kde', ax=ax, color='green')

# add legends
lines, labels = ax.get_legend_handles_labels()
ax.legend(lines, labels, loc='best')
plt.show()

X_train.cov()
X_train.corr()


##############
####USING SKLearn
###################
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=2)

imputer1 = SimpleImputer(strategy='constant',fill_value=99)
imputer2 = SimpleImputer(strategy='constant',fill_value=999)

trf = ColumnTransformer([
    ('imputer1',imputer1,['city_development_index']),
    ('imputer2',imputer2,['experience'])
],remainder='passthrough')

trf.fit(X_train)

print("======stats------------")
print(trf.named_transformers_['imputer1'].statistics_)
print("---")
print(trf.named_transformers_['imputer2'].statistics_)
print("======stats------------")
X_train = trf.transform(X_train)
X_test = trf.transform(X_test)

print(X_train)