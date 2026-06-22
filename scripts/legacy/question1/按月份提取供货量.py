import pandas as pd

# 用您的Excel文件路径替换'your_file.xlsx'
file_path = r"C:\Users\28645\Desktop\花叶类.xlsx"

# 读取Excel文件
df = pd.read_excel(file_path)


# 使用条件筛选，选择“销售日期”列中日期以2020-07开头的行，并对“销量”列求和
sum_of_sales = df[df['销售日期'].dt.strftime('%Y-%m').str.startswith('2020-07')]['销量(千克)'].sum()

print("2020-07开头的销售总量：", sum_of_sales)