import pandas as pd

# 读取原始Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\5月6月的进货量.xlsx")

# 将销售日期列转换为日期格式
df['日期'] = pd.to_datetime(df['日期'])

# 按销售日期分组并计算销售总额
total_sales = df.groupby('日期')['进货量'].sum().reset_index()

# 保存结果到新的Excel文件
output_file = 'total_sales1.xlsx'
total_sales.to_excel(output_file, index=False)

print(f"计算结果已保存到 {output_file}")
