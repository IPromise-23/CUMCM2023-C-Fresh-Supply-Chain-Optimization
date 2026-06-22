#######################################################################################
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
#######################################################################################
sns.set(font='SimSun')  # 使用中文字体

# 读取桌面销售总量_2020-07至2023-06（按月）.xlsx文件
szy = pd.read_excel(r"C:\Users\28645\Desktop\销售总量_2020-07至2023-06（按月）.xlsx")

# 选择要计算Pearson相关系数的列
lie = ['花叶类', '水生根茎类', '食用菌类',  '辣椒类','花菜类', '茄类']

# 计算Pearson相关系数
correlation_matrix = szy[lie].corr()

# 打印Pearson相关系数矩阵
print("Pearson相关系数:")
print(correlation_matrix)

# 绘制热力图
plt.figure(figsize=(10, 8))  # 图的尺寸大小
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=.5)    # 图表参数
plt.show()