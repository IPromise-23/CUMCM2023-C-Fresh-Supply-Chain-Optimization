import pandas as pd

# 读取Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\不考虑打折的情况.xlsx")

# 使用groupby()和sum()函数按日期和编码进行分组并计算销售总额
result = df.groupby(['销售日期', '单品编码'])['销量(千克)'].sum().reset_index()

# 将结果保存到新的Excel文件中
result.to_excel('销售总额汇总zong.xlsx', index=False)