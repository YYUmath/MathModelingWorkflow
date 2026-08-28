# Q1 问题级章节审查包

## Metadata

- Contest: APMCM 2026 中文赛项
- Problem: B 题 高性能芯片热管理系统的优化问题
- Question: Q1
- Current paper template: 状态不明；当前仅形成问题级审查包
- Core model file: `02_stage_outputs/q1_closed_reduced_physical_model.md`
- Figures/tables used: `q1_mechanism_pathway.png`、`q1_mechanism_direction_table.csv`
- Review status: revised draft

## 1. 本问问题重述

问题一要求依据传热与流动基本机理，建立针肋宽度比 `a`、歧管深高比 `b` 和整数针肋排数 `n` 与无量纲热阻 `R*`、无量纲压降 `Δp*`、无量纲温度非均匀性 `U*` 之间的数学模型，并分析三个参数的影响规律。

## 2. 问题分析

仅列出流固共轭控制方程无法直接回答“结构参数与性能指标之间的关系”。因此，本文将三维共轭传热系统降阶为三个可连接的函数层：首先将 `a,b,n` 转换为孔隙率、流通面积、换热面积和水力直径；其次利用质量守恒、压降分解和换热关联式计算速度、Reynolds 数、流量失配及有效换热系数；最后将这些状态量代入热阻、压降和温度非均匀性指标函数，从而形成闭合关系

```math
\boxed{(R^*,\Delta p^*,U^*)=\mathbf F(a,b,n;\boldsymbol\theta)}.
```

其中 `θ` 为固定几何、物性、工况及可标定系数。Q1 独立建立函数结构，不使用 Q2 数据结果反向证明机理。

## 3. 模型假设与符号

1. 冷却液为稳态、不可压缩单相流体，忽略重力。
2. 固定工况下材料物性近似为常数。
3. 流固界面无滑移，温度和法向热流连续。
4. 针肋采用保持体积、湿周和阻塞效应的等效方柱降阶表示。
5. 在附件未明确温度非均匀性定义时，以流量失配和热扩散构造可标定物理代理，不虚构精确指标公式。

| 符号 | 含义 |
|---|---|
| `a=d_p/w_c` | 针肋宽度比 |
| `b=H_m/H_c` | 歧管深高比 |
| `n` | 沿流向针肋排数，整数 |
| `ε,A_f,A_ht,D_h` | 孔隙率、流通面积、换热面积、水力直径 |
| `M_q,h_eff` | 支路流量失配程度、有效换热系数 |
| `R*,Δp*,U*` | 三项无量纲性能指标 |

## 4. 模型建立

### 4.1 流固共轭传热物理母模型

流体区域满足连续方程、Navier-Stokes 方程和能量方程：

```math
\nabla\cdot\mathbf u=0,
```

```math
\rho(\mathbf u\cdot\nabla)\mathbf u=-\nabla p+\mu\nabla^2\mathbf u,
```

```math
\rho c_p(\mathbf u\cdot\nabla T_f)=k_f\nabla^2T_f.
```

固体区域满足

```math
\nabla\cdot(k_s\nabla T_s)+q'''=0.
```

母模型用于确定函数形式应遵守的守恒关系；下面通过等效几何和关联式将其闭合为 `a,b,n` 的显式复合函数。

### 4.2 第一层：结构参数到等效几何量

令每排横向针肋数为 `m`，则

```math
d_p=aw_c,\qquad H_m=bH_c,\qquad N_p=mn.
```

由针肋体积、湿周和阻塞面积得到

```math
\varepsilon(a,n)=1-C_vna^2,
```

```math
A_f(a,n)=A_{f,0}(1-C_vna^2),
\qquad
A_{\mathrm{ht}}(a,n)=A_0(1+C_Ana),
```

```math
D_{h,p}(a,n)=D_{h,0}
\frac{1-C_vna^2}{1+C_wna}.
```

歧管几何量为

```math
A_m(b)=A_{m,0}b,\qquad
D_{h,m}(b)=\frac{2W_mH_cb}{W_m+H_cb}.
```

### 4.3 第二层：等效几何量到流动与换热状态量

固定体积流量 `Q_v` 时，

```math
u_p(a,n)=\frac{Q_v}{A_{f,0}(1-C_vna^2)},\qquad
u_m(b)=\frac{Q_v}{A_{m,0}b}.
```

总压降写为

```math
\Delta p(a,b,n)=\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n),
```

其中

```math
\Delta p_m=
\left[f_m\frac{L_m}{D_{h,m}}+K_m\right]\frac{\rho u_m^2}{2},
```

```math
\Delta p_c=f_c\frac{L_c}{D_{h,p}}\frac{\rho u_p^2}{2},
```

```math
\Delta p_p=mnK_p(a,Re_p)\frac{\rho u_p^2}{2},
\quad
K_p=C_K\frac{a^{r_K}}{(1-a)^{s_K}}Re_p^{-t_K}.
```

定义歧管轴向压差与支路阻力的失配数及支路流量不均匀度：

```math
\Lambda=\frac{\Delta p_m}{\Delta p_c+\Delta p_p},
\qquad
M_q=C_q\frac{\Lambda}{1+\Lambda}.
```

采用含针肋扰动项的换热关联式：

```math
Nu=Nu_0+C_hRe_p^{r_h}Pr^{s_h}
\left(\frac{na}{1-C_vna^2}\right)^{t_h},
```

```math
\bar h=\frac{k_fNu}{D_{h,p}},\qquad
\eta_q=\frac{1}{1+C_\eta M_q^2},\qquad
h_{\mathrm{eff}}=\eta_q\bar h.
```

### 4.4 第三层：状态量到性能指标

```math
R^*(a,b,n)=\frac{1}{R_{\mathrm{ref}}}
\left[
R_{\mathrm{cond}}+R_{\mathrm{spread}}
+\frac{1}{\eta_fA_{\mathrm{ht}}(a,n)
h_{\mathrm{eff}}(a,b,n)}
\right],
```

```math
\Delta p^*(a,b,n)=
\frac{\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n)}
{\Delta p_{\mathrm{ref}}}.
```

令对流热阻占比

```math
\beta_T=\frac{R_{\mathrm{conv}}}{R_{\mathrm{th}}},
\qquad
R_{\mathrm{conv}}=\frac{1}{\eta_fh_{\mathrm{eff}}A_{\mathrm{ht}}},
```

则温度非均匀性物理代理为

```math
U^*(a,b,n)=
\frac{U_0+C_T\beta_T(a,b,n)r_hM_q(a,b,n)
+C_sR_{\mathrm{spread}}}{U_{\mathrm{ref}}}.
```

综上，三项指标均已明确写成 `a,b,n` 的复合函数，形成闭合模型 `F(a,b,n;θ)`。固定几何量由附件 1 给定或量取，经验系数可通过参考文献、独立 CFD 或实验标定；这种标定只确定参数值，不改变 Q1 的物理函数结构。

## 5. 参数影响规律

对于针肋宽度比，

```math
\frac{\partial A_{\mathrm{ht}}}{\partial a}>0,\qquad
\frac{\partial\varepsilon}{\partial a}<0,\qquad
\frac{\partial u_p}{\partial a}>0.
```

因此增大 `a` 同时强化换热面积与流动阻塞，压降总体上升，而热阻和非均匀性由换热强化、流量分配恶化两种效应竞争决定。

对于歧管深高比，

```math
\frac{\partial u_m}{\partial b}<0,\qquad
\frac{\partial D_{h,m}}{\partial b}>0.
```

增大 `b` 会降低歧管段流速和压降，并通过降低 `Λ` 改善流量分配；但总压降和热性能还受微通道、针肋段约束，不能外推为任意范围内“越大越好”。

对于整数针肋排数，

```math
\Delta_nA_{\mathrm{ht}}>0,\qquad
\Delta_n\varepsilon<0,\qquad
\Delta_n\Delta p_p>0.
```

排数增加同时增加换热面积、扰动次数和累计阻力，存在明显热阻—压降权衡，必须采用整数差分而非连续导数分析。

## 6. 本问结论与边界

本文先由传热和流动守恒方程建立物理母模型，再通过等效几何函数、流动换热状态函数和性能指标函数，将三个结构参数逐层传递至三项指标，最终建立闭合关系 `F(a,b,n;θ)`。该模型能够明确解释针肋宽度比、歧管深高比和整数针肋排数的作用路径与相互权衡。

当前缺少的固定尺寸、关联式系数及指标归一化基准只影响模型参数的数值标定，不影响已建立的函数结构。温度非均匀性采用可标定物理代理，待获得官方定义时替换其指标层即可。Q2 可用于数据代理和独立验证，但不反向定义或证明 Q1。

## 7. 插入决定

| Section | Status | Required revision |
|---|---|---|
| Problem restatement and analysis | revised draft | 团队审查 |
| Assumptions and symbols | revised draft | 核验固定尺寸定义 |
| Model establishment | revised draft | 标定前保持参数化表达 |
| Parameter influence analysis | revised draft | 团队审查 |
| Evidence package | revised draft | 团队审查 |

当前不得插入最终全文，原因是官方模板状态仍为 `unclear`，且等待团队接受 Q1 闭合模型。
