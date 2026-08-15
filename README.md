# Human-driven and Autonomous Vehicles Interaction

> VR 驾驶模拟实验：驾驶员与自动驾驶车辆（AV）/ 人工驾驶车辆（HV）交互行为研究
>
> VR driving simulation study on driver interaction behavior with Autonomous Vehicles (AV) vs. Human-driven Vehicles (HV).

## 项目简介 / Introduction

本项目基于 **CARLA 仿真平台 + VR 头戴设备（带眼动追踪）** 开展驾驶模拟实验。驾驶员驾驶自车（ego vehicle）接近并驶过交叉路口，路口右侧驶来的车辆可能是**自动驾驶车辆（AV）**或**人工驾驶车辆（HV）**。通过记录车辆动力学数据与驾驶员眼动数据，分析驾驶员在与两类车辆交互时的行为差异（速度、距离、车头时距、碰撞时间、注视行为等），并利用因果推断方法评估 AV/HV 对驾驶员行为的影响。

The experiments are conducted in the CARLA simulator with a VR headset equipped with eye tracking. The ego vehicle approaches an intersection where the crossing vehicle is either an AV or an HV. Vehicle dynamics and gaze data are recorded to compare driver behavior between the two scenarios, and causal inference methods are applied to evaluate the effect of AV/HV on driver behavior.

## 环境依赖 / Requirements

- Python 3.x
- Jupyter Notebook
- pandas、numpy、matplotlib、seaborn
- openpyxl（读写 Excel）
- opencv-python（视频分帧）
- [econml](https://github.com/py-why/EconML)（DML 因果推断）
- [causalinference](https://github.com/laurencium/causalinference)（OLS / PSM 因果推断）
- shap（特征重要性）

## 目录结构 / Project Structure

```
.
├── 一键导出数据.py                    # 数据导出主脚本：解析 CARLA recorder.txt → Excel
├── DML_X成熟版.ipynb                  # 双机器学习（DML）因果推断 + SHAP 特征重要性
├── OLSandPSM.ipynb                    # OLS 回归与倾向得分匹配（PSM）因果推断
├── 95%CI.py                           # CATE 点估计及 95% 置信区间图
├── 分布密度图_*.py                    # 各指标（TTC、车头时距、前车速度等）分布密度图
├── 整体曲线图_*.py                    # 事件前后自车速度、跟车距离整体变化曲线
├── 指标重要性_*.py                    # 模型特征重要性直方图
├── 凝视/焦点*.py                      # 眼动数据可视化（注视时长、注视物体、瞳孔焦点热力图）
├── 分帧.py                            # 将驾驶录像切分为帧图片
├── 将excel文件转换为csv文件.ipynb     # Excel → CSV 批量转换
├── 批量删除csv文件.py                 # 批量清理实验输出目录中的 CSV
├── 替换副本为cut_新文件名.py          # 批量重命名“副本”文件为 cut 命名
├── 将所有csv文件压缩到一个zip文件中.py        # 打包全部 CSV
└── 将所有原始excel文件压缩到一个zip文件中.py  # 打包全部原始 Excel
```

## 数据说明 / Data Workflow

原始实验数据由 CARLA 仿真进程输出（`recorder.txt`，位于 CARLA 存档目录，例如 `C:/Users/<user>/AppData/Local/CarlaUE4/Saved`），包含：

- **时间戳**：CARLA 仿真时间戳、设备时间戳、帧序号；
- **车辆状态**：自车位置/朝向/速度，油门/刹车/转向，交叉口车辆与前方车辆位置、速度；
- **眼动数据**：左右眼注视方向（GazeDir）、注视原点（GazeOrigin）、瞳孔位置（PupilPosition）、瞳孔直径、眼睑开度、注视有效性等；
- **衍生指标**：交叉口车辆速度、自车与交叉口车辆距离、车头时距（Time Headway）、碰撞时间（TTC）。

典型处理流程：

1. **一键导出数据.py**：读取 `recorder.txt`，按字段逐帧解析，写入 Excel（约 70 个字段），并计算衍生安全指标；
2. **将excel文件转换为csv文件.ipynb**：将 Excel 批量转为 CSV，供 pandas 直接分析；
3. **分帧.py**：如需眼动画面验证，可将驾驶录像按帧切分；
4. 数据分析与因果推断（见下节）；
5. 出图脚本生成论文所需的图表。

> ⚠️ 脚本中的原始数据路径（`C:/Users/11/AppData/Local/CarlaUE4/Saved`）为作者本机路径，运行前请按自己环境修改；`treatment_indexes`、车辆 Actor ID（如 `IntersectionVehicleId`）等参数也需按实际实验数据调整。

## 因果推断 / Causal Inference

由于实验样本量有限，采用简单因果推断框架评估“交叉口来车为 AV（T=1）还是 HV（T=0）”对驾驶员行为的影响：

- **OLSandPSM.ipynb**：OLS 回归 + 倾向得分匹配/分层（causalinference 包）；
- **DML_X成熟版.ipynb**：双机器学习（DML）估计条件平均处理效应（CATE），并用 SHAP 分析各特征重要性；
- **95%CI.py**：绘制各分组 CATE 的 95% 置信区间图。

## 可视化 / Visualization

论文图表脚本：

| 脚本 | 内容 |
| --- | --- |
| `分布密度图_TTC.py` | 碰撞时间（TTC）分布密度 |
| `分布密度图_timeHeadway.py` | 车头时距分布密度 |
| `分布密度图_leadingVehicleVel_AV.py` / `_HV.py` | AV / HV 场景下前车速度分布 |
| `整体曲线图_egoSpeed.py` | 事件前后自车速度整体曲线 |
| `整体曲线图_Distance.py` | 事件前后自车与前车距离整体曲线 |
| `指标重要性_直方图.py` | SHAP 特征重要性直方图（可改为只显示前 6 个） |
| `凝视物体种类_画出直方图 copy.py` | 驾驶员注视物体种类数直方图（AV vs HV） |
| `最大凝视时间_画出直方图.py` | 最大单次注视时长直方图（AV vs HV） |
| `焦点分布热力图（左/右眼瞳孔）.py` | 交叉口接近阶段瞳孔焦点位置热力图 |

## 快速开始 / Quick Start

```bash
# 1. 安装依赖
pip install pandas numpy matplotlib seaborn openpyxl opencv-python econml causalinference shap jupyter

# 2. 导出实验数据（按需修改脚本内的 recorder.txt 路径与车辆 ID）
python 一键导出数据.py

# 3. 打开分析 Notebook
jupyter notebook OLSandPSM.ipynb
jupyter notebook DML_X成熟版.ipynb

# 4. 运行出图脚本生成图表
python 分布密度图_TTC.py
python 整体曲线图_egoSpeed.py
```

## 参考 / Reference

- 因果推断建模过程参考：<https://blog.csdn.net/weixin_38008864/article/details/104191299>

## License

本项目代码仅供研究使用。
