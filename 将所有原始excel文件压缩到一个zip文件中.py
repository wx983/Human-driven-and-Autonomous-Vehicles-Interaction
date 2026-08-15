import zipfile
import os

# 定义要压缩的文件夹路径和目标ZIP文件路径
folder_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'
zip_file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/All_excelData_of_All_drivers.zip'

# 创建一个ZIP文件
with zipfile.ZipFile(zip_file_path, 'w') as zipf:
    # 遍历文件夹
    for foldername, subfolders, filenames in os.walk(folder_path):
        for filename in filenames:
            # 确保只处理CSV文件
            if filename.endswith('.xlsx') and 'cut' not in filename and '开始' not in filename:
                # 创建文件的完整路径
                file_path = os.path.join(foldername, filename)
                # 添加文件到ZIP文件中
                zipf.write(file_path, os.path.relpath(file_path, folder_path))

print("所有CSV文件已成功压缩到ZIP文件中。")
