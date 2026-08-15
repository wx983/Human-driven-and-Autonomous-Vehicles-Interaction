import pandas as pd
import matplotlib.pyplot as plt


# excel数据，20帧/秒

# Load the data from the CSV file
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_3_cut.csv'  # Replace with your CSV file path

# Read the data into a pandas DataFrame
pupil_data_df = pd.read_csv(file_path, encoding='gbk')

# Filter out the rows where the third column (PupilPositionValid(LEFT)) is 0
valid_pupil_data_df = pupil_data_df[pupil_data_df['PupilPositionValid(LEFT)'] == 1]

# Extracting the valid X and Y positions
x_positions = valid_pupil_data_df['PupilPositionX(LEFT)']
y_positions = valid_pupil_data_df['PupilPositionY(LEFT)']


# Plotting the heat map using a hexbin plot with the 'magma' colormap
plt.figure(figsize=(8, 6))
plt.hexbin(x_positions, y_positions, gridsize=50, cmap='jet', extent=(-0.8, 0.3, 0, 0.4))
plt.colorbar()
plt.title('Heatmap of Gaze Position')
# plt.xlabel('PupilPositionX (LEFT)')
# plt.ylabel('PupilPositionY (LEFT)')
plt.xlabel('Horizontal Gaze Position(LEFT)')
plt.ylabel('Vertical Gaze Position(LEFT)')
plt.xlim(-0.8, 0.3)
plt.ylim(0, 0.4)
plt.show()
