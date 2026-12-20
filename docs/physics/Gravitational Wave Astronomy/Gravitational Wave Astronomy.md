# Gravitational Wave Astronomy

Office hour: Mon 4:00-5:00 p.m.

## Introduction

### 不同波段的探测器

天基探测器：LISA，太极，天琴  mHz 波段

Pulser Timing Array： nHz 波段

## 相对论基础

找对偶基可以用对应分量的梯度方向，即
$$
\theta^{\alpha} = \nabla x^{\alpha}
$$

### 测地线方程

可以用几何语言写成
\[
\nabla_{\vec{P}} \vec{P} = 0 \equiv P^{\beta} P^{\alpha} {}_{; \beta} = 0
\]


### 测地线偏移方程

对于两个粒子，在 $t=0$ 时两个粒子速度相等，相对位置为 $\xi = x_{B} - x_{A}$
\[
\dv[2]{\xi^{i}}{t} = - \pdv{\Phi}{x^{i}}{x^{j}} \xi^{j}
\]
在相对论情形下，让 $\xi(\zeta) = P_{B} (\zeta) - P_{A} (\zeta)$
\[
\nabla_{\vec{P}} \vec{\xi} = 0
\]
利用 $[P, \xi] = 0$，得到
\[
\nabla_{P} (\nabla_{P} \xi) = (P^{\alpha}{}_{; \gamma \delta} - P^{\alpha} {}_{;\delta \gamma}) \xi^{\gamma} P^{\delta} = - R^{\alpha} {}_{\beta \gamma \delta} P^{\beta} \xi^{\gamma} P^{\delta}
\]
如此引入 Riemann 张量
$$
[\nabla_{\gamma},\nabla_{\delta}]V^{\alpha}=R^{\alpha}{}_{\beta\gamma\delta}V^{\beta}
$$

$$
\begin{aligned}{R_{\phantom{\alpha}\beta\gamma\delta}^{\alpha}}&{{}=\partial_{\gamma}\Gamma_{\phantom{\alpha}\beta\delta}^{\alpha}-\partial_{\delta}\Gamma_{\phantom{\alpha}\beta\gamma}^{\alpha}}\\ {}&{{}\quad+\Gamma_{\phantom{\alpha}\mu\gamma}^{\alpha}\Gamma_{\phantom{\mu}\beta\delta}^{\mu}-\Gamma_{\phantom{\alpha}\mu\delta}^{\alpha}\Gamma_{\phantom{\mu}\beta\gamma}^{\mu}}\\ \end{aligned}
$$

和牛顿情形对比可以得到
\[
\pdv{\Phi}{x^{i}}{x^{j}} = R^{i} {}_{0j0}
\]

## 弱场近似和引力波解

近似条件
\[
\frac{GM}{c^{2} R} \ll 1
\]
按照此形式的展开称为 Post-Minkowski，此外如果再加上低速条件 $v \ll c$，就可以变成牛顿近似。

### 弱场近似下的相对论

\[
g_{\alpha \beta} = \eta_{\alpha \beta} + h_{\alpha \beta}
\]

此处的弱场意味着
\[
|\boldsymbol{v}| \ll 1, \quad |\partial_t h_{\mu\nu}| \ll |\partial_i h_{\mu\nu}|, \quad |T^{0i}| \ll T^{00}, \quad |T^{ij}| \ll T^{00} \simeq \rho
\]
测地线方程的近似给出
\[
\frac{\mathrm{d}^{2}x^{i}}{\mathrm{d}t^{2}}\simeq-\Gamma^{i} {}_{00}=-\partial_{0}h_{0i}+\frac{1}{2}\partial_{i}h_{00}\simeq\frac{1}{2}\partial_{i}h_{00}
\]

### 弱场 Einstein 方程

弱场近似给出
$$
\begin{aligned}{R_{\mu\nu}^{(1)}}&{{}=\frac{1}{2}\left(\partial_{\alpha}\partial_{\mu}h^{\alpha}{}_{\nu}+\partial_{\alpha}\partial_{\nu}h^{\alpha}{}_{\mu}-\Box h_{\mu\nu}-\partial_{\mu}\partial_{\nu}h\right)}\\ {R^{(1)}}&{{}=\partial_{\alpha}\partial_{\beta}h^{\alpha\beta}-\Box h} \end{aligned}
$$
场方程化为
$$
\begin{aligned}{2G_{\mu\nu}^{(1)}}&{{}=\partial_{\alpha}\partial_{\mu}h^{\alpha}{}_{\nu}+\partial_{\alpha}\partial_{\nu}h^{\alpha}{}_{\mu}-\Box h_{\mu\nu}-\partial_{\mu}\partial_{\nu}h}\\ {}&{{}\quad-\eta_{\mu\nu}\left(\partial_{\alpha}\partial_{\beta}h^{\alpha\beta}-\Box h\right)=16\pi G T_{\mu\nu}} \end{aligned}
$$
引入反迹微扰

$$
\bar{h}_{\mu\nu}=h_{\mu\nu}-\frac{1}{2}\eta_{\mu\nu}h
$$

在四维时空中， $\bar{h} = \eta^{\mu\nu}\bar{h}_{\mu\nu} = -h$，所以反变换具有同样形式

$$
h_{\mu\nu}=\bar{h}_{\mu\nu}-\frac{1}{2}\eta_{\mu\nu}\bar{h}
$$

场方程变为

$$
-\Box\bar{h}_{\mu\nu}-\eta_{\mu\nu}\partial_{\alpha}\partial_{\beta}\bar{h}^{\alpha\beta}+\partial_{\mu}\partial^{\alpha}\bar{h}_{\alpha\nu}+\partial_{\nu}\partial^{\alpha}\bar{h}_{\alpha\mu}=16\pi G T_{\mu\nu}
$$

#### Lorenz 规范

对于迹反转之后的 EQ，我们利用 Lorenz Gauge 来简化它：作一个保持弱场展开有效的小坐标变换，把  $\xi^{\mu}$ 及其变化都按微扰一阶计
$$
x^{\prime\mu}=x^{\mu}+\xi^{\mu}(x),\qquad\partial_{\nu}\xi^{\mu}=O(h)
$$

张量变换律，在一阶精度下，新的微扰为

$$
h_{\mu\nu}^{\prime}=h_{\mu\nu}-\partial_{\mu}\xi_{\nu}-\partial_{\nu}\xi_{\mu}
$$
因此，在可解相应波动方程的区域内，选择

$$
\Box\xi_{\mu}=\partial^{\nu}\bar{h}_{\mu\nu}
$$

便能施加四个 Lorenz 规范条件

$$
\partial^{\nu}\bar{h}_{\mu\nu}=0
$$
注意：这四个方程并不能完全消去四个自由度！在 Lorenz 规范下场方程变为
\[
\square \bar{h}_{\mu \nu} = - 16 \pi G T_{\mu \nu}
\]
那么这个形式显然有推迟解
$$
\bar{h}_{\mu\nu}(t,x)=4G\int\frac{T_{\mu\nu}(t-|x-x^{\prime}|,x^{\prime})}{|x-x^{\prime}|}\mathrm{d}^{3}x^{\prime}
$$
在远场区展开这个解的形式，如果源是静止的，那么解的形式可以写作
$$
\begin{align*}\mathrm{d}s^{2}=&~-\left(1-\frac{2G M}{r}\right)\mathrm{d}t^{2}-\frac{4G\epsilon_{i j k}J^{j}x^{k}}{r^{3}}\mathrm{d}t\mathrm{d}x^{i}\\&+\left(1+\frac{2G M}{r}\right)\delta_{i j}\mathrm{d}x^{i}\mathrm{d}x^{j}+O(r^{-3})\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}\end{align*}
$$

## 相对论星体

### 星体内部的场方程解

假设球对称度规形式为
\[
\dd{s}^{2} = -e^{2 \Phi (r)} \dd{t}^{2} + e^{2 \Lambda (r)} \dd{r}^{2} + r^{2} \dd{\Omega}^{2}
\]
静态流体元保持 $(r,\theta,\varphi)$不变，其四速度及自然共动正交标架为

$$
e_{\hat{0}}=u=e^{-\Phi}\partial_{t},\quad e_{\hat{r}}=e^{-\Lambda}\partial_{r}
$$

$$
e_{\hat{\theta}}=r^{-1}\partial_{\theta},\quad e_{\hat{\varphi}}=(r\sin\theta)^{-1}\partial_{\varphi}
$$

忽略黏性、热流、磁应力和压力各向异性，流体满足

$$
T^{\mu\nu}=(\varepsilon+P)u^{\mu}u^{\nu}+P g^{\mu\nu},\qquad T^{\hat{\alpha}\hat{\beta}}=\mathrm{d i a g}(\varepsilon,P,P,P)
$$

对应的坐标分量为

$$
T^{t t}=e^{-2\Phi}\varepsilon,\quad T^{r r}=e^{-2\Lambda}P
$$

$$
T^{\theta\theta}=\frac{P}{r^{2}},\quad T^{\varphi\varphi}=\frac{P}{r^{2}\sin^{2}\theta}
$$

对能动张量作协变散度，利用度规相容性，有

$$
0=u^{\alpha}\nabla_{\beta}\big[\big(\varepsilon+P\big)u^{\beta}\big]+\big(\varepsilon+P\big)a^{\alpha}+\nabla^{\alpha}P
$$

沿  $u_{\alpha}$ 缩并，并用  $u_{\alpha}a^{\alpha}=0$，得到能量守恒式

$$
u^{\alpha}\nabla_{\alpha}\varepsilon+\big(\varepsilon+P\big)\nabla_{\alpha}u^{\alpha}=0
$$

用  $q^{\mu}\alpha=\delta^{\mu}\alpha+u^{\mu}u_{\alpha}$ 投影到共动空间，则得到相对论 Euler 方程

$$
\begin{array}{r}{\big(\varepsilon+P\big)a^{\mu}=-\big(g^{\mu\nu}+u^{\mu}u^{\nu}\big)\nabla_{\nu}P}\end{array}
$$
取时间分量即
\[
\dv{P}{r} = - (\epsilon + P) \dv{\Phi}{r}
\]

### TOV方程

计算曲率所需的非零联络系数为

$$
\begin{aligned}
\Gamma^{t} {}_{tr}&=\Phi^{\prime},&\Gamma^{r}{}_{tt}&=e^{2\Phi-2\Lambda}\Phi^{\prime},&\Gamma^{r}{}_{rr}&=\Lambda^{\prime},\\
\Gamma^{r}{}_{\theta\theta}&=-r e^{-2\Lambda},&\Gamma^{r}{}_{\varphi\varphi}&=-r e^{-2\Lambda}\sin^{2}\theta,\\
\Gamma^{\theta}{}_{r\theta}&=\frac{1}{r},&\Gamma^{\varphi}{}_{r\varphi}&=\frac{1}{r},\\
\Gamma^{\theta}{}_{\varphi\varphi}&=-\sin\theta\cos\theta,&\Gamma^{\varphi}{}_{\theta\varphi}&=\cot\theta
\end{aligned}
$$

其中下方两个指标交换所得的分量相同。在流体共动的正交标架中， $T_{\hat{a}\hat{b}} = \mathrm{diag}(\varepsilon, P, P, P)$。将以上联络代入曲率定义并缩并，爱因斯坦方程的三个不同分量成为

$$
G_{\hat{0}\hat{0}}=\frac{1-e^{-2\Lambda}}{r^{2}}+\frac{2\Lambda^{\prime}e^{-2\Lambda}}{r}=\frac{1}{r^{2}}\frac{\mathrm{d}}{\mathrm{d}r}\left[r\bigl(1-e^{-2\Lambda}\bigr)\right]=8\pi G\varepsilon
$$

$$
G_{\hat{r}\hat{r}}=-\frac{1-e^{-2\Lambda}}{r^{2}}+\frac{2\Phi^{\prime}e^{-2\Lambda}}{r}=8\pi G P
$$

$$
G_{\hat{\theta}\hat{\theta}}=G_{\hat{\varphi}\hat{\varphi}}=e^{-2\Lambda}\left[\Phi^{\prime\prime}+\left(\Phi^{\prime}\right)^{2}-\Phi^{\prime}\Lambda^{\prime}+\frac{\Phi^{\prime}-\Lambda^{\prime}}{r}\right]=8\pi G P
$$

定义质量函数 $e^{- \Lambda(r)} = 1 - \frac{2 m(r)}{r}$，那么上述几个方程给出
\[
\dv{m(r)}{r} = 4 \pi r^{2} \rho (r)
\]

\[
\dv{\Phi (r)}{r} = \frac{m(r) + 4 \pi r^{3} P (r)}{r (r - 2m (r))}
\]

把下面方程里面的 $\Phi$ 用 $P$ 替代，就可以得到 TOV 方程的形式
$$
\frac{\mathrm{d}P}{\mathrm{d}r}=-\frac{G\big(\varepsilon+P\big)\big(m+4\pi r^{3}P\big)}{r(r-2G m)}
$$

## 引力波的产生和传播

主要内容就是另一个笔记里面的，这里简单补充



## 双星系统的辐射

### 辐射功率

\[
\dv{E}{t} = \dv{}{t} \left(- \frac{\mu M}{2a}\right) = P_{\rm GW}
\]

把辐射角分布积分，得到
\[
\dv{E}{t} = - \frac{32}{5} \frac{\mu^{2} M^{3}}{a^{5}} = - \frac{32}{5} (M \Omega)^{10/3} \frac{\mu^{2}}{M^{2}}
\]
所以能量和角动量的变化率就是
$$
\frac{dE}{dt}=\frac{d}{dt}(-\frac{\mu M}{2a})=\frac{d}{dt}\left[-\frac{1}{2}\mu(M\Omega)^{3}/2\right]\\
\frac{dL}{dt}=\frac{d}{dt}(H a^{2}\Omega)=\frac{d}{dt}\left[\mu(M\Omega)^{2}/2\right]
$$
积分可以得到 inspiral 过程中角速度的变化
\[
\Omega = \left(\frac{5}{256}\frac{1}{\mu M^{2/3}} \frac{1}{t_{0} - t}\right)^{3/8}
\]

### PN 展开

在轨道半径减小的时候，后期速度接近光速，需要引入 PN 修正来表示相对论带来的影响
\[
E = E_{0} + E_{1} v^{2} + E_{2} v^{4} + \cdots
\]

\[
P = P_{0} + P_{1} v^{2} + P_{2} v^{4} + \cdots
\]

对于 1PN，修正因子为
$$
E_{0}+v^{2}E_{1}=-\frac{1}{2}\mu v^{2}-\frac{1}{8}\mu v^{4}(5-3\eta)
$$
其中 $\eta = \frac{\mu}{M}$，辐射功率即为
$$
P_{0}+v^{2}P_{1}=\frac{32}{5}\eta^{2}v^{10}\left[1-v^{2}\left(\frac{2927}{336}+\frac{5}{4}\eta\right)\right]
$$
辐射反作用是 2.5 PN 效应

>  如何判断一项属于多少 PN：看周期的比值和典型速度的多少次方成正比

### Inspiral 部分的引力波波型

<img src="./Gravitational%20Wave%20Astronomy.assets/image-20261117200310275.png" alt="image-20261117200310275" style="zoom:50%;" />

如何重构引力波的波型？一般在频域上展开
\[
\tilde{h} (f) = \int \dd{t} h(t) e^{i 2 \pi f t} = A (f) e^{i \psi(f)}
\]
考虑
$$
h_{+}(t)=A(t)_{\text{rec}} \cos\Phi(t)_{\text{ret}},\,t_{\text{rec}}=t-r
$$

\[
A(t)=\frac{1}{r}\left(M_{c}\right)^{\frac{5}{4}}\left(\frac{5}{t_{0}-t}\right)^{\frac{1}{4}}\left(\frac{1+\cos^{2} \theta}{2}\right)
\]

\[
\Phi(t)=2\int_{t_{i}}^{t}dt^{\prime}w(t^{\prime})
\]

对其作 FT，得到
\[
\tilde{h}(f) = \int \dd{t} \, A(t)_{\mathrm{ret}} \cos (\Phi(t)) \, e^{i2\pi f t} = \frac{1}{2} e^{i2\pi f r} \int \dd{t}_{ret} \, A(t_{ret}) \, (e^{i\Phi(t_{ret})} + e^{-i\Phi(t_{ret})}) \, e^{i2\pi f t_{ret}}
\]
采用 stationaty phase 近似，即忽略掉相位上震荡导致相互抵消的部分，上述表达式可以近似为
\[
\tilde{h}(f) \approx \frac{1}{2} e^{i2\pi fr} \int dt' A(t') e^{i [2\pi f t' - \Phi(t')]}
\]
上式的主要贡献来自 $2 \pi f = \dot{\Phi}$ 的时候，我们假设这个时间是 $t = t_{1}$ ，那么波型在频域上的分量可以如下展开
\[
\Phi(t)=\Phi(t_{1})+2\pi f(t-t_{1})+\frac{\ddot{\Phi}(t_{1})}{2}(t-t_{1})^{2}+\cdots
\]
定义 $x = \sqrt{\frac{\ddot{\Phi}(t_{1})}{2}(t-t_{1})^{2}}$，那么之前的积分就是
\[
\tilde{h} (f) = \frac{1}{2} e^{i2\pi f r} A(t_{1}) e^{i k\pi f t_{1} - \Phi(t_{1})} \sqrt{\frac{2}{\ddot{\Phi}(t_{1})}} \int_{-\infty}^{\infty} dx e^{-ix^{2}}\\ 
= \frac{1}{2} e^{i\psi_{+}} A(t_{1}) \left( \frac{2\pi}{\Phi(t_{1})} \right)^{1/2}
\]
其中 $\psi_{+}=2\pi f(t_{1}+r/c)-\Phi(t_{1})-\pi/4$，利用 inspiral 的角速度关系反解上述时间，得到
\[
t_{0}-t_{1}=\frac{5}{256}M_{c}^{-5/3}(\pi f)^{-8/3}
\]
另一方面，带入得到 $h_{+}$的振幅  $A_{+}(f)$ 等于

\[
A_{+} (f) = \frac{1}{2} A(t_{1}) \left[ \frac{2\pi}{\Phi(t_{1})} \right]^{\frac{1}{2}} = \left( \frac{5}{24} \right)^{\frac{1}{2}} \frac{1}{\pi^{2/3}} \frac{M_{c}^{5/6}}{r} f^{-7/6} \left( \frac{1 + \cos^{3}\theta}{2} \right)
\]

### Ringdown 部分的引力波波型

从扭曲的黑洞到旋转黑洞，在 Kerr 度规的基础上作微扰
\[
g_{\mu \nu} = g_{\rm kerr} + \epsilon h_{\mu \nu}
\]
场方程给出
\[
G_{\mu \nu} (g) = G_{\mu \nu} (g_{\rm kerr}) + \epsilon G^{(1)} (h_{\mu \nu}) + \epsilon^{2} G^{(2)} + \cdots = 0
\]
仅考虑线性项，为了简化，假设背景是史瓦西的，并且仅仅研究标量场的传播
\[
\Phi_{1 \alpha} {}^{\alpha} = 0 \Rightarrow \frac{1}{f} \pdv[2]{\Phi}{t} +  \frac{1}{r^{2}\sin^{2} \theta} \pdv[2]{\Phi}{\varphi} + \frac{1}{r^{2}} \left(r^{2} f \pdv{\Phi}{r}\right) + \frac{1}{r^{2} \sin \theta} \pdv{}{\theta} \left(\sin \theta \pdv{\Phi}{\theta}\right) = 0
\]
其中 $f = 1 - \frac{2m}{r}$，所以分离变量之后得到解的形式为
$$
\Phi(t,r, \theta, \varphi)=e^{-i\omega t}e^{i m\varphi}R(r)T(\theta)
$$
分离变量后的方程是
$$
\frac{1}{\sin \theta}\frac{d}{d r}\left(\sin \theta\frac{d Y}{d\theta}\right)+\left(A-\frac{m^{2}}{\sin^{2}\theta}\right)Y=0 \\ 
f\frac{d}{d r}\left(f\frac{d u}{d r}\right)+\left[\omega^{2}-f\left(\frac{A}{r^{2}}+\frac{2M}{r^{3}}\right)\right]u=0
$$
其中 $u = Rr$，显然 $\theta$ 方向的本征函数是球谐函数，对于径向来说，在 Eddinton 坐标下，径向方程可以改写为
\[
\dv[2]{u}{r_{*}} + \left\{\omega^{2} - f \left[\frac{l(l+1)}{r^{2}} + \frac{2M}{r^{3}}\right]\right\}u = 0
\]
在 $r_{*} \to -\infty$ 以及 $r_{*} \to \infty$ 处，上述方程的近似形式给出边界条件为
$$
u\rightarrow e^{i\omega r_{*}},\quad r\rightarrow\infty
$$

$$
u\rightarrow e^{- i w r_{*}}, \quad r\rightarrow2m
$$

满足这些边界条件的 $\omega$ 是分立的，可以解得这些本征频率为
\[
\omega_{nlm} = \omega_{R} - i \omega_{I}
\]
现在能测到的大多是衰减最慢的 220 模
\[
h_{QNN}=A_{220}e^{-i\omega_{220}t}
\]

## 双中子星系统

如何区分双中子星系统？一种方法是利用中子星的潮汐形变，这是进入引力波相位修正最大的一项。

假设外部潮汐力可以表示为
\[
U_{\rm tide} = \frac{1}{2} \mathcal{E}_{ij} x_{i} x_{j}
\]
在中子星的共动系中，我们需要再加上一项离心势
\[
\Phi_{\rm c} = \frac{1}{2} \omega^{2} (x^{2} + y^{2})
\]
在球坐标展开到第二阶，这个势能就是
\[
\Phi_{\rm c} = \frac{1}{3} \omega^{2} r^{2} + \frac{1}{6} \omega^{2} (x^{2} + y^{2} - 2 z^{2}) = \frac{1}{3} \omega^{2} r^{2} (1 - P_{2} (\cos \theta))
\]

受力平衡可以写作
\[
\nabla P + \rho \nabla \Phi = 0
\]
我们假设中子星为不可压缩流体，展开这个形式，就可以得到
\[
\nabla \delta P + \rho \nabla \delta \Phi + \delta \rho \nabla \Phi_{0} = 0
\]

\[
\delta \Phi = \delta U + V = \delta U + U_{\rm tide} + \Phi_{c}
\]

其中
\[
U_{\rm tide} = \frac{1}{2} \mathcal{E}_{ij} x^{i} x^{j}
\]
我们假设在潮汐场的影响下星体的四极形变为
\[
Q_{ij} = - \lambda \mathcal{E}_{ij}
\]
并且引入 Love Number
\[
k_{2} = \frac{3}{2} G \lambda R^{-5}
\]
利用不可压缩流体的性质，假设每一个质量元相对于平衡位置的移动为 $\xi_{j}$
\[
\nabla \cdot \vec{\xi} = 0, \quad \delta \rho = - \vec{\xi} \cdot \nabla \rho_{0}, \quad \delta P = - \vec{\xi} \cdot \nabla P_{0}
\]
并且在球坐标下把这些一阶量展开
\[
\xi^{r} = r f_{lm} (r) Y_{lm} (\theta, \phi), \quad \delta P = P_{lm} (r) Y_{lm} (\theta, \phi) \\
\delta \rho = \rho_{lm} (r) Y_{lm} (\theta, \phi), \quad \delta U = U_{lm} (r) Y_{lm} (\theta, \phi) \\
V = V_{lm} (r) Y_{lm} (\theta, \phi)
\]
那么描述微扰的运动方程在牛顿近似下可以写为（平衡+泊松）
\[
\nabla \delta P + \rho \nabla \delta \Phi + \delta \rho \nabla \Phi_{0} = 0, \quad \nabla^{2} \delta \Phi = 4 \pi \delta \rho
\]
注意到所有零阶项都是球对称的，所以我们可以直接把它拆成角向和径向的
\[
P_{lm} + \rho (U_{lm} + V_{lm}) = 0, \quad P'_{lm} + \rho (U'_{lm} + V'_{lm}) + \rho_{lm} \partial_{r} \Phi_{0} = 0
\]
考虑不可压缩带来的限制
\[
\rho_{lm} = - r f_{lm} \rho'_{0}, \quad P_{lm} = - r f_{lm} P'_{0} = \frac{m_{0}}{r} f_{lm}
\]
带入这个限制，我们可以把 Poisson 方程化为
\[
\frac{1}{r^{2}} \partial_{r} (r^{2} \partial_{r} U_{lm}) - l(l + 1) U_{lm} = 4 \pi \rho_{lm}
\]

\[
r^{2} U''_{lm} + 2r U'_{lm} - l (l + 1) U_{lm} = 4 \pi r^{2} \rho_{lm}
\]

\[
r^{2} V''_{lm} + 2r V'_{lm} - l(l + 1) V_{lm} = 0
\]

所以这个方程是解显然为
\[
V_{lm} = \frac{4 \pi}{2l + 1} d_{lm} r^{l}
\]
并且在中子星外部
\[
U_{lm}^{\rm out} = \frac{4 \pi}{2 l + 1}  \frac{Q^{N}_{lm}}{r^{l+1}}
\]





## 地面探测器和引力波数据

### 地面探测器

地面探测器的部分在[之前的笔记](./Gravitational%20Waves/Detecting%20Gravitiational%20Waves)已经讲得很清楚了

### 引力波数据处理

这一节对于随机过程，信噪比以及匹配滤波之类的分析也可以见[之前的笔记](./Gravitational%20Waves/Detecting%20Gravitiational%20Waves)

#### 贝叶斯分析

根据贝叶斯定理
\[
P (A, B) = P(A | B) P(B)
\]

\[
P(A | B ) = \frac{P (B | A) P(A)}{P(B)}
\]

已知数据，想要反推参数，假设 A 为参数，B 为数据，那么 $P(A)$ 在这里就是理论的先验参数分布。



## 引力波测量的经典和量子噪声

见[之前的笔记](./Gravitational%20Waves/Quantum%20Noise.md)
