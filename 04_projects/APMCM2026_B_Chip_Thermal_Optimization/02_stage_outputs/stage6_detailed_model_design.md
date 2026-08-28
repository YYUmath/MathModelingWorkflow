# Stage 6 详细数学模型设计

状态：已完成首轮设计，并通过 Stage 8 最小可行性实验；数值结果仍为初步结果，不直接作为最终论文结论。

## 1. 统一符号与建模边界

设结构设计向量为

```math
x=(a,b,n),
\qquad
a\in[0.1,0.3],\quad b\in[3.0,4.5],\quad n\in\{2,3,\ldots,10\},
```

其中 `a` 为针肋宽度比，`b` 为歧管深高比，`n` 为针肋排数。三项越小越优的无量纲性能指标记为

```math
y(x)=\left(R^*(x),\Delta p^*(x),U^*(x)\right).
```

附件未明确三项指标的精确无量纲化基准，因此本文只使用附件给出的无量纲数值，不补造定义。无针肋基线与有针肋结构之间存在结构类型突变，代理建模时单独处理。

## 2. Q1：结构参数与性能指标的机理数学模型

### 2.1 流固共轭传热母模型

在稳态、不可压缩、单相流和物性近似恒定条件下，流体域满足

```math
\nabla\cdot \boldsymbol u=0,
```

```math
\rho(\boldsymbol u\cdot\nabla)\boldsymbol u
=-\nabla p+\mu\nabla^2\boldsymbol u,
```

```math
\rho c_p(\boldsymbol u\cdot\nabla T_f)
=k_f\nabla^2T_f.
```

固体域满足

```math
\nabla\cdot(k_s\nabla T_s)+q'''=0.
```

流固界面满足温度与热流连续条件

```math
T_f=T_s,\qquad
-k_f\frac{\partial T_f}{\partial n}
=-k_s\frac{\partial T_s}{\partial n}.
```

结构参数通过几何域映射

```math
\Omega=\Omega(a,b,n)
```

改变速度场、压力场和温度场，形成统一映射

```math
\mathcal S(a,b,n)\longrightarrow
(\boldsymbol u,p,T_f,T_s)
\longrightarrow
(R^*,\Delta p^*,U^*).
```

### 2.2 降阶关系与作用路径

为解释参数影响，引入水力直径、Reynolds 数、Nusselt 数和压降分解：

```math
Re=\frac{\rho \bar uD_h}{\mu},\qquad
Nu=\frac{hD_h}{k_f},
```

```math
\Delta p=
\left(f\frac{L}{D_h}+\sum_jK_j\right)
\frac{\rho\bar u^2}{2}.
```

总热阻可用导热、对流和扩展热阻的串并联等效形式解释：

```math
R_{\rm th}
\approx R_{\rm cond}+R_{\rm conv}+R_{\rm spread},
\qquad
R_{\rm conv}\propto\frac{1}{hA_{\rm wet}}.
```

温度非均匀性由局部热阻和流量分配共同决定，可写成输出泛函

```math
U^*=\mathcal G_U\!\left(T_s,\dot m_1,\ldots,\dot m_m\right).
```

### 2.3 三个结构参数的影响规律

| 参数变化 | 主要传热作用 | 主要流动作用 | 对三指标的机理判断 |
|---|---|---|---|
| `a` 增大 | 改变针肋导热截面、湿周和换热面积 | 缩小局部流通截面并增强绕流阻力 | 热阻与非均匀性可能先改善后恶化；压降通常上升，最终方向以代理与数据验证为准 |
| `b` 增大 | 通过改善歧管分配改变局部换热均匀性 | 降低歧管平均流速和局部损失，但过深可能出现低速区 | 压降和非均匀性通常有改善倾向；热阻作用较间接 |
| `n` 增大 | 增加换热面积与流固接触机会 | 延长受阻流动路径并增加局部损失 | 热阻可能下降，压降通常上升；均匀性由换热增强与分配恶化共同决定 |

上述规律必须由 Q1 机理模型独立给出，不能使用 Q2 代理模型的拟合曲线、极值位置或预测数值作为 Q1 的推导依据。

以歧管深高比 `b=H_m/H_c` 为例。若歧管宽度 `W_m`、入口体积流量 `Q_v` 和微通道高度 `H_c` 固定，则

```math
H_m=bH_c,\qquad
A_m=W_mH_m\propto b,\qquad
\bar u_m=\frac{Q_v}{A_m}\propto b^{-1}.
```

歧管段压降可写为

```math
\Delta p_m=
\left(f_m\frac{L_m}{D_{h,m}}+\sum_jK_j\right)
\frac{\rho\bar u_m^2}{2},
\qquad
D_{h,m}=\frac{2W_mH_m}{W_m+H_m}.
```

因此，在其余条件固定时，`b` 增大使歧管平均速度下降、水力直径增大，歧管段沿程和局部损失具有下降倾向。但总压降还包括微通道与针肋区损失，故 Q1 不能仅凭该式断言整个系统压降在全部范围内严格单调。

流量均匀性可由歧管轴向压差相对于支路阻力的大小解释。歧管压差减小时，各支路入口压力差异通常减小，因此流量分配可能改善；但具体方向还取决于支路阻力、入口出口布置和局部回流。热阻则通过各支路流量与局部换热系数间接变化，Q1 无法在缺少完整几何和数值求解时确定其单调方向。

局部敏感度统一定义为

```math
S_{ij}(x)=\frac{\partial\ln y_i(x)}{\partial\ln x_j},
```

对整数变量 `n` 使用离散差分

```math
S_{i,n}^{\rm d}(a,b,n)
=\frac{y_i(a,b,n+1)-y_i(a,b,n-1)}{2y_i(a,b,n)}.
```

该设计避免把针肋排数连续化。

## 3. Q2：代理模型比较与确定

### 3.1 数据域

- 原始样本共 84 组，其中 80 组为有针肋结构。
- 无针肋样本只作外部基线比较，不参与有针肋连续代理拟合。
- 输入采用 `(a,b,n)`；输出分别拟合 `R^*`、`\Delta p^*` 和 `U^*`。

### 3.2 候选代理

三次岭响应面写为

```math
\hat y_k(x)=\sum_{|\alpha|\le3}\beta_{k,\alpha}x^\alpha,
```

其参数由

```math
\hat\beta_k
=\arg\min_\beta
\left\|y_k-\Phi_3(X)\beta\right\|_2^2
+\lambda\|\beta\|_2^2
```

求得。二次响应面为解释性基线，RBF 岭代理为非线性对照。

模型选择分数为

```math
Score_k=NRMSE_{CV}+1.5\,NRMSE_{leave-layer}.
```

其中留整层验证依次隐藏 `n=4,6,8`，模拟对未观测整数层的跨层预测。

### 3.3 当前选择

首轮实验中，三项指标均选择三次岭响应面。RBF 未稳定优于三次响应面，因此不进入当前主路线。该选择是“比较后决定”的结果，不是预先指定。

## 4. Q3：混合变量多目标优化

### 4.1 决策变量、目标与约束

```math
\begin{aligned}
\min_{a,b,n}\quad&
\left(\tilde R^*(x),\widetilde{\Delta p}^{\,*}(x),\tilde U^*(x)\right)\\
\text{s.t.}\quad&
0.1\le a\le0.3,\\
&3.0\le b\le4.5,\\
&n\in\{2,3,\ldots,10\}.
\end{aligned}
```

风险修正目标定义为

```math
\tilde y_k(x)=\hat y_k(x)
+\lambda_d\left|\hat y_k^{(3)}(x)-\hat y_k^{(2)}(x)\right|
+I(n\text{ 为奇数})\lambda_o e_{k,\mathrm{leave}}(y_{k,\max}-y_{k,\min}),
```

其中上标 `(3)`、`(2)` 分别表示三次与二次响应面，`e_{k,\mathrm{leave}}` 为第 `k` 个指标的留整层 NRMSE。候选风险分数为

```math
\rho(x)=\frac13\sum_{k=1}^3
\frac{|\hat y_k^{(3)}(x)-\hat y_k^{(2)}(x)|}
{y_{k,\max}-y_{k,\min}}
+I(n\text{ 为奇数})\lambda_o\frac13\sum_{k=1}^3e_{k,\mathrm{leave}}.
```

奇数排数可以进入 Pareto 搜索，但必须携带由跨层验证误差驱动的风险标签。正式基准取 `\lambda_d=0.25,\lambda_o=1`，并对其进行敏感性分析。

### 4.2 求解方法

对每个整数 `n` 枚举连续网格 `(a,b)`，合并全部候选后按风险修正目标执行全局非支配筛选。当前可行性网格含 6975 个候选，得到 302 个 Pareto 候选，其中 104 个位于奇数排数层。

综合平衡方案采用归一化风险修正目标到理想点的欧氏距离最小值：

```math
x_B=\arg\min_{x\in\mathcal P}\|z(x)\|_2.
```

## 5. Q4：权重空间与最小最大后悔

对 Pareto 候选的风险修正目标进行归一化，令

```math
\mathcal W=\{w:w_k\ge0,\ \sum_kw_k=1\},
\qquad
J(x,w)=\sum_{k=1}^3w_kz_k(x).
```

定义

```math
Regret(x,w)=J(x,w)-\min_{x'\in\mathcal P}J(x',w),
```

则偏好鲁棒方案为

```math
x_R=\arg\min_{x\in\mathcal P}\max_{w\in\mathcal W}Regret(x,w).
```

当前使用 21 级权重单纯形网格；正式结果需继续检查网格加密后方案是否稳定。

## 6. Q5：结构扰动稳定性与条件工况

### 6.1 定量主体

当前最小实验采用

```math
a'\sim N(a,0.01^2),\qquad
b'\sim N(b,0.075^2),
```

并截断至可行域。排数采用离散场景

```math
n'\in\{n-1,n,n+1\},\qquad
P=(0.1,0.8,0.1).
```

对每个方案抽样 2500 次，报告均值、标准差、5%/50%/95% 分位数和最坏值。

### 6.2 条件工况场景

附件不含入口流量、入口温度和热源强度变化数据，因此仅依据 Q1 母模型给出条件趋势：

- 流量提高通常增强换热并降低热阻，同时显著提高压降。
- 入口温度升高会抬升绝对结温，且可能通过物性变化改变三项指标。
- 在线性导热近似下，热源强度提高将近似按比例放大温升，但不能据此声称无量纲指标保持不变。

## 7. 当前模型决策

1. 保留 Route B 为主路线，但 Q2 收敛为“三次岭响应面 + 二次基线分歧风险”，不保留未获证据支持的 RBF 增强。
2. 保留 Route A 作为三次模型在后续审查失败时的回退路线。
3. Q3 继续搜索全部整数排数；奇数层不是禁区，但证据等级低于已观测偶数层。
4. Q4 偏好鲁棒性与 Q5 物理扰动稳定性必须分别报告，不得互相替代。
