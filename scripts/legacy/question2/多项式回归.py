import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 读取数据
df = pd.read_excel(r"C:\Users\28645\Desktop\工作簿9.xlsx")

# 提取 "加权定价" 和 "销售量" 列作为 x 和 y 数据
x = df['单价'].values.reshape(-1, 1)
y = df['销售量(千克)'].values

# 选择多项式的阶数
degree = 2  # 你可以根据需要选择不同的多项式阶数

# 创建多项式特征
poly_features = PolynomialFeatures(degree=degree)
x_poly = poly_features.fit_transform(x)

# 创建多项式回归模型
model = LinearRegression()
model.fit(x_poly, y)

# 预测
y_pred = model.predict(x_poly)

# 评估模型
mse = mean_squared_error(y, y_pred)
r2 = r2_score(y, y_pred)

# 可视化拟合结果
plt.scatter(x, y, label='原始数据')
plt.plot(x, y_pred, color='red', label=f'多项式拟合 (degree={degree})\nMSE={mse:.2f}, R^2={r2:.2f}')
plt.xlabel('加权定价')
plt.ylabel('销售量')
plt.legend()
plt.show()
