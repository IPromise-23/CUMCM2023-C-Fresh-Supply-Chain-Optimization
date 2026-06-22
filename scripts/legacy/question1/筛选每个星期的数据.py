import pandas as pd

# 读取原始Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\每日销售数据_2020-07至2023-06（花叶类）.xlsx")

# 添加一个星期几的列
df['星期几'] = df['销售日期'].dt.strftime('%A')

# 获取唯一的星期几值
unique_weekdays = df['星期几'].unique()

# 遍历每个星期几值
for weekday in unique_weekdays:
    # 根据星期几值筛选数据
    filtered_data = df[df['星期几'] == weekday]

    # 创建一个新的Excel文件并将数据保存到其中
    file_name = f"week_{weekday}.xlsx"
    with pd.ExcelWriter(file_name, engine='xlsxwriter') as writer:
        filtered_data.to_excel(writer, sheet_name=weekday, index=False)

    print(f"保存 {weekday} 的数据到 {file_name}")

    # 计算统计信息
    average = filtered_data['销售量(千克)'].mean()
    std_deviation = filtered_data['销售量(千克)'].std()
    max_value = filtered_data['销售量(千克)'].max()
    min_value = filtered_data['销售量(千克)'].min()

    print(f"星期{weekday}的统计信息:")
    print(f"平均值: {average:.2f} 千克")
    print(f"标准差: {std_deviation:.2f} 千克")
    print(f"最大值: {max_value:.2f} 千克")
    print(f"最小值: {min_value:.2f} 千克")
    print()
