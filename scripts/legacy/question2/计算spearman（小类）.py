import pandas as pd
from scipy.stats import spearmanr

# 读取包含数据的Excel文件，替换'your_data.xlsx'为实际文件路径
data_df = pd.read_excel(r"C:\Users\28645\Desktop\transposed_data.xlsx")

# 选择要计算Spearman相关系数的列
target_column = '花叶类'  # 替换为你的目标列的名称

# 创建一个空的DataFrame来存储相关系数结果
correlation_df = pd.DataFrame(columns=['列名', 'Spearman相关系数'])

# 遍历其他各列，计算Spearman相关系数并存储结果
for column in data_df.columns:
    if column != target_column:
        spearman_corr, _ = spearmanr(data_df[target_column], data_df[column])
        correlation_df = pd.concat([correlation_df, pd.DataFrame({'列名': [column], 'Spearman相关系数': [spearman_corr]})], ignore_index=True)

# 打印相关系数结果
print("Spearman相关系数:")
print(correlation_df)





