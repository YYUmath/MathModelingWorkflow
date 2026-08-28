# Q1 单问正式写作证据包

## 1. 分析过程

问题一的目标不是仅列出流固共轭控制方程，而是建立可由三个结构参数直接计算三项性能指标的数学关系。本文先以质量、动量和能量守恒为物理母模型，再构造闭合降阶函数链：

```text
(a,b,n)
-> (孔隙率、流通面积、换热面积、水力直径)
-> (速度、Reynolds 数、分段压降、流量失配、Nusselt 数、有效换热系数)
-> (R*, Δp*, U*)
```

最终得到

```math
\boxed{(R^*,\Delta p^*,U^*)=\mathbf F(a,b,n;\boldsymbol\theta)}
```

其中 `θ` 包含附件给定或可量取的固定几何量、工况物性和待标定经验系数。Q1 独立确定函数结构和机理约束，不调用 Q2 的代理模型、响应曲线或数值结论。

## 2. 必要示意图

| 图 | 文件 | 作用 | 边界 |
|---|---|---|---|
| Q1 闭合降阶物理模型图 | `06_figures/q1_mechanism_pathway.png` | 展示结构参数经等效几何量和状态量到三项指标的闭合函数链 | 不展示 Q2 数据趋势 |

## 3. 核心公式与推导

### 3.1 物理母模型

结构参数决定流体域、固体域及流固界面。在稳态不可压缩单相流假设下，流体区域满足连续方程、Navier-Stokes 方程和能量方程，固体区域满足稳态导热方程，流固界面满足无滑移、温度连续和热流连续条件。该母模型保证降阶函数满足传热与流动基本机理。

### 3.2 第一层：结构参数到等效几何量

令微通道特征宽度为 `w_c`，针肋高度为 `H_p`，每排横向针肋数为 `m`，则

```math
d_p=aw_c,\qquad H_m=bH_c,\qquad N_p=mn.
```

采用等效方柱针肋，定义

```math
\varepsilon(a,n)=1-C_vna^2,
```

```math
A_f(a,n)=A_{f,0}(1-C_vna^2),
```

```math
A_{\mathrm{ht}}(a,n)=A_0(1+C_Ana),
```

```math
D_{h,p}(a,n)
=D_{h,0}\frac{1-C_vna^2}{1+C_wna}.
```

歧管截面积和水力直径为

```math
A_m(b)=A_{m,0}b,\qquad
D_{h,m}(b)=\frac{2W_mH_cb}{W_m+H_cb}.
```

这些函数将 `a,b,n` 明确写入物理模型中的换热面积、流通面积和水力尺度。其适用前提是几何拓扑不变，系数 `C_v,C_A,C_w` 由附件结构尺寸确定或量取。

### 3.3 第二层：等效几何量到流动与换热状态量

固定体积流量 `Q_v` 时，

```math
u_p(a,n)=\frac{Q_v}{A_{f,0}(1-C_vna^2)},\qquad
u_m(b)=\frac{Q_v}{A_{m,0}b}.
```

```math
Re_p(a,n)=\frac{\rho u_pD_{h,p}}{\mu},\qquad
Re_m(b)=\frac{\rho u_mD_{h,m}}{\mu}.
```

总压降分解为歧管段、微通道段和针肋阵列段：

```math
\Delta p(a,b,n)=\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n),
```

```math
\Delta p_m=
\left[f_m(Re_m)\frac{L_m}{D_{h,m}}+K_m\right]\frac{\rho u_m^2}{2},
```

```math
\Delta p_c=
f_c(Re_p)\frac{L_c}{D_{h,p}}\frac{\rho u_p^2}{2},
```

```math
\Delta p_p=
mnK_p(a,Re_p)\frac{\rho u_p^2}{2},
\quad
K_p=C_K\frac{a^{r_K}}{(1-a)^{s_K}}Re_p^{-t_K}.
```

为表示歧管供液能力对支路流量均匀性的作用，定义

```math
\Lambda(a,b,n)=
\frac{\Delta p_m(b)}{\Delta p_c(a,n)+\Delta p_p(a,n)},
```

```math
M_q(a,b,n)=C_q\frac{\Lambda}{1+\Lambda}.
```

针肋扰动、流速和阻塞效应通过 Nusselt 数进入换热模型：

```math
Nu(a,n)=Nu_0+C_hRe_p^{r_h}Pr^{s_h}
\left(\frac{na}{1-C_vna^2}\right)^{t_h},
```

```math
\bar h(a,n)=\frac{k_fNu}{D_{h,p}},\qquad
\eta_q(a,b,n)=\frac{1}{1+C_\eta M_q^2},
```

```math
h_{\mathrm{eff}}(a,b,n)=\eta_q(a,b,n)\bar h(a,n).
```

### 3.4 第三层：状态量到性能指标

等效总热阻及无量纲热阻为

```math
R_{\mathrm{th}}=
R_{\mathrm{cond}}+R_{\mathrm{spread}}
+\frac{1}{\eta_fh_{\mathrm{eff}}A_{\mathrm{ht}}},
\qquad
R^*(a,b,n)=\frac{R_{\mathrm{th}}}{R_{\mathrm{ref}}}.
```

无量纲压降为

```math
\Delta p^*(a,b,n)=
\frac{\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n)}
{\Delta p_{\mathrm{ref}}}.
```

附件未明确温度非均匀性的具体定义，因此依据“支路流量失配造成局部换热差异、热扩散平滑温差”的机理构造可标定物理代理：

```math
\beta_T(a,b,n)=\frac{R_{\mathrm{conv}}(a,b,n)}
{R_{\mathrm{th}}(a,b,n)},
\qquad
R_{\mathrm{conv}}=\frac{1}{\eta_fh_{\mathrm{eff}}A_{\mathrm{ht}}},
```

```math
U^*(a,b,n)=
\frac{U_0+C_T\beta_T(a,b,n)r_hM_q(a,b,n)
+C_sR_{\mathrm{spread}}}{U_{\mathrm{ref}}}.
```

因此，三项指标均已成为 `a,b,n` 的显式复合函数。Q1 确定函数结构；固定尺寸及经验系数可由附件 1、参考文献或少量独立物理试验标定。

## 4. 参数影响规律

| 参数 | 几何与状态量变化 | 对性能指标的机理影响 |
|---|---|---|
| 针肋宽度比 `a` | `A_ht` 增大，`ε` 与 `D_h,p` 减小，`u_p` 和针肋绕流损失增大 | 压降总体上升；换热强化与阻塞竞争使热阻、非均匀性可能非单调 |
| 歧管深高比 `b` | `A_m` 与 `D_h,m` 增大，`u_m` 降低，歧管段压降下降 | 通常降低歧管损失并改善供液均匀性；总指标方向仍受其他分段损失约束 |
| 针肋排数 `n` | 换热面积、扰动次数和累计局部损失均增加 | 存在热阻降低与压降增加的权衡；`n` 必须作整数离散分析 |

## 5. 证据映射

| 论文结论 | 支撑模型 | 图表或文件 | 状态 |
|---|---|---|---|
| 已建立从三个结构参数到三项指标的闭合函数 | 三层函数链及最终 `F(a,b,n;θ)` | `q1_closed_reduced_physical_model.md`、机理图 | supported |
| `a,n` 同时强化换热与阻力 | `A_ht, ε, u_p, Δp_p, Nu` 函数 | 方向表 | supported |
| `b` 主要改变歧管阻力与流量分配 | `A_m,D_h,m,Δp_m,Λ,M_q` 函数 | 方向表 | supported |
| 温度非均匀性采用可标定物理代理而非虚构精确定义 | `M_q,β_T,U*` 函数 | 模型边界说明 | supported |
| Q1 模型结构独立于 Q2 | 模型边界与参数标定说明 | 本证据包 | supported |
