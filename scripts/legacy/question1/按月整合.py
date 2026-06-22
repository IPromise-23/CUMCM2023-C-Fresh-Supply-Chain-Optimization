import pandas as pd
import os

# 读取包含数据的Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\问题一分为6个表\花叶类.xlsx")

# 转换销售日期列为日期类型
df['销售日期'] = pd.to_datetime(df['销售日期'])

# 筛选销售日期在指定范围内的数据（从2020-07到2023-06）
start_date = '2020-07-01'
end_date = '2023-06-30'
filtered_df = df[(df['销售日期'] >= start_date) & (df['销售日期'] <= end_date)]

# 创建一个新的DataFrame来存储每个编码的每个月总销量
monthly_sales = pd.DataFrame(columns=['单品编码', '销售月份', '总销量'])

# 遍历每个单品编码
unique_codes = filtered_df['单品编码'].unique()
for code in unique_codes:
    code_df = filtered_df[filtered_df['单品编码'] == code]
    code_df['销售月份'] = code_df['销售日期'].dt.strftime('%Y-%m')
    monthly_sales_df = code_df.groupby(['单品编码', '销售月份'])['销量(千克)'].sum().reset_index()
    monthly_sales = pd.concat([monthly_sales, monthly_sales_df])

# 获取桌面路径
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")

# 创建一个Excel Writer对象来写入数据到新表
output_file = os.path.join(desktop_path, '按月整合1.xlsx')
monthly_sales.to_excel(output_file, index=False)

print(f"每个月总销量数据已保存到桌面: {output_file}")
