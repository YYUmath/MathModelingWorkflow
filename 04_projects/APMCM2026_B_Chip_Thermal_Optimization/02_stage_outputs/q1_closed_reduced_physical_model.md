# Q1 闭合降阶物理模型

## 1. 建模目标

问题一需要建立可明确计算的结构参数—性能指标关系，而不能只停留在控制方程或抽象映射。为此，将三维流固共轭传热系统降阶为三层模型：

```text
结构参数 (a,b,n)
-> 等效几何量
-> 流动与换热状态量
-> 性能指标 (R*, Δp*, U*)
```

最终模型写为

```math
\boxed{
\left(R^*,\Delta p^*,U^*\right)
=\mathbf F(a,b,n;\boldsymbol\theta)
}
```

其中 `θ` 包含固定几何尺寸、材料物性、工况参数和需要标定的经验系数。函数结构由传热与流动机理确定，不调用 Q2 代理模型。

## 2. 第一层：结构参数到等效几何量

设针肋为等效方柱，微通道特征宽度为 `w_c`，针肋高度为 `H_p`，每排横向针肋数为 `m`，针肋区域基准流体体积为 `V_0`，基准换热面积为 `A_0`。定义

```math
d_p(a)=aw_c,\qquad
H_m(b)=bH_c,\qquad
N_p(n)=mn.
```

针肋总体积和侧壁换热面积为

```math
V_p(a,n)=mn(aw_c)^2H_p,
```

```math
A_p(a,n)=4mnaw_cH_p.
```

因此，针肋区域孔隙率、有效流通面积和总换热面积分别为

```math
\varepsilon(a,n)
=1-\frac{V_p(a,n)}{V_0}
=1-C_vna^2,
```

```math
A_f(a,n)=A_{f,0}\varepsilon(a,n),
```

```math
A_{\mathrm{ht}}(a,n)
=A_0+A_p(a,n)
=A_0(1+C_Ana).
```

其中

```math
C_v=\frac{mw_c^2H_p}{V_0},\qquad
C_A=\frac{4mw_cH_p}{A_0}.
```

利用 `D_h=4V_f/A_w`，等效水力直径写为

```math
D_{h,p}(a,n)
=D_{h,0}
\frac{1-C_vna^2}{1+C_wna}.
```

该式体现：针肋数量与宽度增加会降低孔隙率、增加湿周并减小等效水力直径。

歧管等效截面积和水力直径为

```math
A_m(b)=W_mH_cb=A_{m,0}b,
```

```math
D_{h,m}(b)
=\frac{2W_mH_cb}{W_m+H_cb}.
```

## 3. 第二层：等效几何量到流动状态量

固定总体积流量 `Q_v` 时，针肋区和歧管区平均速度为

```math
u_p(a,n)
=\frac{Q_v}{A_f(a,n)}
=\frac{Q_v}{A_{f,0}(1-C_vna^2)},
```

```math
u_m(b)
=\frac{Q_v}{A_m(b)}
=\frac{Q_v}{A_{m,0}b}.
```

对应 Reynolds 数为

```math
Re_p(a,n)=\frac{\rho u_p(a,n)D_{h,p}(a,n)}{\mu},
```

```math
Re_m(b)=\frac{\rho u_m(b)D_{h,m}(b)}{\mu}.
```

### 3.1 压降状态

歧管段、无针肋微通道段和针肋阵列段压降分别表示为

```math
\Delta p_m(b)
=\left[
f_m(Re_m)\frac{L_m}{D_{h,m}(b)}+K_m
\right]
\frac{\rho u_m^2(b)}{2},
```

```math
\Delta p_c(a,n)
=f_c(Re_p)\frac{L_c}{D_{h,p}(a,n)}
\frac{\rho u_p^2(a,n)}{2},
```

```math
\Delta p_p(a,n)
=mnK_p(a,Re_p)
\frac{\rho u_p^2(a,n)}{2}.
```

针肋绕流系数采用满足阻塞增强规律的参数化形式

```math
K_p(a,Re_p)
=C_K\frac{a^{r_K}}{(1-a)^{s_K}}Re_p^{-t_K},
\qquad
C_K,r_K,s_K>0,\quad t_K\ge0.
```

系统总压降函数为

```math
\boxed{
\Delta p(a,b,n)
=\Delta p_m(b)
+\Delta p_c(a,n)
+\Delta p_p(a,n)
}
```

### 3.2 流量分配状态

歧管轴向压差相对于支路压降越大，支路流量越不均匀。定义流量分配失配数

```math
\Lambda(a,b,n)
=\frac{\Delta p_m(b)}
{\Delta p_c(a,n)+\Delta p_p(a,n)}.
```

用单调饱和函数表示支路流量变异系数

```math
\boxed{
M_q(a,b,n)
=C_q\frac{\Lambda(a,b,n)}
{1+\Lambda(a,b,n)}
}
```

其中 `C_q>0` 为由歧管布置决定的分配系数。该式满足 `Λ→0` 时流量趋于均匀，`Λ` 增大时失配程度上升并趋于饱和。

## 4. 第三层：流动状态量到换热状态量

Prandtl 数为

```math
Pr=\frac{\mu c_p}{k_f}.
```

将针肋扰动和孔隙率影响写入 Nusselt 数关联式：

```math
Nu(a,n)
=Nu_0
+C_hRe_p^{r_h}Pr^{s_h}
\left(\frac{na}{1-C_vna^2}\right)^{t_h},
```

其中 `C_h,r_h,s_h,t_h>0`。平均对流换热系数为

```math
\bar h(a,n)
=\frac{k_fNu(a,n)}{D_{h,p}(a,n)}.
```

流量不均匀会降低有效换热利用率，定义

```math
\eta_q(a,b,n)
=\frac{1}{1+C_\eta M_q^2(a,b,n)}.
```

因此有效换热系数为

```math
h_{\mathrm{eff}}(a,b,n)
=\eta_q(a,b,n)\bar h(a,n).
```

等效总热阻函数为

```math
\boxed{
R_{\mathrm{th}}(a,b,n)
=R_{\mathrm{cond}}
+R_{\mathrm{spread}}
+\frac{1}
{\eta_fh_{\mathrm{eff}}(a,b,n)
A_{\mathrm{ht}}(a,n)}
}
```

其中 `η_f` 为针肋效率。

## 5. 性能指标函数

### 5.1 无量纲热阻

令题目采用的热阻基准为 `R_ref`，则

```math
\boxed{
R^*(a,b,n)
=\frac{R_{\mathrm{th}}(a,b,n)}{R_{\mathrm{ref}}}
}
```

### 5.2 无量纲压降

令题目采用的压降基准为 `Δp_ref`，则

```math
\boxed{
\Delta p^*(a,b,n)
=\frac{\Delta p(a,b,n)}{\Delta p_{\mathrm{ref}}}
}
```

### 5.3 无量纲温度非均匀性

流量分配失配会造成局部换热系数差异。若局部换热满足 `h_i∝q_i^{r_h}`，在平均流量附近一阶线性化，则温升相对离散程度近似与 `r_hM_q` 成正比。再考虑热扩散对温差的平滑作用，定义

```math
\beta_T(a,b,n)
=\frac{R_{\mathrm{conv}}(a,b,n)}
{R_{\mathrm{th}}(a,b,n)},
```

其中

```math
R_{\mathrm{conv}}
=\frac{1}{\eta_fh_{\mathrm{eff}}A_{\mathrm{ht}}}.
```

温度非均匀性物理代理量写为

```math
U_{\mathrm{phy}}(a,b,n)
=U_0+C_T\beta_T(a,b,n)r_hM_q(a,b,n)
+C_sR_{\mathrm{spread}}.
```

令题目采用的温度非均匀性基准为 `U_ref`，则

```math
\boxed{
U^*(a,b,n)
=\frac{U_{\mathrm{phy}}(a,b,n)}{U_{\mathrm{ref}}}
}
```

## 6. 最终闭合模型

综上，定义参数向量

```math
\boldsymbol\theta=
\left(
A_{f,0},A_{m,0},A_0,D_{h,0},
W_m,H_c,H_p,L_m,L_c,m,
\rho,\mu,k_f,c_p,
R_{\mathrm{cond}},R_{\mathrm{spread}},\eta_f,
C_v,C_A,C_w,C_K,r_K,s_K,t_K,
C_q,C_h,r_h,s_h,t_h,C_\eta,
U_0,C_T,C_s,
R_{\mathrm{ref}},\Delta p_{\mathrm{ref}},U_{\mathrm{ref}}
\right).
```

则问题一建立的结构参数—性能指标数学模型为

```math
\boxed{
\begin{aligned}
R^*(a,b,n)
&=\frac{1}{R_{\mathrm{ref}}}
\left[
R_{\mathrm{cond}}+R_{\mathrm{spread}}
+\frac{1}
{\eta_fA_{\mathrm{ht}}(a,n)
\eta_q(a,b,n)\bar h(a,n)}
\right],\\
\Delta p^*(a,b,n)
&=\frac{
\Delta p_m(b)+\Delta p_c(a,n)+\Delta p_p(a,n)
}{\Delta p_{\mathrm{ref}}},\\
U^*(a,b,n)
&=\frac{
U_0+C_T\beta_T(a,b,n)r_hM_q(a,b,n)
+C_sR_{\mathrm{spread}}
}{U_{\mathrm{ref}}}.
\end{aligned}
}
```

该模型已实现从 `(a,b,n)` 到三项性能指标的闭合函数关系。固定几何量由附件 1 给定或量取；经验系数可依据题包参考论文、少量 CFD 或后续附件数据标定。Q1 确定函数结构和机理约束，Q2 只负责建立数据代理并验证，不反向定义 Q1。

## 7. 参数影响分析

### 7.1 针肋宽度比

```math
\frac{\partial A_{\mathrm{ht}}}{\partial a}>0,\qquad
\frac{\partial\varepsilon}{\partial a}<0,\qquad
\frac{\partial u_p}{\partial a}>0.
```

因此增大 `a` 会增加换热面积并强化局部换热，但也会提高流速和针肋绕流损失。压降总体具有上升倾向，热阻和非均匀性由两种效应竞争决定。

### 7.2 歧管深高比

```math
\frac{\partial u_m}{\partial b}<0,\qquad
\frac{\partial D_{h,m}}{\partial b}>0.
```

因此歧管段压降随 `b` 增大具有下降倾向，进而降低 `Λ` 和 `M_q`，可能提高流量均匀性和有效换热利用率。由于总压降还包含针肋与微通道损失，不能仅由此断言总压降严格单调。

### 7.3 针肋排数

```math
\Delta_nA_{\mathrm{ht}}>0,\qquad
\Delta_n\varepsilon<0,\qquad
\Delta_n\Delta p_p>0.
```

排数增加会强化换热，也会增加累计阻力和阻塞程度，因此存在明显的热阻—压降权衡。`n` 必须作为整数变量分析。
