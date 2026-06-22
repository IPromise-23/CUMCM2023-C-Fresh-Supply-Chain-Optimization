import pandas as pd
import os

# 用你的Excel文件路径替换'your_file.xlsx'
file_path = r"C:\Users\28645\Desktop\销售数据.xlsx"

# 读取Excel文件
df = pd.read_excel(file_path)

# 将销售日期列转换为日期类型
df['销售日期'] = pd.to_datetime(df['销售日期'])

# 筛选出指定日期范围内的数据（从2023-05-01到2023-06-30）
start_date = pd.to_datetime('2023-05-01')
end_date = pd.to_datetime('2023-06-30')
filtered_df = df[(df['销售日期'] >= start_date) & (df['销售日期'] <= end_date)]

# 按照单品编码和销售日期进行分组，并计算销售额的总和
grouped_df = filtered_df.groupby(['单品编码', '销售日期'])['销售额'].sum().reset_index()

# 将结果保存到桌面上的新Excel文件
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_file = os.path.join(desktop_path, '销售额汇总_2023-05至2023-06.xlsx')
grouped_df.to_excel(output_file, index=False)

print("销售额汇总数据已保存到桌面的新Excel文件中。")
