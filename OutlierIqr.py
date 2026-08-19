# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# df = pd.read_csv('placement.csv')
#
# print(df.head())
#
# plt.figure(figsize=(16,5))
# plt.subplot(1,2,1)
# sns.displot(df['cgpa'])
#
# plt.subplot(1,2,2)
# sns.displot(df['placement_exam_marks'])
# plt.show()
#
# print(df['placement_exam_marks'].describe())
#
# sns.boxplot(df['placement_exam_marks'])
#
# # Finding the IQR
# percentile25 = df['placement_exam_marks'].quantile(0.25)
# percentile75 = df['placement_exam_marks'].quantile(0.75)
#
# print(percentile75)
#
# iqr = percentile75 - percentile25
#
# print(iqr)
#
# upper_limit = percentile75 + 1.5 * iqr
# lower_limit = percentile25 - 1.5 * iqr
#
# print("Upper limit",upper_limit)
# print("Lower limit",lower_limit)
#
#
# df[df['placement_exam_marks'] > upper_limit]
#
# df[df['placement_exam_marks'] < lower_limit]
#
#
# new_df = df[df['placement_exam_marks'] < upper_limit]
#
# print(new_df.shape)
#
# # Comparing
#
# plt.figure(figsize=(16,8))
# plt.subplot(2,2,1)
# sns.distplot(df['placement_exam_marks'])
#
# plt.subplot(2,2,2)
# sns.boxplot(df['placement_exam_marks'])
#
# plt.subplot(2,2,3)
# sns.distplot(new_df['placement_exam_marks'])
#
# plt.subplot(2,2,4)
# sns.boxplot(new_df['placement_exam_marks'])
#
# plt.show()
#
# new_df_cap = df.copy()
#
# new_df_cap['placement_exam_marks'] = np.where(
#     new_df_cap['placement_exam_marks'] > upper_limit,
#     upper_limit,
#     np.where(
#         new_df_cap['placement_exam_marks'] < lower_limit,
#         lower_limit,
#         new_df_cap['placement_exam_marks']
#     )
# )
# # np.where(condtion,true,false)
#
# print(new_df_cap.shape)
#
# # Comparing
#
# plt.figure(figsize=(16,8))
# plt.subplot(2,2,1)
# sns.distplot(df['placement_exam_marks'])
#
# plt.subplot(2,2,2)
# sns.boxplot(df['placement_exam_marks'])
#
# plt.subplot(2,2,3)
# sns.distplot(new_df_cap['placement_exam_marks'])
#
# plt.subplot(2,2,4)
# sns.boxplot(new_df_cap['placement_exam_marks'])
#
# plt.show()


import numpy as np

# Sample data
data = [10, 12, 14, 15, 16, 18, 19, 21, 22, 24, 30, 50, 100]

# Convert to a numpy array
data = np.array(data)

# Calculate Q1 (25th percentile) and Q3 (75th percentile)
Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)

# Calculate the IQR
IQR = Q3 - Q1

# Determine the outlier boundaries
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify outliers
outliers = data[(data < lower_bound) | (data > upper_bound)]

print(f"Data: {data}")
print(f"Q1: {Q1}")
print(f"Q3: {Q3}")
print(f"IQR: {IQR}")
print(f"Lower Bound: {lower_bound}")
print(f"Upper Bound: {upper_bound}")
print(f"Outliers: {outliers}")