## SMOTE
import pandas as pd
from imblearn.over_sampling import SMOTE
##Load the dataset
df = pd.read_csv('creditcard.csv')
# Separate features (X) and target variable (y)
X = df.drop('Class', axis=1)
y = df['Class']
# Instantiate the random oversampler
oversampler = SMOTE(random_state=42)
# Oversample the dataset
X_resampled, y_resampled = oversampler.fit_resample(X, y)
# Combine resampled features and target variable into a new DataFrame
df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Class'])], axis=1)
# Save the balanced dataset to a new CSV file
df_resampled.to_csv('balanced_SMOTE.csv', index=False)
print("Balanced dataset saved successfully!")

### NearMiss
import pandas as pd
from imblearn.under_sampling import NearMiss
# Load the dataset
df = pd.read_csv('creditcard.csv')
# Separate features (X) and target variable (y)
X = df.drop('Class', axis=1)
y = df['Class']
# Instantiate the random undersampler
undersampler = NearMiss(version=3)
# Undersample the dataset
X_resampled, y_resampled = undersampler.fit_resample(X, y)
# Combine resampled features and target variable into a new DataFrame
df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Class'])], axis=1)
# Save the balanced dataset to a new CSV file
df_resampled.to_csv('balanced_NearMiss.csv', index=False)
print("Balanced dataset saved successfully!")

### UnderSampling
import pandas as pd
from imblearn.under_sampling import RandomUnderSampler
# Load the dataset
df = pd.read_csv('creditcard.csv')
# Separate features (X) and target variable (y)
X = df.drop('Class', axis=1)
y = df['Class']
# Instantiate the random undersampler
undersampler = RandomUnderSampler(random_state=42)
# Undersample the dataset
X_resampled, y_resampled = undersampler.fit_resample(X, y)
# Combine resampled features and target variable into a new DataFrame
df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Class'])], axis=1)
# Save the balanced dataset to a new CSV file
df_resampled.to_csv('balanced_Under.csv', index=False)
print("Balanced dataset saved successfully!")

## OverSampling
import pandas as pd
from imblearn.over_sampling import RandomOverSampler
# Load the dataset
df = pd.read_csv('creditcard.csv')
# Separate features (X) and target variable (y)
X = df.drop('Class', axis=1)
y = df['Class']
# Instantiate the random oversampler
oversampler = RandomOverSampler(random_state=42)
# Oversample the dataset
X_resampled, y_resampled = oversampler.fit_resample(X, y)
# Combine resampled features and target variable into a new DataFrame
df_resampled = pd.concat([pd.DataFrame(X_resampled, columns=X.columns), pd.DataFrame(y_resampled, columns=['Class'])], axis=1)
# Save the balanced dataset to a new CSV file
df_resampled.to_csv('balanced_Over.csv', index=False)
print("Balanced dataset saved successfully!")