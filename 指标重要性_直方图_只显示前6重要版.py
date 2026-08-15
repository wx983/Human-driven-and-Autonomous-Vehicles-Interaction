import numpy as np
import matplotlib.pyplot as plt


# 给定的 numpy.ndarray 数据
# TimeHeadWay data
data_1 = np.array([0.24101946, 0.17675284, 0.10952189, 0.05767684, 0.06287935, 0.08074026])


# speed of ego-vehicle
data_2 = np.array([0.22108925, 0.17686863, 0.13718772, 0.0710816, 0.07588244,  0.05809805])


# focus distance
data_3 = [1.64741848e-01, 2.23047297e-01, 1.07095170e-01, 7.93058262e-02, 4.24944570e-02, 1.08321399e-01]


plt.figure(figsize=(22,4))

plt.subplot(1,3,2)
# 创建条形图的y坐标
y_pos = np.arange(len(data_1))

# 创建横向条形图
plt.barh(y_pos, data_1)

# 设置y轴的标签
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X6', 'X7', 'X9'])

# 添加x轴和y轴的标签
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# 设置图表的标题
plt.title('(b) Y1', fontdict={'family' : 'Times New Roman', 'size'   : 28})



plt.subplot(1,3,1)
# 创建条形图的y坐标
y_pos = np.arange(len(data_2))

# 创建横向条形图
plt.barh(y_pos, data_2)

# 设置y轴的标签
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X4', 'X6', 'X9'])

# 添加x轴和y轴的标签
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# 设置图表的标题
plt.title('(a) Y0', fontdict={'family' : 'Times New Roman', 'size'   : 28})


plt.subplot(1,3,3)
# 创建条形图的y坐标
y_pos = np.arange(len(data_3))

# 创建横向条形图
plt.barh(y_pos, data_3)

# 设置y轴的标签
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X4', 'X8', 'X9'])

# 添加x轴和y轴的标签
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# 设置图表的标题
plt.title('(c) Y2', fontdict={'family' : 'Times New Roman', 'size'   : 28})



# 显示图表
# plt.show()
plt.savefig("Top6指标重要性_直方图.png", dpi=300, format="png", bbox_inches='tight')
