# import pandas as pd
# import numpy as np
#
# data = {'value': [0,1,3,5,3,6,4,3,9,2,9,1000]}
# data = pd.DataFrame(data)
#
# # Assuming 'data' is your DataFrame with the column 'value' containing your data
# # Replace 'data' and 'value' with your actual DataFrame and column name
#
# # Calculate quartiles and IQR
# Q1 = data['value'].quantile(0.25)
# Q3 = data['value'].quantile(0.75)
# IQR = Q3 - Q1
#
# # Define outlier bounds
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR
#
# # Identify outliers
# outliers = data[(data['value'] < lower_bound) | (data['value'] > upper_bound)]
#
# # Print or use outliers as needed
# print("Outliers identified:")
# print(outliers)



# import numpy as np
#
# # Generate random dataset
# np.random.seed(42)
# data = np.random.randn(1000)
#
# # Calculate percentiles
# lower_bound = np.percentile(data, 5)
# upper_bound = np.percentile(data, 95)
#
# # Identify outliers
# outliers = data[(data < lower_bound) | (data > upper_bound)]
#
# # Print results
# print(f"Lower bound: {lower_bound}")
# print(f"Upper bound: {upper_bound}")
# print(f"Number of outliers: {len(outliers)}")
# print(f"Outliers: {outliers}")


import numpy as np
import pandas as pd
from scipy import stats

# Example dataset
data = np.array([10, 12, 12, 12, 13, 14, 14, 15, 16, 98])

# Convert to pandas DataFrame if needed
df = pd.DataFrame(data, columns=['Data'])

# Calculate z-scores
df['z_score'] = stats.zscore(df['Data'])

# Identify outliers (z-score > 3 or z-score < -3)
outliers = df[(df['z_score'] > 3) | (df['z_score'] < -3)]

print("Outliers:\n", outliers)