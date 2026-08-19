# import numpy as np
# import pandas as pd
#
# np.random.seed(23)
#
# mu_vec1 = np.array([0,0,0])
# cov_mat1 = np.array([[1,0,0],[0,1,0],[0,0,1]])
# class1_sample = np.random.multivariate_normal(mu_vec1, cov_mat1, 20)
#
# df = pd.DataFrame(class1_sample,columns=['feature1','feature2','feature3'])
# df['target'] = 1
#
# mu_vec2 = np.array([1,1,1])
# cov_mat2 = np.array([[1,0,0],[0,1,0],[0,0,1]])
# class2_sample = np.random.multivariate_normal(mu_vec2, cov_mat2, 20)
#
# df1 = pd.DataFrame(class2_sample,columns=['feature1','feature2','feature3'])
#
# df1['target'] = 0
#
# df = df._append(df1,ignore_index=True)
#
# df = df.sample(40)
#
# print(df.head())
#
# import plotly.express as px
# #y_train_trf = y_train.astype(str)
# fig = px.scatter_3d(df, x=df['feature1'], y=df['feature2'], z=df['feature3'],
#               color=df['target'].astype('str'))
# fig.update_traces(marker=dict(size=12,line=dict(width=2,color='DarkSlateGrey')),selector=dict(mode='markers'))
#
# fig.show()
#
# # Step 1 - Apply standard scaling
# from sklearn.preprocessing import StandardScaler
# scaler = StandardScaler()
#
# df.iloc[:,0:3] = scaler.fit_transform(df.iloc[:,0:3])
#
# # Step 2 - Find Covariance Matrix
# covariance_matrix = np.cov([df.iloc[:,0],df.iloc[:,1],df.iloc[:,2]])
# print('Covariance Matrix:\n', covariance_matrix)
#
# eigen_values, eigen_vectors = np.linalg.eig(covariance_matrix)
# print(eigen_values)
#
# print(eigen_vectors)
#
# # %pylab inline
#
# from matplotlib import pyplot as plt
# from mpl_toolkits.mplot3d import Axes3D
# from mpl_toolkits.mplot3d import proj3d
# from matplotlib.patches import FancyArrowPatch
#
#
# class Arrow3D(FancyArrowPatch):
#     def __init__(self, xs, ys, zs, *args, **kwargs):
#         FancyArrowPatch.__init__(self, (0,0), (0,0), *args, **kwargs)
#         self._verts3d = xs, ys, zs
#
#     def draw(self, renderer):
#         xs3d, ys3d, zs3d = self._verts3d
#         xs, ys, zs = proj3d.proj_transform(xs3d, ys3d, zs3d, renderer.M)
#         self.set_positions((xs[0],ys[0]),(xs[1],ys[1]))
#         FancyArrowPatch.draw(self, renderer)
#
# fig = plt.figure(figsize=(7,7))
# ax = fig.add_subplot(111, projection='3d')
#
# ax.plot(df['feature1'], df['feature2'], df['feature3'], 'o', markersize=8, color='blue', alpha=0.2)
# ax.plot([df['feature1'].mean()], [df['feature2'].mean()], [df['feature3'].mean()], 'o', markersize=10, color='red', alpha=0.5)
# for v in eigen_vectors.T:
#     a = Arrow3D([df['feature1'].mean(), v[0]], [df['feature2'].mean(), v[1]], [df['feature3'].mean(), v[2]], mutation_scale=20, lw=3, arrowstyle="-|>", color="r")
#     ax.add_artist(a)
# ax.set_xlabel('x_values')
# ax.set_ylabel('y_values')
# ax.set_zlabel('z_values')
#
# plt.title('Eigenvectors')
#
# plt.show()
#
# pc = eigen_vectors[0:2]
# print(pc)
#
# transformed_df = np.dot(df.iloc[:,0:3],pc.T)
# # 40,3 - 3,2
# new_df = pd.DataFrame(transformed_df,columns=['PC1','PC2'])
# new_df['target'] = df['target'].values
# print(new_df.head())
#
# new_df['target'] = new_df['target'].astype('str')
# fig = px.scatter(x=new_df['PC1'], y=new_df['PC2'],color=new_df['target'],color_discrete_sequence=px.colors.qualitative.G10 )
#
# fig.update_traces(marker=dict(size=12,line=dict(width=2,color='DarkSlateGrey')), selector=dict(mode='markers'))
# fig.show()
#
#         ### Task
# # # import numpy as np
# # # import pandas as pd
# # #
# # # np.random.seed(23)
# # # mu_vec1 = np.array([0,0,0])
# # # cov_mat1 = np.array([[1,0,0],[0,1,0],[0,0,1]])
# # #
# # # # data=pd.read_csv("train.csv")
# # # # mu_vec1 = data.iloc[:,6].values
# # # # cov_mat1 = data.iloc[:,[1,2,9]].values
# # #
# # # mu_vec1=np.asarray(mu_vec1)
# # # mu_vec1=np.ndarray.flatten(mu_vec1)
# # # cov_mat1 = np.asarray(cov_mat1)
# # # print(cov_mat1)
# # # print(mu_vec1)
# # #
# # # class1_sample = np.random.multivariate_normal(mu_vec1, cov_mat1, 20)
# # #
# # # df = pd.DataFrame(class1_sample,columns=['feature1','feature2','feature3'])
# # # df['target'] = 1
# # #
# # # mu_vec2 = np.array([1,1,1])
# # # cov_mat2 = np.array([[1,0,0],[0,1,0],[0,0,1]])
# # # class2_sample = np.random.multivariate_normal(mu_vec2, cov_mat2, 20)
# # #
# # # df1 = pd.DataFrame(class2_sample,columns=['feature1','feature2','feature3'])
# # #
# # # df1['target'] = 0
# # #
# # # df = df._append(df1,ignore_index=True)
# # #
# # # df = df.sample(40)
# # #
# # # print(df.head())
# # #
# # # import plotly.express as px
# # # #y_train_trf = y_train.astype(str)
# # # fig = px.scatter_3d(df, x=df['feature1'], y=df['feature2'], z=df['feature3'],color=df['target'].astype('str'))
# # # fig.update_traces(marker=dict(size=12,line=dict(width=2,color='DarkSlateGrey')),selector=dict(mode='markers'))
# # # fig.show()
# # #
# # # # Step 1 - Apply standard scaling
# # # from sklearn.preprocessing import StandardScaler
# # # scaler = StandardScaler()
# # #
# # # df.iloc[:,0:3] = scaler.fit_transform(df.iloc[:,0:3])
# # #
# # # # Step 2 - Find Covariance Matrix
# # # covariance_matrix = np.cov([df.iloc[:,0],df.iloc[:,1],df.iloc[:,2]])
# # # print('Covariance Matrix:\n', covariance_matrix)
# # #
# # # eigen_values, eigen_vectors = np.linalg.eig(covariance_matrix)
# # # print(eigen_values)
# # #
# # # print(eigen_vectors)
# # #
# # # # %pylab inline
# # #
# # # from matplotlib import pyplot as plt
# # # from mpl_toolkits.mplot3d import Axes3D
# # # from mpl_toolkits.mplot3d import proj3d
# # # from matplotlib.patches import FancyArrowPatch
# # #
# # # class Arrow3D(FancyArrowPatch):
# # #     def __init__(self, xs, ys, zs, *args, **kwargs):
# # #         FancyArrowPatch.__init__(self, (0,0), (0,0), *args, **kwargs)
# # #         self._verts3d = xs, ys, zs
# # #
# # #     def draw(self, renderer):
# # #         xs3d, ys3d, zs3d = self._verts3d
# # #         xs, ys, zs = proj3d.proj_transform(xs3d, ys3d, zs3d, renderer.M)
# # #         self.set_positions((xs[0],ys[0]),(xs[1],ys[1]))
# # #         FancyArrowPatch.draw(self, renderer)
# # #
# # # fig = plt.figure(figsize=(7,7))
# # # ax = fig.add_subplot(111, projection='3d')
# # #
# # # ax.plot(df['feature1'], df['feature2'], df['feature3'], 'o', markersize=8, color='blue', alpha=0.2)
# # # ax.plot([df['feature1'].mean()], [df['feature2'].mean()], [df['feature3'].mean()], 'o', markersize=10, color='red', alpha=0.5)
# # # for v in eigen_vectors.T:
# # #     a = Arrow3D([df['feature1'].mean(), v[0]], [df['feature2'].mean(), v[1]], [df['feature3'].mean(), v[2]], mutation_scale=20, lw=3, arrowstyle="-|>", color="r")
# # #     ax.add_artist(a)
# # # ax.set_xlabel('x_values')
# # # ax.set_ylabel('y_values')
# # # ax.set_zlabel('z_values')
# # #
# # # plt.title('Eigenvectors')
# # #
# # # plt.show()
# # #
# # # pc = eigen_vectors[0:2]
# # # print(pc)
# # #
# # # transformed_df = np.dot(df.iloc[:,0:3],pc.T)
# # # # 40,3 - 3,2
# # # new_df = pd.DataFrame(transformed_df,columns=['PC1','PC2'])
# # # new_df['target'] = df['target'].values
# # # print(new_df.head())
# # #
# # # new_df['target'] = new_df['target'].astype('str')
# # # fig = px.scatter(x=new_df['PC1'], y=new_df['PC2'],color=new_df['target'],color_discrete_sequence=px.colors.qualitative.G10 )
# # #
# # # fig.update_traces(marker=dict(size=12,line=dict(width=2,color='DarkSlateGrey')), selector=dict(mode='markers'))
# # fig.show()
#
#
# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.decomposition import PCA
# from sklearn.preprocessing import StandardScaler
#
# # Sample data
# np.random.seed(0)
# data = np.random.rand(100, 5)  # 100 samples, 5 features
#
# # Standardize the data
# scaler = StandardScaler()
# scaled_data = scaler.fit_transform(data)
#
# # Apply PCA
# pca = PCA(n_components=2)  # Reduce to 2 dimensions for visualization
# principal_components = pca.fit_transform(scaled_data)
#
# # Plot the explained variance
# plt.figure(figsize=(8, 6))
# plt.plot(np.cumsum(pca.explained_variance_ratio_), marker='o', linestyle='--')
# plt.xlabel('Number of Components')
# plt.ylabel('Cumulative Explained Variance')
# plt.title('Explained Variance by PCA Components')
# plt.grid(True)
# plt.show()
#
# # Plot the principal components
# plt.figure(figsize=(8, 6))
# plt.scatter(principal_components[:, 0], principal_components[:, 1], edgecolor='k', s=50)
# plt.xlabel('Principal Component 1')
# plt.ylabel('Principal Component 2')
# plt.title('2D PCA')
# plt.grid(True)
# plt.show()
#
# # Print the explained variance ratio
# print('Explained variance ratio:', pca.explained_variance_ratio_)


import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from matplotlib import pyplot as plt

# Seed for reproducibility
np.random.seed(23)

# Data generation
mu_vec1 = np.array([0, 0, 0])
cov_mat1 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
class1_sample = np.random.multivariate_normal(mu_vec1, cov_mat1, 20)

df = pd.DataFrame(class1_sample, columns=['feature1', 'feature2', 'feature3'])
df['target'] = 1

mu_vec2 = np.array([1, 1, 1])
cov_mat2 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
class2_sample = np.random.multivariate_normal(mu_vec2, cov_mat2, 20)

df1 = pd.DataFrame(class2_sample, columns=['feature1', 'feature2', 'feature3'])
df1['target'] = 0

df = pd.concat([df, df1], ignore_index=True).sample(frac=1).reset_index(drop=True)

# 3D Scatter plot using Matplotlib
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
colors = ['r' if target == 0 else 'b' for target in df['target']]

ax.scatter(df['feature1'], df['feature2'], df['feature3'], c=colors, s=50, alpha=0.6)
ax.set_xlabel('Feature 1')
ax.set_ylabel('Feature 2')
ax.set_zlabel('Feature 3')
ax.set_title('3D Scatter Plot of the Dataset')
plt.show()
# Standard Scaling
scaler = StandardScaler()
scaled_features = scaler.fit_transform(df[['feature1', 'feature2', 'feature3']])
# Applying PCA
pca = PCA(n_components=2)
principal_components = pca.fit_transform(scaled_features)
# Creating a new DataFrame with principal components
new_df = pd.DataFrame(data=principal_components, columns=['PC1', 'PC2'])
new_df['target'] = df['target'].values
# 2D Scatter plot using Matplotlib
plt.figure(figsize=(10, 7))
for target, color in zip([0, 1], ['r', 'b']):
    indices = new_df['target'] == target
    plt.scatter(new_df.loc[indices, 'PC1'], new_df.loc[indices, 'PC2'], c=color, s=50, alpha=0.5, label=f'Class {target}')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('2D PCA of the Dataset')
plt.legend()
plt.grid()
plt.show()
