# # # # import numpy as np

# # # # a = np.array([1, 2, 3])
# # # # b = np.array([4,5,6])
# # # # print(a + b)
# # # # print(np.mean(a))

# # # import pandas as pd

# # # df = pd.read_csv("student.csv")
# # # print(df.head())
# # # print(df["marks"].mean())

# # from sklearn.linear_model import LinearRegression
# # import numpy as np

# # X = np.array([[1], [2], [3], [4], [5]])
# # Y = np.array([2,3,4,5,6,])

# # model = LinearRegression()
# # model.fit(X,Y)
# # print(model.predict([[4]]))

# import matplotlib.pyplot as plt

# X = [1,2,3,4,5]
# Y = [2,3,4,5,6]

# plt.plot(X,Y)
# plt.xlabel("Hour studied")
# plt.ylabel("Marks obtained")

# plt.show()

# import seaborn as sns
# import pandas as pd
# import matplotlib.pyplot as plt

# df = pd.DataFrame({
#     "hours": [1,2,3,4,5,6],
#     "marks": [20,30,10,40,50,100]
# })
# sns.scatterplot(x = "hours", y = "marks", data = df)

# plt.show()