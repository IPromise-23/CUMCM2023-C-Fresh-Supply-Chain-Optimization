import pandas as pd

# 读取原始Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\成本收益（花叶类）.xlsx")

# 按日期对成本和销售额进行求和
df_grouped = df.groupby('日期').agg({'成本': 'sum', '销售额': 'sum'}).reset_index()

# 创建新的Excel文件并保存到桌面
output_file = '~/Desktop/总成本和总销售额.xlsx'  # 请替换为你想要的文件名和路径
df_grouped.to_excel(output_file, index=False)

print(f'已生成新的Excel文件：{output_file}')
