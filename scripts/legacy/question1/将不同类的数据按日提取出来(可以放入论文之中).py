import pandas as pd
#############################################################################################
# 读取r"C:\Users\28645\Desktop\第三问 提取24-30号的数据.xlsx"文件
file_path = r"C:\Users\28645\Desktop\第三问 提取24-30号的数据.xlsx"
szy = pd.read_excel(file_path)
##############################################################################################
szy['销售日期'] = pd.to_datetime(szy['销售日期'])

# 创建一个新的DataFrame来保存每日销售数据
result_df = pd.DataFrame(columns=['销售日期', '销售量(千克)'])

# 从2020-07-01到2023-06-30每天循环，计算销售量并添加到结果DataFrame
kaishishijian = pd.to_datetime('2020-07-01')   # 开始时间
jiezhishijian = pd.to_datetime('2023-06-30')       # 截止时间
while kaishishijian <= jiezhishijian:
    date_condition = (szy['销售日期'] == kaishishijian)
    sum_of_sales = szy[date_condition]['销量(千克)'].sum()
    result_df = pd.concat([result_df, pd.DataFrame({'销售日期': [kaishishijian], '销售量(千克)': [sum_of_sales]})], ignore_index=True)
    kaishishijian += pd.DateOffset(days=1)  # 时间间隔是一天

# 将结果保存到桌面
result_df.to_excel(r"C:\Users\28645\Desktop\每日销售数据24-30.xlsx", index=False)

