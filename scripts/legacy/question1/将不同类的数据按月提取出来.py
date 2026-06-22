import pandas as pd

# 用您的Excel文件路径替换'your_file.xlsx'
file_path = r"C:\Users\28645\Desktop\花菜类.xlsx"

# 读取Excel文件
df = pd.read_excel(file_path)

# 将销售日期列转换为日期类型
df['销售日期'] = pd.to_datetime(df['销售日期'])

# 创建一个新的DataFrame来保存结果
result_df = pd.DataFrame(columns=['销售日期范围', '销售总量(千克)'])

# 从2020-07到2023-06每个月循环，计算销售总量并添加到结果DataFrame
current_date = pd.to_datetime('2020-07-01')
end_date = pd.to_datetime('2023-06-30')
while current_date <= end_date:
    next_date = current_date + pd.DateOffset(months=1)
    date_condition = (df['销售日期'] >= current_date) & (df['销售日期'] < next_date)
    sum_of_sales = df[date_condition]['销量(千克)'].sum()
    result_df = pd.concat([result_df, pd.DataFrame({'销售日期范围': [current_date.strftime('%Y-%m')], '销售总量(千克)': [sum_of_sales]})], ignore_index=True)
    current_date = next_date

# 将结果保存到桌面上的新Excel文件
result_df.to_excel(r"C:\Users\28645\Desktop\销售总量_2020-07至2023-06.xlsx", index=False)

print("销售总量已保存到桌面的新Excel文件中。")
