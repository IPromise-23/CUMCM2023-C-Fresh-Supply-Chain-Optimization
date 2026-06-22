###############################################################################################
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
###############################################################################################
szy = pd.read_excel(r"C:\Users\28645\Desktop\工作簿43.xlsx")
###############################################################################################
# 计算Pearson系数矩阵
wjs = szy.corr()

# 获取排名前5%（不包括系数为1的情况）的Pearson系数
top_5_percent = wjs.unstack().sort_values(ascending=False)
top_5_percent = top_5_percent[top_5_percent != 1].head(int(len(wjs)))

# 提取排名前5%的Pearson系数对应的行和列
top_5_percent_indices = top_5_percent.index
filtered_correlation_matrix = wjs.loc[top_5_percent_indices.get_level_values(0), top_5_percent_indices.get_level_values(1)]

# 创建DataFrame来存储排名前5%的Pearson系数
top_5_percent_df = pd.DataFrame({'Pearson系数': top_5_percent.values}, index=top_5_percent_indices)

# 打印排名前5%的Pearson系数
print("排名前5%的Pearson系数:")
print(top_5_percent_df)

# 将排名前5%的Pearson系数DataFrame保存为Excel文件
result_excel_path = r"C:\Users\28645\Desktop\pearson_results.xlsx"  # 替换YourUsername为你的用户名
top_5_percent_df.to_excel(result_excel_path, index=False)

# 打印保存成功的消息
print(f"结果已保存到 {result_excel_path}")
