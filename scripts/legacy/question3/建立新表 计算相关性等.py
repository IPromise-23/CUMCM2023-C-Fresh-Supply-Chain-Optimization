import pandas as pd

# 读取原始Excel文件
df = pd.read_excel(r'D:\python国赛C题\第三问\销售总额汇总zong.xlsx')  # 请将 '原始数据.xlsx' 替换为你的文件路径

# 使用pivot方法将数据透视为新的形式
pivot_df = df.pivot(index='销售日期', columns='单品编码', values='销量(千克)')

# 将NaN值（缺失的销售额）替换为0
pivot_df.fillna(0, inplace=True)

# 保存透视后的数据到新的Excel文件
pivot_df.to_excel('销售额透视表1.xlsx')  # 请指定新的Excel文件名

print("已生成新的Excel表格")
