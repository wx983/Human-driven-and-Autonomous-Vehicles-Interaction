import pandas as pd
import numpy as np




# 加载 Excel 文件
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_1_cut.xlsx'  # 替换成您文件的路径
df = pd.read_excel(file_path)

# print(df['ActorName'])

actor_name_frequency = df['ActorName'][354:454].value_counts()
unique_actor_names_count = df['ActorName'][354:454].nunique()


print(actor_name_frequency)

print('------------')


print(df['ActorName'][354:454].value_counts()[0])
print(actor_name_frequency[0])
print(unique_actor_names_count)

