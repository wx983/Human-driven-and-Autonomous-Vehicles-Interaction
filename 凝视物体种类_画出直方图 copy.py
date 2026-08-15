
import matplotlib.pyplot as plt
from matplotlib.pyplot import MultipleLocator
#从pyplot导入MultipleLocator类，这个类用于设置刻度间隔





list_AV = [9, 17, 9, 8, 13, 14, 17, 13, 12, 11, 6, 15, 7, 11, 15, 23, 14, 9, 7, 13, 6, 8, 9, 8, 16, 12, 10, 8, 17, 15, 15, 8, 9, 12, 11, 14, 13, 10, 9, 8, 10, 21, 12, 10, 10, 10, 12, 15, 13, 9, 9, 11, 8, 12, 7]
list_HV = [11, 9, 16, 8, 12, 9, 25, 14, 14, 10, 12, 12, 16, 11, 9, 18, 13, 16, 6, 13, 10, 13, 12, 10, 7, 12, 12, 6, 8, 16, 18, 18, 12, 10, 8, 8, 10, 12, 9, 9, 11, 13, 11, 17, 11, 16, 6, 18, 8, 9, 10, 11, 17, 6, 7, 6] 


# Calculate the max value to define the range of the histogram
max_value = max(max(list_AV), max(list_HV))

# Create bins with a specific range
bins = range(0, max_value + 10, 10)

# Plot the histogram for both lists
plt.hist([list_AV, list_HV], bins=bins, label=['AV Scenario', 'HV Scenario'], color=['orange', 'darkviolet'])

# Add legend
plt.legend()



x_major_locator = MultipleLocator(10)
ax = plt.gca()   #ax为两条坐标轴的实例
ax.xaxis.set_major_locator(x_major_locator)
plt.xlim(0,32)


# plt.title('Combined Histogram of Two Lists')
plt.xlabel('Number of types for focal objects', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Frequency', fontdict={'family' : 'Times New Roman', 'size'   : 24})

# Show the plot
plt.show()
