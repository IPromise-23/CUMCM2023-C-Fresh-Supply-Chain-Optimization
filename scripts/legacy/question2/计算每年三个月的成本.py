import pandas as pd
import os

# 用你的Excel文件路径替换以下两行
excel1_path = r"C:\Users\28645\Desktop\食用菌类每年三周的数据.xlsx"
excel2_path = r"C:\Users\28645\Desktop\附件4修改.xlsx"

# 读取excel1和excel2文件
df1 = pd.read_excel(excel1_path)
df2 = pd.read_excel(excel2_path)

print(df1)
print(df2)

# 初始化一个空的DataFrame，用于存储结果
result_df = pd.DataFrame(columns=['日期', '单品编码', '销售量', '损耗率', '进货量'])

# 遍历excel1中的每一条数据
for index, row in df1.iterrows():
    # 获取日期、商品编码和销售量
    date = row['销售日期']  # 假设日期列名称为'日期'
    product_code = row['单品编码']
    sales_quantity = row['销量(千克)']

    # 在excel2中查找对应的损耗率
    loss_rate = df2[df2['商品编码'] == product_code]['损耗率'].values[0]

    # 计算进货量
    purchase_quantity = sales_quantity / (1 - loss_rate/100)

    # 将结果添加到结果DataFrame中
    result_df = pd.concat([result_df, pd.DataFrame({'日期': [date], '单品编码': [product_code], '销售量': [sales_quantity], '损耗率': [loss_rate], '进货量': [purchase_quantity]})], ignore_index=True)

# 获取当前用户的桌面路径
desktop_path = os.path.expanduser("~/Desktop")

# 设置保存文件的完整路径
output_file = os.path.join(desktop_path, "5月6月的进货量.xlsx")

# 保存结果到新的Excel文件
result_df.to_excel(output_file, index=False)

print(f"结果已保存到新的Excel文件: {output_file}")
