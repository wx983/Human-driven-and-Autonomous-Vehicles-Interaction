import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

groups_0 = [
    'Low X9, Low X1', 'Low X9, High X1', 'High X9, Low X4', 'High X9, High X4'

]
cate_values_0 = [0.334, 0.196, 0.373, 0.544]
conf_intervals_0 = [
    (-0.446, 1.114), (-0.447, 0.839), (-0.3, 1.047), (-0.305, 1.392)

]

# Define colors for each group
colors_0 = ['limegreen', 'limegreen', 'limegreen', 'limegreen']
# cyan  cyan  purple

# Plotting
plt.figure(figsize=(15, 10))
f = plt.subplot(3,1,1)
# ax = f.add_subplot()
f.yaxis.tick_right()  # 把y轴刻度标在右边

for i, (group, cate, conf_int, color) in enumerate(zip(groups_0, cate_values_0, conf_intervals_0, colors_0)):
    plt.hlines(i, conf_int[0], conf_int[1], color=color, zorder=1)  # Confidence interval line
    plt.plot(cate, i, 's', color=color, zorder=2)  # CATE point
    # Mark the ends of the confidence interval with short horizontal lines (caps)
    plt.plot([conf_int[0], conf_int[0]], [i-0.1, i+0.1], color=color, zorder=2)
    plt.plot([conf_int[1], conf_int[1]], [i-0.1, i+0.1], color=color, zorder=2)


# Customizing the plot
plt.yticks(np.arange(len(groups_0)), groups_0, fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.axvline(x=0, color='k', linestyle='--', linewidth=1)  # Add a vertical line at x=0 for reference
#plt.xlabel('Subgroup CATE with 95% confidence intervals',  fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Y0', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().invert_yaxis()  # Invert y-axis to have the first group at the top
plt.tick_params(axis='both', labelsize=18) # 控制轴字体大小
plt.grid(axis='y', linestyle='-', alpha=0.7, zorder=0)


groups_1 = [
    'Low X5, Low X4', 'Low X5, High X4', 'High X5, Low X2', 'High X5, High X2'

]
cate_values_1 = [-0.654, -0.546, -0.373, -0.459]
conf_intervals_1 = [
    (-1.449, 0.14), (-1.429, 0.337), (-1.192, 0.445), (-1.469, 0.551)

]

# Define colors for each group
colors_1 = ['deepskyblue', 'deepskyblue', 'deepskyblue', 'deepskyblue']
# cyan  cyan  purple

# Plotting
f = plt.subplot(3,1,2)
# ax = f.add_subplot()
f.yaxis.tick_right()  # 把y轴刻度标在右边

for i, (group, cate, conf_int, color) in enumerate(zip(groups_1, cate_values_1, conf_intervals_1, colors_1)):
    plt.hlines(i, conf_int[0], conf_int[1], color=color, zorder=1)  # Confidence interval line
    plt.plot(cate, i, 's', color=color, zorder=2)  # CATE point
    # Mark the ends of the confidence interval with short horizontal lines (caps)
    plt.plot([conf_int[0], conf_int[0]], [i-0.1, i+0.1], color=color, zorder=2)
    plt.plot([conf_int[1], conf_int[1]], [i-0.1, i+0.1], color=color, zorder=2)


# Customizing the plot
plt.yticks(np.arange(len(groups_1)), groups_1, fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.axvline(x=0, color='k', linestyle='--', linewidth=1)  # Add a vertical line at x=0 for reference
#plt.xlabel('Subgroup CATE with 95% confidence intervals',  fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Y1', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().invert_yaxis()  # Invert y-axis to have the first group at the top
plt.tick_params(axis='both', labelsize=18) # 控制轴字体大小
plt.grid(axis='y', linestyle='-', alpha=0.7, zorder=0)


groups_2 = [
    'Low X1, Low X0', 'Low X1, High X0', 'High X1, Low X4', 'High X1, High X4'

]
cate_values_2 = [-0.189, -0.752, -1.764, -1.171]
conf_intervals_2 = [
    (-4.484, 4.106), (-4.663, 3.159), (-4.787, 1.259), (-4.402, 2.06)

]

# Define colors for each group
colors_2 = ['fuchsia', 'fuchsia', 'fuchsia', 'fuchsia']
# cyan  cyan  purple

# Plotting
f = plt.subplot(3,1,3)
# ax = f.add_subplot()
f.yaxis.tick_right()  # 把y轴刻度标在右边

for i, (group, cate, conf_int, color) in enumerate(zip(groups_2, cate_values_2, conf_intervals_2, colors_2)):
    plt.hlines(i, conf_int[0], conf_int[1], color=color, zorder=1)  # Confidence interval line
    plt.plot(cate, i, 's', color=color, zorder=2)  # CATE point
    # Mark the ends of the confidence interval with short horizontal lines (caps)
    plt.plot([conf_int[0], conf_int[0]], [i-0.1, i+0.1], color=color, zorder=2)
    plt.plot([conf_int[1], conf_int[1]], [i-0.1, i+0.1], color=color, zorder=2)


# Customizing the plot
plt.yticks(np.arange(len(groups_2)), groups_2, fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.axvline(x=0, color='k', linestyle='--', linewidth=1)  # Add a vertical line at x=0 for reference
plt.xlabel('Subgroup CATE with 95% confidence intervals',  fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Y2', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().invert_yaxis()  # Invert y-axis to have the first group at the top
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # 控制x轴刻度间隔为1
plt.tick_params(axis='both', labelsize=18) # 控制轴字体大小
plt.grid(axis='y', linestyle='-', alpha=0.7, zorder=0)



# plt.tight_layout()
# plt.show()
plt.savefig("95%CI_Y0Y1Y2.png", dpi=300, format="png", bbox_inches='tight') 