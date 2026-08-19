# import pandas as pd
# from imblearn.under_sampling import RandomUnderSampler
# df = pd.read_csv('customer_churn.csv')
# X = df.drop('Churn', axis=1)
# y = df['Churn']
# undersampler = RandomUnderSampler(random_state=42)
# X_resampled, y_resampled = undersampler.fit_resample(X, y)
# df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Churn'])], axis=1)
# df_resampled.to_csv('churnunder.csv', index=False)
# print("Balanced dataset saved successfully!")
#
# import pandas as pd
# from imblearn.over_sampling import RandomOverSampler
# df = pd.read_csv('customer_churn.csv')
# X = df.drop('Churn', axis=1)
# y = df['Churn']
# oversampler = RandomOverSampler(random_state=42)
# X_resampled, y_resampled = oversampler.fit_resample(X, y)
# df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Churn'])], axis=1)
# df_resampled.to_csv('churnover.csv', index=False)
# print("Balanced dataset saved successfully!")
#
# # from sklearn.preprocessing import LabelEncoder
# # from sklearn.preprocessing import OrdinalEncoder
# # import pandas as pd
# # data=pd.read_csv("customer_churn.csv")
# # df=pd.DataFrame(data)
# # gender = ['Male','Female']
# # Partner=['Yes','No']
# # Dependents=['Yes','No']
# # PhoneService=['Yes','No']
# # MultipleLines=['Yes','No','No phone']
# # InternetService=['DSL','Fiber optic']
# # OnlineSecurity=['Yes','No','No internet']
# # OnlineBackup=['Yes','No','No internet']
# # DeviceProtection=['Yes','No','No internet']
# # TechSupport=['Yes','No','No internet']
# # StreamingTV=['Yes','No','No internet']
# # StreamingMovies=['Yes','No','No internet']
# # Contract=['Month-to-month','One year','']
# # Rema_order = ['Excellent', 'Good', 'Average','Poor']
# # ordinal_encoder = OrdinalEncoder(categories=[Quali_order,Rema_order,Gen_order])
# # encoded_data = ordinal_encoder.fit_transform(df[['Qualification', 'Remarks','Gender']])
# # new_df=pd.DataFrame()
# # new_df[['Qualification', 'Remarks','Gender']]=encoded_data
# # new_df['color']=df['color']
# #
# # label_encoder = LabelEncoder()
# # # Target_Encoded = label_encoder.fit_transform(df['Gender'])
# # # new_df['Gender']=Target_Encoded
# # Target_Encoded = label_encoder.fit_transform(df['class'])
# # new_df['Class']=Target_Encoded
# # # new_df[['Gender','class']] = label_encoder.fit_transform(df[['Gender','class']])
# # # new_df[['Gender','class']]=Target_Encoded
# # print(new_df)
# # new_df.to_csv("After data.csv")
#
# # import pandas as pd
# # from imblearn.over_sampling import SMOTE
# # df = pd.read_csv('customer_churn.csv')
# # X = df.drop('Churn', axis=1)
# # y = df['Churn']
# # oversampler = SMOTE(sampling_strategy='minority')
# # X_resampled, y_resampled = oversampler.fit_resample(X, y)
# # df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns),pd.DataFrame(y_resampled, columns=['Churn'])], axis=1)
# # df_resampled.to_csv('churnsmote.csv', index=False)
# # print("Balanced dataset saved successfully!")
#
#
# ### Answer is not true
# # import pandas as pd
# # from imblearn.over_sampling import SMOTE
# # from sklearn.preprocessing import LabelEncoder
# # df = pd.read_csv('customer_churn.csv')
# # X = df.drop('Churn', axis=1)
# # y = df['Churn']
# # categorical_cols = X.select_dtypes(include=['object']).columns
# # label_encoder = LabelEncoder()
# # # if y.dtype == 'object':
# # y = label_encoder.fit_transform(y)
# # X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
# # oversampler = SMOTE(sampling_strategy='minority')
# # X_resampled, y_resampled = oversampler.fit_resample(X_encoded, y)
# # df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X_encoded.columns), pd.DataFrame(y_resampled, columns=['Churn'])], axis=1)
# # df_resampled.to_csv('churnsmote.csv', index=False)
# # print("Balanced dataset saved successfully!")

import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.preprocessing import LabelEncoder
df = pd.read_csv('customer_churn.csv')
X = df.drop('Churn', axis=1)
y = df['Churn']
categorical_cols = X.select_dtypes(include=['object']).columns
X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
if y.dtype == 'object':
    y = LabelEncoder().fit_transform(y)
oversampler = SMOTE(sampling_strategy='minority')
X_resampled, y_resampled = oversampler.fit_resample(X_encoded, y)
df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X_encoded.columns), pd.DataFrame(y_resampled, columns=['Churn'])], axis=1)
df_resampled.to_csv('churnsmote.csv', index=False)
print("Balanced dataset saved successfully!")


# from sklearn.preprocessing import LabelEncoder
# from sklearn.preprocessing import OrdinalEncoder
# import pandas as pd
# data=pd.read_csv("customer_churn.csv")
# df=pd.DataFrame(data)
# gender = ['Male','Female']
# Partner=['Yes','No']
# Dependents=['Yes','No']
# PhoneService=['Yes','No']
# MultipleLines=['Yes','No','No phone']
# InternetService=['DSL','Fiber optic']
# OnlineSecurity=['Yes','No','No internet']
# OnlineBackup=['Yes','No','No internet']
# DeviceProtection=['Yes','No','No internet']
# TechSupport=['Yes','No','No internet']
# StreamingTV=['Yes','No','No internet']
# StreamingMovies=['Yes','No','No internet']
# Contract=[]
# Rema_order = ['Excellent', 'Good', 'Average','Poor']
# ordinal_encoder = OrdinalEncoder(categories=[Quali_order,Rema_order,Gen_order])
# encoded_data = ordinal_encoder.fit_transform(df[['Qualification', 'Remarks','Gender']])
# new_df=pd.DataFrame()
# new_df[['Qualification', 'Remarks','Gender']]=encoded_data
# new_df['color']=df['color']
#
# label_encoder = LabelEncoder()
# # Target_Encoded = label_encoder.fit_transform(df['Gender'])
# # new_df['Gender']=Target_Encoded
# Target_Encoded = label_encoder.fit_transform(df['class'])
# new_df['Class']=Target_Encoded
# # new_df[['Gender','class']] = label_encoder.fit_transform(df[['Gender','class']])
# # new_df[['Gender','class']]=Target_Encoded
# print(new_df)
# new_df.to_csv("After data.csv")