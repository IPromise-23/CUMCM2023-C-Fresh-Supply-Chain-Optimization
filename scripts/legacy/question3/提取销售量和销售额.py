import pandas as pd
import os
# 读取第一个Excel表
df1 = pd.read_excel(r"C:\Users\28645\Desktop\6-24到6-30号数据（售货额）.xlsx")

# 读取第二个Excel表
df2 = pd.read_excel(r"C:\Users\28645\Desktop\6-24到6-30数据（售货量）.xlsx")

# 获取每一列的列名
column_names1 = df1.columns
column_names2 = df2.columns

# 创建一个新的Excel文件，用于存储提取出来的数据
with pd.ExcelWriter('合并并计算后的表格.xlsx', engine='xlsxwriter') as writer:
    # 遍历每一列，将每一对对应的列数据保存到新表中，并计算第一列除以第二列的值存储在第三列
    for col1, col2 in zip(column_names1, column_names2):
        col1_str = str(col1)
        col2_str = str(col2)

        # 计算第一列除以第二列的值
        merged_df = pd.DataFrame({
            f'{col1_str}_表1': df1[col1],
            f'{col2_str}_表2': df2[col2],
            f'{col1_str}/{col2_str}': df1[col1] / df2[col2]  # 新的列用于存储计算结果
        })

        merged_df.to_excel(writer, sheet_name=col1_str, index=False)
# 读取原始Excel文件
input_file = r'D:\python国赛C题\第三问\合并并计算后的表格.xlsx'
df = pd.read_excel(input_file, sheet_name=None)
# 创建一个文件夹来存储输出文件
output_folder = os.path.expanduser("~/Desktop/输出文件夹")
os.makedirs(output_folder, exist_ok=True)

# 遍历每个工作表并将其保存为单独的Excel文件
for sheet_name, sheet_df in df.items():
    output_file = os.path.join(output_folder, f"{sheet_name}.xlsx")
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)

print(f"数据已保存到文件夹：{output_folder}")