# import numpy as np
# import pandas as pd
#
# df = pd.read_csv('weight-height.csv')
#
# print(df.head())
#
# print(df.shape)
#
# print(df['Height'].describe())
#
# import seaborn as sns
#
# sns.distplot(df['Height'])
#
# sns.boxplot(df['Height'])
#
# upper_limit = df['Height'].quantile(0.99)
# print(upper_limit)
#
# lower_limit = df['Height'].quantile(0.01)
# print(lower_limit)
#
# new_df = df[(df['Height'] <= 74.78) & (df['Height'] >= 58.13)]
#
# print(new_df['Height'].describe())
#
# print(df['Height'].describe())
#
# sns.distplot(new_df['Height'])
#
# sns.boxplot(new_df['Height'])
#
# # Capping --> Winsorization
# df['Height'] = np.where(df['Height'] >= upper_limit,upper_limit,np.where(df['Height'] <= lower_limit,lower_limit,df['Height']))
#
# print(df.shape)
#
# print(df['Height'].describe())
#
# sns.distplot(df['Height'])
#
# sns.boxplot(df['Height'])

