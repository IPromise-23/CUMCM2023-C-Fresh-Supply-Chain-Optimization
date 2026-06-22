import pandas as pd
import os
# 读取包含数据的Excel文件
df = pd.read_excel(r"C:\Users\28645\Desktop\第三问 提取24-30号的数据.xlsx")

# 获取唯一的单品编码列表
unique_codes = df['单品编码'].unique()

# 获取桌面路径
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")

# 创建一个Excel Writer对象来写入数据到不同的工作表
output_file = os.path.join(desktop_path, 'output.xlsx')
writer = pd.ExcelWriter(output_file, engine='openpyxl')

# 循环遍历每个单品编码，将数据写入不同的工作表
for code in unique_codes:
    filtered_df = df[df['单品编码'] == code]
    filtered_df.to_excel(writer, sheet_name=str(code), index=False)

# 保存并关闭Excel Writer对象
writer.close()


print(f"Excel文件已保存到桌面: {output_file}")