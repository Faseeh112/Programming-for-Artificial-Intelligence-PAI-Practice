from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
# Define custom order for temperature and taste categories
temperature_order = ['Cold', 'Warm', 'Hot']
taste_order = ['Sour', 'Sweet', 'Salty']
# Sample dataset with temperature and taste
data = {
 'Temperature': ['Hot', 'Cold', 'Warm', 'Warm', 'Hot', 'Cold'],
 'Taste': ['Sour', 'Sweet', 'Salty', 'Sweet', 'Sour', 'Salty']
}
df = pd.DataFrame(data)
# Initialize OrdinalEncoder with custom orders
ordinal_encoder = OrdinalEncoder(categories=[temperature_order,taste_order])
# Fit and transform the data
encoded_data = ordinal_encoder.fit_transform(df[['Temperature', 'Taste']])
# Replace the encoded categories in the original DataFrame
df[['Temperature_Encoded', 'Taste_Encoded']] = encoded_data
print("Original Data:")
print(df)

from sklearn.preprocessing import LabelEncoder
import pandas as pd
# Sample dataset with temperature and taste
data = {
 'Temperature': ['Hot', 'Cold', 'Warm', 'Warm', 'Hot', 'Cold'],
 'Taste': ['Sour', 'Sweet', 'Salty', 'Sweet', 'Sour', 'Salty'],
 'Target': ['Good', 'Bad', 'Good', 'Bad', 'Good', 'Bad']
}
# Convert dictionary to DataFrame
df = pd.DataFrame(data)
# Initialize LabelEncoder
label_encoder = LabelEncoder()
# Apply LabelEncoder to the target column
df['Target_Encoded'] = label_encoder.fit_transform(df['Target'])
print("Original Data:")
print(df)

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OrdinalEncoder
import pandas as pd
data=pd.read_csv("lab8task.csv")
df=pd.DataFrame(data)
Quali_order = ['SSC', 'HSSC', 'Bachelor','Master','Mphil','PHD']
Gen_order=['Male','Female']
Rema_order = ['Excellent', 'Good', 'Average','Poor']
ordinal_encoder = OrdinalEncoder(categories=[Quali_order,Rema_order,Gen_order])
encoded_data = ordinal_encoder.fit_transform(df[['Qualification', 'Remarks','Gender']])
new_df=pd.DataFrame()
new_df[['Qualification', 'Remarks','Gender']]=encoded_data
new_df['color']=df['color']

label_encoder = LabelEncoder()
# Target_Encoded = label_encoder.fit_transform(df['Gender'])
# new_df['Gender']=Target_Encoded
Target_Encoded = label_encoder.fit_transform(df['class'])
new_df['Class']=Target_Encoded
# new_df[['Gender','class']] = label_encoder.fit_transform(df[['Gender','class']])
# new_df[['Gender','class']]=Target_Encoded
print(new_df)
new_df.to_csv("After data.csv")