import os

# 设置目录路径
directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'

# 遍历目录中的所有文件
for filename in os.listdir(directory):
    if filename.endswith('.csv'):
        file_path = os.path.join(directory, filename)
        os.remove(file_path)
        print(f"Deleted {file_path}")
