
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
#从pyplot导入MultipleLocator类，这个类用于设置刻度间隔
import numpy as np

list_AV = [67, 25, 41, 68, 52, 63, 59, 73, 46, 48, 75, 69, 97, 64, 85, 55, 61, 55, 85, 71, 85, 74, 57, 41, 64, 96, 126, 45, 35, 37, 32, 43, 67, 47, 55, 35, 45, 56, 71, 76, 74, 49, 52, 50, 106, 108, 91, 42, 67, 39, 56, 51, 38, 55, 76]
for i in range(len(list_AV)):
    t = list_AV[i] * 0.05
    list_AV[i] = t

list_HV = [71, 39, 47, 37, 40, 47, 24, 55, 72, 69, 61, 73, 69, 50, 80, 71, 67, 49, 47, 51, 57, 132, 37, 38, 51, 88, 49, 100, 44, 56, 37, 31, 53, 42, 61, 121, 37, 93, 41, 87, 58, 42, 50, 50, 42, 106, 115, 56, 40, 33, 37, 39, 50, 64, 49, 96]
for i in range(len(list_HV)):
    t = list_HV[i] * 0.05
    list_HV[i] = t

""" list_AV = [9, 17, 9, 8, 13, 14, 17, 13, 12, 11, 6, 15, 7, 11, 15, 23, 14, 9, 7, 13, 6, 8, 9, 8, 16, 12, 10, 8, 17, 15, 15, 8, 9, 12, 11, 14, 13, 10, 9, 8, 10, 21, 12, 10, 10, 10, 12, 15, 13, 9, 9, 11, 8, 12, 7]
list_HV = [11, 9, 16, 8, 12, 9, 25, 14, 14, 10, 12, 12, 16, 11, 9, 18, 13, 16, 6, 13, 10, 13, 12, 10, 7, 12, 12, 6, 8, 16, 18, 18, 12, 10, 8, 8, 10, 12, 9, 9, 11, 13, 11, 17, 11, 16, 6, 18, 8, 9, 10, 11, 17, 6, 7, 6] """

# Calculate the max value to define the range of the histogram
max_value = max(max(list_AV), max(list_HV))


# Create bins with a specific range
# bins = range(0, max_value + 0.05, 0.05)
bins = np.arange(0, 7.1, 0.5)

plt.figure(figsize=(18, 6))
plt.subplot(1, 2, 1)
# Plot the histogram for both lists
plt.hist([list_AV, list_HV], bins=bins, label=['AV Scenario', 'HV Scenario'], color=['sandybrown', 'dodgerblue'])

# Add legend
plt.rcParams.update({'font.size': 13})
plt.legend()



x_major_locator = MultipleLocator(0.5)
ax = plt.gca()   #ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)
# plt.xlim(0,147)
plt.xlim(0,7.2)

# Add title and labels
# plt.title('(a) W0',fontdict={'weight':'normal','size': 28}) #改变图标题字体
plt.xlabel('(a) W0: The max focus time(s) among all focal objects', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Frequency', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=10)





list_AV = [9, 17, 9, 8, 13, 14, 17, 13, 12, 11, 6, 15, 7, 11, 15, 23, 14, 9, 7, 13, 6, 8, 9, 8, 16, 12, 10, 8, 17, 15, 15, 8, 9, 12, 11, 14, 13, 10, 9, 8, 10, 21, 12, 10, 10, 10, 12, 15, 13, 9, 9, 11, 8, 12, 7]
list_HV = [11, 9, 16, 8, 12, 9, 25, 14, 14, 10, 12, 12, 16, 11, 9, 18, 13, 16, 6, 13, 10, 13, 12, 10, 7, 12, 12, 6, 8, 16, 18, 18, 12, 10, 8, 8, 10, 12, 9, 9, 11, 13, 11, 17, 11, 16, 6, 18, 8, 9, 10, 11, 17, 6, 7, 6] 


# Calculate the max value to define the range of the histogram
max_value = max(max(list_AV), max(list_HV))

# Create bins with a specific range
bins = range(0, max_value + 10, 10)

plt.subplot(1, 2, 2)
# Plot the histogram for both lists
plt.hist([list_AV, list_HV], bins=bins, label=['AV Scenario', 'HV Scenario'], color=['sandybrown', 'dodgerblue'])

# Add legend
plt.rcParams.update({'font.size': 13})
plt.legend()



x_major_locator = MultipleLocator(10)
ax = plt.gca()   #ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)
plt.xlim(0,32)



# plt.title('(b) W1',fontdict={'weight':'normal','size': 28}) #改变图标题字体
plt.xlabel('(b) W1: Number of types for focal objects', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Frequency', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=10)

# Show the plot
# plt.show()
plt.savefig("某一个焦点物体的最大凝视时间和焦点物体种类.png", dpi=300, format="png", bbox_inches='tight')





