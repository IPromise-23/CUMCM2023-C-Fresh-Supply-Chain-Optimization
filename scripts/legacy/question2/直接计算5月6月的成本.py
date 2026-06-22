import pandas as pd
import os
# 用你的Excel文件路径替换以下两行
excel1_path = r"C:\Users\28645\Desktop\水生根茎类.xlsx"
excel2_path = r"C:\Users\28645\Desktop\附件4修改.xlsx"

# 读取excel1和excel2文件
df1 = pd.read_excel(excel1_path)
df2 = pd.read_excel(excel2_path)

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

# 按销售日期分组并计算销售总额
total_sales = result_df.groupby('日期')['进货量'].sum().reset_index()
# 保存结果到新的Excel文件
output_file = 'total_sales0.xlsx'
total_sales.to_excel(output_file, index=False)


price_file = r"C:\Users\28645\Desktop\C题\附件3.xlsx"  # 第二张Excel表格，储存进货价

# 读取两张Excel表格
inventory_df = result_df
price_df = pd.read_excel(price_file)

# 初始化一个空的DataFrame，用于存储计算结果
result_df = pd.DataFrame(columns=['日期', '编码', '进货量', '进货价', '成本'])

# 遍历第一张Excel表格中的每一条数据
for index, row in inventory_df.iterrows():
    # 获取日期、编码和进货量
    date = row['日期']  # 假设日期列名称为'日期'
    product_code = row['单品编码']
    purchase_quantity = row['进货量']

    # 在第二张Excel表格中查找对应的进货价
    price_row = price_df[(price_df['日期'] == date) & (price_df['单品编码'] == product_code)]

    if not price_row.empty:
        purchase_price = price_row['批发价格(元/千克)'].values[0]
        cost = purchase_quantity * purchase_price

        # 将结果添加到结果DataFrame中
        new_row = pd.DataFrame({'日期': [date], '编码': [product_code], '进货量': [purchase_quantity], '进货价': [purchase_price], '成本': [cost]})
        result_df = pd.concat([result_df, new_row], ignore_index=True)

# 按销售日期分组并计算销售总额
total_sales = result_df.groupby('日期')['成本'].sum().reset_index()

# 保存结果到新的Excel文件
output_file = 'total_sales.xlsx'
total_sales.to_excel(output_file, index=False)

print(f"计算结果已保存到 {output_file}")