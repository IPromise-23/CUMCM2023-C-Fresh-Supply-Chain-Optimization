import pandas as pd
#############################################################################
# 读取"C:\Users\28645\Desktop\工作簿32.xlsx"文件
szy = pd.read_excel(r"C:\Users\28645\Desktop\工作簿32.xlsx")
#############################################################################
# 将表中“销售日期”列转化成对应的日期格式
szy['销售日期'] = pd.to_datetime(szy['销售日期'])

# 按销售日期分组并计算销售总额
t_s = szy.groupby('销售日期')['销售额'].sum().reset_index()

# 保存结果到新的Excel文件
output_file = 'total_sales.xlsx'
t_s.to_excel(output_file, index=False)

