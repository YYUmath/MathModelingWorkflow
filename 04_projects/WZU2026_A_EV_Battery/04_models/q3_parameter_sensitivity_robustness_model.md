# 第三问参数敏感性、方案切换与鲁棒性模型

项目：`WZU2026_A_EV_Battery`

生成时间：2026-05-10

## 1 问题定位

第三问要求分析电池能量密度、轻量化减重幅度、电池单价、轻量化成本系数、电耗限值标准等参数变化对容量优化结果的影响。该问不是重新建立容量优化模型，而是在第一问政策合规判定模型和第二问分场景容量优化模型基础上，考察关键参数扰动后最优容量、合规容量区间、成本和轻量化方案是否稳定。

因此，第三问的模型接口为：

```text
第一问政策合规候选集
-> 第二问场景容量优化模型
-> 参数扰动与不确定性抽样
-> 容量敏感性、成本敏感性、方案切换和鲁棒性评价
```

第三问输出应回答四个问题：

1. 技术减重如何转化为电池容量配置空间扩展或容量需求下降；
2. 不同轻量化技术组合如何影响电池容量配置空间；
3. 电池能量密度变化如何影响最优电池容量；
4. 电池单价、轻量化成本系数和电耗限值标准变化对最优解的影响程度。

## 2 模型继承与基本假设

第三问不另设车辆基础假设，而完全继承第一问和第二问的车辆、容量、质量、电耗、场景和轻量化口径。具体包括：

1. 研究对象仍为普通 M1 类纯电动乘用车；
2. 基础整备质量取 1800 kg，基础认证电耗取 12.0 kWh/100 km，基准容量取 60 kWh；
3. 电池包能量密度基准范围沿用第一问，即 142.86--200 Wh/kg；
4. 轻量化减重总量仍受题面 100--200 kg 综合减重范围约束；在不虚构单项实测数据的前提下，第三问把 CTP、CTC、CTB 和全铝车身表示为可选技术组合变量；
5. 城市通勤需求为 350 km，长途出行需求为 600 km；
6. 第三问所有扰动均在同一模型接口下重新调用第二问优化模型，不直接修改第二问目标函数含义。

需要特别说明的是，电池能量密度在第一问和第二问中是决策变量。第三问讨论“电池能量密度变化”时，不应把能量密度当作外部常数硬塞入模型，而应解释为技术可达能量密度范围的变化，即候选集合边界变化。

## 3 参数向量与扰动方式

设第三问连续参数向量为：

```math
\boldsymbol{\theta}=(\lambda_e,\lambda_L,c_b,c_L,\tau).
```

其中，`\lambda_e` 表示电池包能量密度技术水平系数，`\lambda_L` 表示轻量化减重幅度系数，`c_b` 为电池单价，`c_L` 为轻量化单位成本，`\tau` 为电耗限值标准松紧系数。

为刻画题目中点名的不同轻量化技术，设技术集合为：

```math
\mathcal{T}=\{\mathrm{CTP},\mathrm{CTC},\mathrm{CTB},\mathrm{AL}\}.
```

其中，`\mathrm{AL}` 表示全铝车身轻量化技术。对任一技术 `j\in\mathcal{T}`，令 `z_j` 为是否采用该技术的 0--1 变量：

```math
z_j=
\begin{cases}
1,& \text{采用技术 }j,\\
0,& \text{不采用技术 }j.
\end{cases}
```

由于题面只给出综合轻量化技术可实现 100--200 kg 整车减重，没有给出 CTP、CTC、CTB 和全铝车身的单项减重实测值，本文不直接指定单项技术的真实减重量。令 `d_j` 表示技术 `j` 的情景减重参数，`\omega_{ij}` 表示技术 `i` 与技术 `j` 同时采用时的重叠折减项，则技术组合对应的总减重量为：

```math
L(\boldsymbol{z})=\sum_{j\in\mathcal{T}}d_jz_j-\sum_{i<j}\omega_{ij}z_iz_j.
```

该式用于描述不同轻量化技术之间并非简单线性叠加的工程事实。若缺少重叠项资料，可令 `\omega_{ij}=0` 作为基准情景，并在敏感性分析中讨论重叠折减对容量配置空间的影响。为与题面给定范围一致，技术组合需满足：

```math
0\leq L(\boldsymbol{z})\leq 200.
```

当研究已经采用轻量化技术的方案时，进一步取 `100\leq L(\boldsymbol{z})\leq 200`；当需要与无轻量化方案比较时，保留 `L(\boldsymbol{z})=0` 作为基准对照。

因此，可枚举技术组合集合为：

```math
\mathcal{Z}=\{\boldsymbol{z}:z_j\in\{0,1\},\ 0\leq L(\boldsymbol{z})\leq 200\}.
```

为保持与前两问一致，能量密度扰动不改变容量定义式，而是改变可行能量密度区间：

```math
e_b\in[\lambda_e e_{b,\min},\lambda_e e_{b,\max}].
```

其中，`e_{b,\min}=142.86` Wh/kg，`e_{b,\max}=200` Wh/kg。

轻量化减重幅度扰动作用于各轻量化情景：

```math
L_i(\lambda_L)=\lambda_L L_i,\quad L_i\in\{0,100,150,200\}.
```

在技术组合口径下，上式等价改写为：

```math
L(\boldsymbol{z},\lambda_L)=\lambda_LL(\boldsymbol{z}).
```

电池成本和轻量化成本共同决定直接成本：

```math
C=c_bx+c_LL(\boldsymbol{z},\lambda_L).
```

电耗限值标准变化通过系数 `\tau` 作用于 GB 36980.1--2025 电耗限值：

```math
E_{\lim}^{(\tau)}=\tau E_{\lim}.
```

当 `\tau<1` 时表示标准收紧，当 `\tau>1` 时表示标准放松。

## 4 扰动后优化模型

给定参数向量 `\boldsymbol{\theta}`、技术组合 `\boldsymbol{z}` 和场景 `s`，第三问仍调用第二问的分场景优化模型。扰动后的可行域为：

```math
\Omega_s(\boldsymbol{\theta},\boldsymbol{z})=
\{(e_b,m_b): E_{\mathrm{cert}}\leq E_{\lim}^{(\tau)},\ R_s\geq D_s,\ e_b\in[\lambda_e e_{b,\min},\lambda_e e_{b,\max}],\ L=L(\boldsymbol{z},\lambda_L)\}.
```

其中，`R_s` 为场景修正续航，`D_s` 为场景续航需求。技术组合通过 `L(\boldsymbol{z},\lambda_L)` 改变整备质量，从而改变认证电耗、合规裕度和容量可行域。

在可行域内，继续使用第二问的目标函数，得到场景 `s` 下的代表性最优方案：

```math
(e_b^*,m_b^*)_s(\boldsymbol{\theta},\boldsymbol{z})
=\arg\max_{(e_b,m_b)\in\Omega_s(\boldsymbol{\theta},\boldsymbol{z})}S_s.
```

其中，`S_s` 为第二问中的综合目标得分。由最优决策得到最优容量：

```math
x_s^*(\boldsymbol{\theta},\boldsymbol{z})=\frac{e_b^*m_b^*}{1000}.
```

同时得到最优成本：

```math
C_s^*(\boldsymbol{\theta},\boldsymbol{z})=c_bx_s^*(\boldsymbol{\theta},\boldsymbol{z})+c_LL(\boldsymbol{z},\lambda_L).
```

对于中型 SUV 合规容量区间，定义扰动后的容量下界和上界：

```math
X_s(\boldsymbol{\theta},\boldsymbol{z})=[x_{s,\min}(\boldsymbol{\theta},\boldsymbol{z}),x_{s,\max}(\boldsymbol{\theta},\boldsymbol{z})].
```

其中：

```math
x_{s,\min}(\boldsymbol{\theta},\boldsymbol{z})=\min\{x:(e_b,m_b)\in\Omega_s(\boldsymbol{\theta},\boldsymbol{z})\},
```

```math
x_{s,\max}(\boldsymbol{\theta},\boldsymbol{z})=\max\{x:(e_b,m_b)\in\Omega_s(\boldsymbol{\theta},\boldsymbol{z})\}.
```

为直接回答“技术减重与电池容量增益”的要求，定义相对于无轻量化基准 `\boldsymbol{0}` 的容量配置空间扩展量：

```math
G_{s}^{\mathrm{space}}(\boldsymbol{z})=
x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{z})-
x_{s,\max}(\boldsymbol{\theta}_0,\boldsymbol{0}).
```

该指标表示采用轻量化技术组合后，在同一政策和续航要求下，容量可行上界增加了多少。若关注满足场景续航需求所需的最低容量下降幅度，则定义需求侧容量收益：

```math
G_{s}^{\mathrm{need}}(\boldsymbol{z})=
x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{0})-
x_{s,\min}(\boldsymbol{\theta}_0,\boldsymbol{z}).
```

若关注最终推荐方案本身，则定义最优容量变化量：

```math
G_{s}^{\mathrm{opt}}(\boldsymbol{z})=
x_s^*(\boldsymbol{\theta}_0,\boldsymbol{z})-
x_s^*(\boldsymbol{\theta}_0,\boldsymbol{0}).
```

对单项技术 `j` 的边际容量增益可写为：

```math
MG_{j,s}(\boldsymbol{z})=
G_s(\boldsymbol{z}_{-j},z_j=1)-
G_s(\boldsymbol{z}_{-j},z_j=0).
```

其中，`G_s` 可按研究目的取 `G_s^{\mathrm{space}}`、`G_s^{\mathrm{need}}` 或 `G_s^{\mathrm{opt}}`。为服务车企研发与成本控制，进一步定义单位轻量化成本带来的容量收益：

```math
\eta_{s}(\boldsymbol{z})=
\frac{G_s^{\mathrm{space}}(\boldsymbol{z})}
{c_LL(\boldsymbol{z},\lambda_L)}.
```

该指标用于比较不同技术组合的经济性。当 `G_s^{\mathrm{space}}` 较大但 `\eta_s` 较低时，说明该组合更适合高端或长续航车型；当 `\eta_s` 较高时，说明该组合更适合成本约束较强的车型平台。

## 5 归一化敏感性指标

对连续参数 `p`，设基准值为 `p_0`，低扰动和高扰动分别为 `p_-`、`p_+`。场景 `s` 下最优容量对参数 `p` 的归一化敏感性定义为：

```math
S_{x,s}(p)=
\frac{[x_s^*(p_+)-x_s^*(p_-)]/x_s^*(p_0)}
{(p_+-p_-)/p_0}.
```

该指标表示参数相对变化 1% 时，最优容量相对变化的近似幅度。

最优成本敏感性定义为：

```math
S_{C,s}(p)=
\frac{[C_s^*(p_+)-C_s^*(p_-)]/C_s^*(p_0)}
{(p_+-p_-)/p_0}.
```

合规容量下界敏感性定义为：

```math
S_{a,s}(p)=
\frac{[x_{s,\min}(p_+)-x_{s,\min}(p_-)]/x_{s,\min}(p_0)}
{(p_+-p_-)/p_0}.
```

其中，`S_{x,s}` 反映推荐容量稳定性，`S_{C,s}` 反映企业成本压力，`S_{a,s}` 反映容量区间下界是否容易被参数扰动抬升。

## 6 轻量化方案切换模型

由于轻量化技术组合是离散变量，单纯计算连续敏感性不够。定义参数扰动下的最优轻量化技术组合为：

```math
\boldsymbol{z}_s^*(p)=\arg\max_{\boldsymbol{z}\in\mathcal{Z}} S_s(p,\boldsymbol{z}).
```

若：

```math
\boldsymbol{z}_s^*(p_-)\neq \boldsymbol{z}_s^*(p_0)
\quad \text{或} \quad
\boldsymbol{z}_s^*(p_+)\neq \boldsymbol{z}_s^*(p_0),
```

则认为参数 `p` 会诱发方案切换。

为了衡量切换强度，定义切换幅度：

```math
\Delta L_s(p)=\max\{|L(\boldsymbol{z}_s^*(p_-))-L(\boldsymbol{z}_s^*(p_0))|,\ |L(\boldsymbol{z}_s^*(p_+))-L(\boldsymbol{z}_s^*(p_0))|\}.
```

当 `\Delta L_s(p)` 较大时，说明企业轻量化方案对该参数高度敏感。

## 7 鲁棒性评价模型

局部敏感性只能反映单个参数变化的影响。为分析多个参数共同不确定时容量结论是否稳定，构造参数随机抽样模型。

设第 `r` 次抽样参数为：

```math
\boldsymbol{\theta}^{(r)}=(\lambda_e^{(r)},\lambda_L^{(r)},c_b^{(r)},c_L^{(r)},\tau^{(r)}),\quad r=1,2,\ldots,N.
```

在缺少更精确分布资料时，采用围绕题面基准值的均匀分布作为情景不确定性描述：

```math
\lambda_e\sim U(0.95,1.05),\quad
\lambda_L\sim U(0.90,1.10),
```

```math
c_b\sim U(0.80c_{b0},1.20c_{b0}),\quad
c_L\sim U(0.80c_{L0},1.20c_{L0}),
```

```math
\tau\sim U(0.95,1.05).
```

对每次抽样重新求解第二问模型，得到：

```math
(x_s^{*(r)},C_s^{*(r)},L_s^{*(r)},I_s^{(r)}),
```

其中，`I_s^{(r)}` 表示该次抽样下是否存在可行解。

定义可行率：

```math
P_s=\frac{1}{N}\sum_{r=1}^{N}I_s^{(r)}.
```

最优容量均值和区间为：

```math
\bar{x}_s=\frac{1}{N_s}\sum_{I_s^{(r)}=1}x_s^{*(r)},
```

```math
Q_s=[Q_{0.05}(x_s^*),Q_{0.95}(x_s^*)].
```

其中，`Q_{0.05}` 和 `Q_{0.95}` 分别为 5% 和 95% 分位数。若 `Q_s` 较宽，说明推荐容量不宜写成唯一值，而应写成稳健推荐区间。

轻量化技术组合稳定性定义为：

```math
P_{z,s}(\boldsymbol{z})=\frac{1}{N_s}\sum_{I_s^{(r)}=1}\mathbf{1}(\boldsymbol{z}_s^{*(r)}=\boldsymbol{z}).
```

若某一技术组合的 `P_{z,s}` 接近 1，说明方案选择稳定；若多个方案概率接近，则说明存在方案切换风险。

## 8 求解算法

第三问采用“单参数扰动 + 方案切换识别 + Monte Carlo 鲁棒性抽样”的组合算法。

```text
输入：第一问合规判定模型、第二问场景优化模型、参数基准值、扰动范围、抽样次数 N
输出：敏感性排序、方案切换表、鲁棒性摘要、容量分布图

Step1  固定基准参数 theta_0，枚举可选轻量化技术组合 z。
Step2  由 L(z) 计算各组合的整车减重，并调用第二问模型得到基准最优方案。
Step3  计算 G_space、G_need、G_opt 和 eta，形成技术减重--容量增益表。
Step4  对每个连续参数 p，构造 p_- 和 p_+ 两个扰动情景。
Step5  在每个扰动情景下重新生成候选集，并重新求解第二问场景优化模型。
Step6  计算 S_x、S_C 和 S_a，形成参数敏感性排序。
Step7  记录 z^*(p_-)、z^*(p_0)、z^*(p_+)，识别技术组合切换。
Step8  对参数向量 theta 进行 N 次随机抽样，并固定随机种子。
Step9  每次抽样调用第二问模型，记录最优容量、成本、技术组合和是否可行。
Step10 计算可行率、容量分位区间、成本分位区间和技术组合选择频率。
Step11 输出第三问图表，并把敏感性和鲁棒性结论传递给第四问。
```

## 9 图表设计

第三问建议输出以下图表：

| 图表 | 类型 | 支持结论 |
|---|---|---|
| 参数映射表 | 表格 | 说明题面参数如何进入前两问模型 |
| 技术减重--容量增益表 | 表格 | 量化不同轻量化技术组合带来的容量空间扩展、需求容量下降和单位成本收益 |
| 技术组合容量空间图 | 区间图或阶梯图 | 展示 CTP/CTC/CTB/全铝车身组合对容量配置空间的影响 |
| 归一化敏感性排序 | Tornado 图或水平条形图 | 说明哪些参数最影响最优容量和成本 |
| 方案切换表 | 表格 | 说明哪些参数变化会改变推荐轻量化方案 |
| 容量鲁棒性分布图 | 直方图或箱线图 | 说明推荐容量在不确定性下是否稳定 |
| 技术组合频率图 | 条形图 | 说明推荐轻量化技术组合是否稳定 |
| 参数影响--企业决策映射表 | 表格 | 把能量密度、成本和标准强度变化转化为研发投入和成本控制建议 |

## 10 模型接口审查

| 前一阶段 | 输出 | 第三问使用方式 | 接口判断 |
|---|---|---|---|
| 第一问 | 政策合规候选集、`E_cert`、`E_lim`、合规裕度 | 参数扰动后重新计算合规可行域 | 有效 |
| 第二问 | 分场景目标函数、Pareto 集、代表性最优方案、容量区间 | 作为敏感性和鲁棒性分析的被扰动求解器 | 有效 |
| 第三问 | 敏感性排序、方案切换、鲁棒性区间 | 为第四问产业影响和政策建议提供不确定性证据 | 有效 |

## 11 风险与边界

1. 题面未给真实参数概率分布，因此 Monte Carlo 抽样只能解释为情景鲁棒性分析，不能解释为真实市场概率预测。
2. 电池能量密度扰动应作用于可行技术范围，不应破坏 `x=e_bm_b/1000` 的容量定义。
3. 若某参数扰动导致可行集为空，应在结果中单独记录，而不能强行插值。
4. 第三问不能只给扰动表，应至少给出敏感性排序、方案切换和鲁棒性区间三类结论。
