import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from matplotlib.pyplot import MultipleLocator
#从pyplot导入MultipleLocator类，这个类用于设置刻度间隔

# treatment start index
treatment_indexes = [213,211,209,210,213,212,\
                     207,217,216,180,202,191,\
                    212,202,186,176,192,204,\
                    222,209,195,189,251,\
                    215,198,206,218,215,190,\
                    196,201,210,186,210,202,\
                    182,211,192,192,202,200,\
                    369,398,\
                    213,207,194,209,200,197,\
                    210,214,216,202,224,193,\
                    215,230,\
                    191,209,212,207,216,189,\
                    200,193,\
                    195,215,215,154,202,212,\
                    199,217,208,202,222,206,\
                    210,209,213,214,206,207,\
                    197,213,227,195,208,180,\
                    190,207,206,219,208,212,\
                    190,197,194,205,207,199,\
                    224,223,180,221,\
                    199,203,199,222,189,203]


# excel数据，20帧/秒

# Replace with the actual directory where your excel files are stored
directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'
# file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_1_cut.csv'  # Replace with your CSV 


timeHeadWay_1 = []
timeToCollision_1 = []
leadingVechileVel_1 = []
new_leadingVechileVel_1 = []

timeHeadWay_2 = []
timeToCollision_2 = []
leadingVechileVel_2 = []
new_leadingVechileVel_2 = []

timeHeadWay_3 = []
timeToCollision_3 = []
leadingVechileVel_3 = []
new_leadingVechileVel_3 = []

time_11, time_12 = -160, -60
time_21, time_22 = -60, 80
time_31, time_32 = 80, 180

count = 0
for filename in os.listdir(directory):
    if filename.endswith('.csv') and 'cut' in filename and 'HV' in filename:
        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['VehicleVel(单位:cm/s)'] = dataframe['VehicleVel(单位:cm/s)'] / 100
        dataframe['IntersectionVehicleVel(单位:cm/s)'] = dataframe['IntersectionVehicleVel(单位:cm/s)'] / 100

        # 剔除掉异常值数据，否则画出来的图会很奇怪
        dataframe = dataframe[dataframe['VehicleVel(单位:cm/s)'] >= 0]
        #dataframe = dataframe[dataframe['VehicleVel(单位:cm/s)'] < 50]

        timeHeadWay_1.extend(dataframe['IntersectionVehicleVel(单位:cm/s)'][treatment_indexes[count]+time_11:treatment_indexes[count]+time_12].values)
        leadingVechileVel_1.extend(dataframe['VehicleVel(单位:cm/s)'][treatment_indexes[count]+time_11:treatment_indexes[count]+time_12].values)

        timeHeadWay_2.extend(dataframe['IntersectionVehicleVel(单位:cm/s)'][treatment_indexes[count]+time_21:treatment_indexes[count]+time_22].values)
        leadingVechileVel_2.extend(dataframe['VehicleVel(单位:cm/s)'][treatment_indexes[count]+time_21:treatment_indexes[count]+time_22].values)

        timeHeadWay_3.extend(dataframe['IntersectionVehicleVel(单位:cm/s)'][treatment_indexes[count]+time_31:treatment_indexes[count]+time_32].values)
        leadingVechileVel_3.extend(dataframe['VehicleVel(单位:cm/s)'][treatment_indexes[count]+time_31:treatment_indexes[count]+time_32].values)

        count = count + 1

print(count)





x_values_1 = leadingVechileVel_1
y_values_1 = timeHeadWay_1

x_values_2 = leadingVechileVel_2
y_values_2 = timeHeadWay_2

x_values_3 = leadingVechileVel_3
y_values_3 = timeHeadWay_3


fig = plt.figure(figsize=(26, 5))

plt.subplot(1,3,1)
ax = sns.kdeplot(x=x_values_1, y=y_values_1, cmap="Reds", fill=True, bw_adjust=0.9, cbar=True, cbar_kws = dict(format = '%.4f'))

# 添加标题和标签
# plt.title('8 seconds before treatment time - 3 seconds before treatment time')
plt.xlabel('Velocity of ego-vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Speed of leading vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=22)
plt.grid()
plt.ylim(0,20)

# 设置坐标轴间隔
x_major_locator = MultipleLocator(5)
#把x轴的刻度间隔设置为1，并存在变量里

ax = plt.gca()
#ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)


plt.subplot(1,3,2)
ax = sns.kdeplot(x=x_values_2, y=y_values_2, cmap="Reds", fill=True, bw_adjust=0.9, cbar=True, cbar_kws = dict(format = '%.4f'))

# 添加标题和标签
# plt.title('3 seconds before treatment time - 4 seconds after treatment time')
plt.xlabel('Velocity of ego-vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Speed of leading vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=22)
plt.grid()
plt.ylim(0,20)

# 设置坐标轴间隔
x_major_locator = MultipleLocator(5)
#把x轴的刻度间隔设置为1，并存在变量里

ax = plt.gca()
#ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)


plt.subplot(1,3,3)
ax = sns.kdeplot(x=x_values_3, y=y_values_3, cmap="Reds", fill=True, bw_adjust=0.9, cbar=True, cbar_kws = dict(format = '%.4f'))

# 添加标题和标签
# plt.title('4 seconds after treatment time - 9 seconds after treatment time')
plt.xlabel('Velocity of ego-vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Speed of leading vehicle', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=22)
plt.grid()
plt.ylim(0,20)

# 设置坐标轴间隔
x_major_locator = MultipleLocator(5)
#把x轴的刻度间隔设置为1，并存在变量里

ax = plt.gca()
#ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)



# 展示图形
# plt.show() 
plt.savefig("leadingVehicleVel密度分布图_HV.png", dpi=1000, format="png", bbox_inches='tight')