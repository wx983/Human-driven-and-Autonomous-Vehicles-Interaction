import pandas as pd
import matplotlib.pyplot as plt
import os

# excel数据，20帧/秒

directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'

x_focus_1 = []
y_focus_1 = []

x_focus_2 = []
y_focus_2 = []

x_focus_3 = []
y_focus_3 = []

for filename in os.listdir(directory):
    if filename.endswith('.csv') and 'cut' in filename and 'AV' in filename:
        pupil_data_df = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 
        valid_pupil_data_df = pupil_data_df[pupil_data_df['PupilPositionValid(RIGHT)'] == 1]

        x_focus_1.extend(valid_pupil_data_df['PupilPositionX(RIGHT)'][140:180].values)
        y_focus_1.extend(valid_pupil_data_df['PupilPositionY(RIGHT)'][140:180].values)

        x_focus_2.extend(valid_pupil_data_df['PupilPositionX(RIGHT)'][180:220].values)
        y_focus_2.extend(valid_pupil_data_df['PupilPositionY(RIGHT)'][180:220].values)

        x_focus_3.extend(valid_pupil_data_df['PupilPositionX(RIGHT)'][220:260].values)
        y_focus_3.extend(valid_pupil_data_df['PupilPositionY(RIGHT)'][220:260].values)


# 前 3 秒 -前 1 秒：[140:180]
# 前 1 秒 –后 1 秒：[180:220]
# 后 1 秒 –后 3 秒：[220:260]

# magma  Reds

# Plotting the heat map using a hexbin plot with the 'magma' colormap
plt.figure(figsize=(18, 4))

plt.subplot(1,3,1)
plt.hexbin(x_focus_1, y_focus_1, gridsize=50, cmap='Reds', extent=(-1, 1, -1, 1), vmax=100)
plt.colorbar()
#plt.title('Heatmap of Focus Positions')
plt.xlabel('FocusPositionX', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('FocusPositionY', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.xlim(-1,1)
plt.ylim(-1, 1)

plt.subplot(1,3,2)
plt.hexbin(x_focus_2, y_focus_2, gridsize=50, cmap='Reds', extent=(-1, 1, -1, 1), vmax=100)
plt.colorbar()
#plt.title('Heatmap of Focus Positions')
plt.xlabel('FocusPositionX', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('FocusPositionY', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.xlim(-1,1)
plt.ylim(-1, 1)

plt.subplot(1,3,3)
plt.hexbin(x_focus_3, y_focus_3, gridsize=50, cmap='Reds', extent=(-1, 1, -1, 1), vmax=100)
plt.colorbar()
#plt.title('Heatmap of Focus Positions')
plt.xlabel('FocusPositionX', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('FocusPositionY', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.xlim(-1,1)
plt.ylim(-1, 1)

# plt.show()
plt.savefig("眼动焦点分布图_AV.png", dpi=300, format="png", bbox_inches='tight')