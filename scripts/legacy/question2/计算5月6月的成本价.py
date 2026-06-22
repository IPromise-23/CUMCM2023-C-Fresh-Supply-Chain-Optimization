import pandas as pd
import os
# 用你的Excel文件路径替换以下三行
excel1_path = r"C:\Users\28645\Desktop\水生根茎六月.xlsx"
excel2_path = r"C:\Users\28645\Desktop\C题\附件3.xlsx"
excel3_path = r"C:\Users\28645\Desktop\C题\附件4.xlsx"

# 读取三个Excel文件
df1 = pd.read_excel(excel1_path)
df2 = pd.read_excel(excel2_path)
df3 = pd.read_excel(excel3_path)

# 初始化一个空的DataFrame，用于存储结果
result_df = pd.DataFrame(columns=['销售日期', '单品编码', '销售量', '批发价', '损耗率'])

# 遍历excel1中的每一条数据
for index, row in df1.iterrows():
    # 从excel1中获取销售日期和单品编码
    sales_date = row['销售日期']
    product_code = row['单品编码']

    # 在excel2中查找对应的批发价
    wholesale_price = df2[(df2['单品编码'] == product_code) & (df2['日期'] == sales_date)]['批发价格(元/千克)'].values[0]

    # 在excel3中查找对应的损耗率
    loss_rate = df3[df3['单品编码'] == product_code]['损耗率'].values[0]

    # 将结果添加到结果DataFrame中
    result_df = result_df.append({'销售日期': sales_date, '单品编码': product_code, '销售量': row['销售量'],
                                  '批发价': wholesale_price, '损耗率': loss_rate}, ignore_index=True)

# 获取当前用户的桌面路径
desktop_path = os.path.expanduser("~/Desktop")

# 设置保存文件的完整路径
output_file = os.path.join(desktop_path, "成本1.xlsx")

# 保存结果到新的Excel文件
result_df.to_excel(output_file, index=False)

print(f"结果已保存到桌面的Excel文件: {output_file}")
