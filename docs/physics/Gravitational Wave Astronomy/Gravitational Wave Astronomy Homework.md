# Gravitational Wave Astronomy Homework

## 第一次作业

### 约定与要求

>   默认  $c = 1$，保留  $G$，场方程不含宇宙学常数，号差为  $(-, +, +, +)$；采用  $[\nabla_\gamma, \nabla_\delta] V^\alpha = R^\alpha {}_{\beta\gamma\delta} V^\beta$。可引用讲义已证明的公式，但须写出本题的具体计算与物理解释。带帽指标表示正交归一标架分量；不得把坐标分量直接当作仪器读数。

### 非正交坐标中的同一个标量场

在二维欧氏平面上取坐标变换

$$
x=u,\qquad y=v+\frac{\kappa}{2}u^{2}
$$

其中 $u$, $v$ 的量纲为长度,  $\kappa \neq 0$ 为长度倒数。考虑标量场  $F(x, y) = y$

(a) (4分) 将坐标基  $e_{u}, e_{v}$ 用  $e_{x}, e_{y}$ 表示，求度规矩阵  $g_{ab}$ 及其逆矩阵  $g^{ab}$

\[
\partial_{u} = \pdv{x}{u} \pdv{}{x} + \pdv{y}{u} \pdv{}{y}
\]

\[
\partial_{v} = \pdv{x}{v} \pdv{}{x} + \pdv{y}{v} \pdv{}{y}
\]

代入上述关系，得到
\[
\partial_{u} = \partial_{x} + \kappa u \partial_{y}
\]

\[
\partial_{v} = \partial_{y}
\]

即
\[
e_{u} = e_{x} + \kappa u e_{y} \quad e_{v} = e_{y}
\]
其度规矩阵的表达式就是
\[
g_{ab} = \begin{pmatrix}
1 + \kappa^{2} u^{2} & \kappa u \\
\kappa u & 1
\end{pmatrix}
\]
其逆矩阵可以写为
\[
g^{ab} = \begin{pmatrix}
1 & - \kappa u  \\
-\kappa u & 1 + \kappa^{2} u^{2}
\end{pmatrix}
\]


(b) (4分) 分别给出 $\dd F$ 在协基 $(\dd u, \dd v)$ 中的分量，以及  $\nabla F$ 在坐标基  $(e_u, e_v)$ 中的分量。解释这两组分量为什么可以不同。

\[
\dd{F} = \dd{y} = \pdv{y}{u} \dd{u} + \pdv{y}{v} \dd{v} = \kappa u \dd{u} + \dd{v}
\]

\[
\nabla F = e_{y} = e_{v}
\]

这两组分量不同的原因是 $\dd{F}$ 是一个 1-form，位于该基的对偶空间中。所以用对偶基对 $\dd{F}$ 进行展开的系数和用坐标基对 $\nabla F$ 进行展开的系数之间应该用度规进行指标升降。实际上，我们利用 $g^{ab}$ 把前者的指标进行一次上升，马上就可以得到后者的形式
\[
\begin{pmatrix}
1 & - \kappa u  \\
-\kappa u & 1 + \kappa^{2} u^{2}
\end{pmatrix} \begin{pmatrix}
\kappa u \\
1
\end{pmatrix} = \begin{pmatrix}
0 \\
1
\end{pmatrix}
\]


(c) (7分) 计算所需联络系数及 Hessian  $H_{ab} = \nabla_a \nabla_b F$，与  $\partial_a \partial_b F$ 比较。一位同学由  $\partial_u^2 F \neq 0$ 断言 “这个标量场的梯度随位置改变”，其论证错在哪里？

利用联络系数和度规之间的关系
\[
\Gamma^{\alpha} {}_{\beta \gamma} = \frac{1}{2} g^{\alpha \rho} (g_{\rho \beta, \gamma} + g_{\rho \gamma, \beta} - g_{\gamma \beta, \rho})
\]
先计算出度规导数中的所有非零项为
\[
g_{uu, u} = 2 \kappa^{2} u, \quad g_{uv, u} = \kappa, \quad g_{vu, u} = \kappa
\]
代入得到联络系数的所有非零分量为
\[
\Gamma^{v} {}_{uu} = \kappa
\]

所以我们可以计算出 Hessian 的各个分量为
\[
H_{ab} = \nabla_{a} \nabla_{b} F  \\ =
\nabla_{a} (\partial_{b} F) = \partial_{a} \partial_{b} F - \Gamma^{c} {}_{ab} \partial_{c} F
\]
唯一的非零联络系数是 $\Gamma^{v}{}_{uu} = \kappa$，其余 $\Gamma^{u}{}_{ab} = \Gamma^{v}{}_{uv} = \Gamma^{v}{}_{vv} = 0$。于是
\[
H_{uu} = \partial_{u}^{2} F - \Gamma^{v} {}_{uu} \partial_{v} F = \kappa - \kappa = 0,
\]
\[
H_{uv} = \partial_{u}\partial_{v} F - \Gamma^{c}{}_{uv}\partial_{c}F = 0,\qquad
H_{vv} = \partial_{v}^{2} F - \Gamma^{c}{}_{vv}\partial_{c}F = 0,
\]
所以 $H_{ab} = 0$，而
\[
\partial_{a} \partial_{b} F = \begin{pmatrix}
\kappa & 0 \\
0 & 0
\end{pmatrix}
\]
可以看到二者是不一样的。一位同学由  $\partial_u^2 F \neq 0$ 断言 “这个标量场的梯度随位置改变”，这个论断没有考虑在移动的时候基矢量的变化，所以忽略了联络项的影响，这是这个论断错误的原因。




### 能量密度与能流由谁测量？

在某事件的局部惯性系 S 中，理想流体静止，且

$$
T^{\mu\nu}=\mathrm{d i a g}(\varepsilon,P,P,P),\qquad\;\varepsilon>0,\quad P\geq0.
$$

观察者沿 x 轴以坐标速度 v 运动， $|v| < 1$，四速度为  $U^{\mu} = \gamma(1, v, 0, 0)$， $\gamma = (1 - v^2)^{-1/2}$。其瞬时惯性系采用  $t' = \gamma(t - vx)$、 $x' = \gamma(x - vt)$

(a) (8分) 求  $T^{\prime00}$、 $T^{\prime0x}$、 $T^{\prime xx}$ 和  $T^{\prime yy}$。用  $\mathcal{E}(U) = T_{\mu\nu}U^{\mu}U^{\nu}$ 独立核对能量密度，并解释压强为何出现在运动观察者测得的能量密度中。

从流体静止系到观测者瞬时惯性系到洛伦兹变换为
\[
\Lambda^{\mu} {}_{\nu} = \begin{pmatrix}
\gamma & - \gamma v & 0 & 0 \\
- \gamma v & \gamma & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix}
\]
我们直接对能动量张量进行洛伦兹变换
\[
T'^{\mu \nu} = \Lambda^{\mu} {}_{\alpha} \Lambda^{\nu} {}_{\beta} T^{\alpha \beta}
\]
在该惯性系到坐标下分量表示为
\[
T'^{\mu \nu} =
\begin{pmatrix}
\gamma & - \gamma v & 0 & 0 \\
- \gamma v & \gamma & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix} \begin{pmatrix}
\epsilon & 0 & 0 & 0 \\
0 & P & 0 & 0 \\
0 & 0 & P & 0 \\
0 & 0 & 0 & P
\end{pmatrix} \begin{pmatrix}
\gamma & - \gamma v & 0 & 0 \\
- \gamma v & \gamma & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix} \\ = 
\begin{pmatrix}
\gamma & - \gamma v & 0 & 0 \\
- \gamma v & \gamma & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{pmatrix} \begin{pmatrix}
\epsilon \gamma & - \epsilon \gamma v & 0 & 0 \\
- P \gamma v & P \gamma & 0 & 0 \\
0 & 0 & P & 0 \\
0 & 0 & 0 & P
\end{pmatrix} = \begin{pmatrix}
\epsilon \gamma^{2} + P \gamma^{2} v^{2} & - (\epsilon + P) \gamma^{2} v & 0 & 0 \\
- (\epsilon + P) \gamma^{2} v & \epsilon \gamma^{2} v^{2} + P \gamma^{2} & 0 & 0 \\
0 & 0 & P & 0 \\
0 & 0 & 0 & P
\end{pmatrix}
\]
从上述表达式中可以直接读出
\[
T'^{00} = \epsilon \gamma^{2} + P \gamma^{2} v^{2} \\
T'^{0x} = - (\epsilon + P) \gamma^{2} v \\
T'^{xx} = \epsilon \gamma^{2} v^{2} + P \gamma^{2} \\
T'^{yy} = P
\]
利用能量密度的协变形式进行一个检查
\[
E(U) = T_{\mu \nu} U^{\mu} U^{\nu} = \epsilon \gamma^{2} + P \gamma^{2} v^{2}
\]
压强出现在运动观测者能量密度中的原因：Lorentz 变换会把静止系中的动量流密度混入能量密度分量。



(b) (6分) 取  $P = \varepsilon/3$，计算  $T = g_{\mu\nu}T^{\mu\nu}$。将该物质作为爱因斯坦方程的局部引力源，分别判断标量曲率 $R$ 与 Ricci 张量  $R_{\mu\nu}$ 是否为零。能否因 $T = 0$ 就认为这里是真空？

\[
T = g_{\mu \nu} T^{\mu \nu} = 0
\]
代入爱因斯坦方程中
\[
R_{\mu \nu} = 8 \pi G (T_{\mu \nu} - \frac{T}{2} g_{\mu \nu}) = 8 \pi G T_{\mu \nu}
\]
可以得到 Ricci 张量不为零，但是再收缩一次之后可以得到 Ricci 标量等于零。

不能因 $T = 0$ 就认为这里是真空，因为存在非零的 Ricci 张量和 Riemann 张量。



(c)（6分）改考虑沿 $+x$ 传播的理想光束， $T^{\mu\nu}=I k^{\mu}k^{\nu}$，其中  $I>0$、 $k^{\mu}=(1,1,0,0)$。求上述观察者测得的能量密度。是否存在任何类时观察者测得该光束的能量通量为零？给出不依赖某个特殊坐标系的理由。

在上述观测者的局部惯性系中
\[
k'^{\mu} = \Lambda^{\mu} {}_{\nu} k^{\nu}
\]
代入洛伦兹变换的具体形式就可以得到
\[
k'^{\mu} = \begin{pmatrix}
\gamma (1 - v) \\
\gamma (1 - v) \\
0 \\ 
0
\end{pmatrix}
\]
所以上述观测者系中的能动量张量为
\[
T'^{\mu \nu} = I \begin{pmatrix}
\gamma^{2} (1 - v)^{2} & \gamma^{2} (1 - v)^{2} & 0 & 0 \\
\gamma^{2} (1 - v)^{2} &  \gamma^{2} (1 - v)^{2} & 0 & 0 \\
0 & 0 & 0 & 0 \\
0 & 0 & 0 & 0
\end{pmatrix}
\]
测得的能量密度就是
\[
E = I \gamma^{2} (1 - v)^{2}
\]
不存在能测得该光束能量通量为 $0$ 的类时观察者。不依赖坐标系的理由：对任意类时四速度 $U$，都有 $k_{\mu}U^{\mu} \neq 0$ ，于是任何类时观察者测得的能量密度
\[
\mathcal{E}(U) = I\,(k_{\mu}U^{\mu})^{2} > 0
\]
恒成立；而零尘埃 $T^{\mu\nu} = Ik^{\mu}k^{\nu}$ 的能流大小恒等于其能量密度，所以能流也永不为零。



### 有核心的球对称引力场：潮汐总是径向拉伸吗？

在欧氏三维空间考虑牛顿势

$$
\Phi(r)=-\frac{G M}{\sqrt{r^{2}+b^{2}}},\qquad M>0,\quad b>0,\quad G M/b\ll1.
$$

定义潮汐张量  $\mathcal{E}_{ij} = \nabla_i \nabla_j \Phi$，分离矢量满足  $\ddot{\xi}^\hat{i} = -\mathcal{E}_j^\hat{i} \xi^\hat{j}$。球坐标度规为
\[
{\dd{l}^{2} = \dd r^{2} + r^{2} \dd{\theta}^{2} + r^{2} \sin^{2} \theta \dd{\phi}^{2}}
\]
(a) （7分） 对一般径向标量  $F(r)$，由协变导数求 Hessian 在球坐标正交归一标架中的各分量；再写成笛卡尔分量的形式，使用  $n_i = x_i/r$

先计算球坐标度规对应的联络系数非零项，得到
\[
\begin{aligned}
\Gamma^{r}{}_{\theta \theta} &= -r \\
\Gamma^{r}{}_{\phi \phi} &= -r \sin{\left(\theta\right)}^2 \\
\Gamma^{\theta}{}_{r \theta} &= r^{-1} \\
\Gamma^{\theta}{}_{\theta r} &= r^{-1} \\
\Gamma^{\theta}{}_{\phi \phi} &= -\sin{\left(\theta\right)} \cos{\left(\theta\right)} \\
\Gamma^{\phi}{}_{r \phi} &= r^{-1} \\
\Gamma^{\phi}{}_{\theta \phi} &= \frac{\cos{\left(\theta\right)}}{\sin{\left(\theta\right)}} \\
\Gamma^{\phi}{}_{\phi r} &= r^{-1} \\
\Gamma^{\phi}{}_{\phi \theta} &= \frac{\cos{\left(\theta\right)}}{\sin{\left(\theta\right)}}
\end{aligned}
\]
所以 Hessian 的分量可以表示为
\[
H_{ab} = \nabla_{a} \nabla_{b} F(r) = \partial_{a} \partial_{b} F - \Gamma^{c}{}_{ab} \partial_{c} F
\]
由于 $F$ 是径向的，$\partial_{a}F = \delta_{a}^{r}\,\partial_{r}F$，且 $\partial_{a}\partial_{b}F$ 仅当 $a = b = r$ 时等于 $\partial_{r}^{2}F$、其余分量为零，所以上述表达式化为
\[
H_{ab} = \partial_{a}\partial_{b} F - \Gamma^{r} {}_{ab} \partial_{r} F
\]
在球坐标 coordinate basis 下的 Hessian 分量为
\[
H_{ab} = \begin{pmatrix}
\partial^{2}_{r} F & 0 & 0 \\
0 & r \partial_{r} F & 0 \\
0 & 0 & r \sin^{2} \theta \partial_{r} F
\end{pmatrix}
\]
换到正交归一标架下，就是
\[
H = \partial_{r}^{2} F e_{\hat{r}}e_{\hat{r}} + \frac{\partial_{r} F}{r} e_{\hat{\theta}} e_{\hat{\theta}} + \frac{\partial_{r} F}{r} e_{\hat{\phi}} e_{\hat{\phi}}
\]
这个分量坐标变换到笛卡尔坐标下，得到
\[
H_{ij} = \pdv{r}{x_{i}} \pdv{r}{x_{j}} H_{rr} + \pdv{\theta}{x_{i}} \pdv{\theta}{x_{j}} H_{\theta \theta} + \pdv{\phi}{x_{i}} \pdv{\phi}{x_{j}} H_{\phi \phi} \\= 
n_{i} n_{j} H_{rr} + \frac{n_{z} n_i-\delta_{iz}}
{r \sqrt{1 - n_{z}^{2}}} \frac{n_{z} n_j-\delta_{jz}}
{r \sqrt{1 - n_{z}^{2}}} H_{\theta \theta} + \frac{\epsilon_{izm}n_m}{r(1-n_z^2)} \frac{\epsilon_{jzn}n_n}{r(1-n_z^2)} H_{\phi \phi} \\ =
n_{i} n_{j} \partial_{r}^{2} F + \left(\delta_{ij} - n_{i} n_{j}\right) \frac{\partial_{r} F}{r}
\]



(b)（4分）代入给定的  $\Phi$ ，求径向和两个横向的潮汐本征值。找出径向拉伸、径向压缩以及径向线性潮汐为零的区域或位置。是否有三个方向同时压缩的区域？

给定的 $\Phi$ 在径向的导数为
\[
\partial_{r}^{2} \Phi = - \partial_{r}^{2} \frac{G M}{\sqrt{r^{2}+b^{2}}} = GM\frac{b^2-2r^2}{(r^2+b^2)^{5/2}}
\]

\[
\frac{\partial_{r} \Phi}{r} = \frac{GM}{(r^{2} + b^{2})^{3/2}}
\]

潮汐张量在正交归一标架中的径向本征值为
\[
\mathcal{E}_{\hat{r}\hat{r}} = \partial_{r}^{2} \Phi = GM\frac{b^2-2r^2}{(r^2+b^2)^{5/2}}
\]
两个横向本征值
\[
\mathcal{E}_{\hat{\theta}\hat{\theta}} = \mathcal{E}_{\hat{\phi}\hat{\phi}} = \frac{\partial_{r} \Phi}{r} = \frac{GM}{(r^{2} + b^{2})^{3/2}}
\]
$\mathcal{E}_{\hat r\hat r}$ 的符号由 $b^{2} - 2r^{2}$ 决定，所以径向压缩的区域为 $0 < r < \frac{\sqrt{2}}{2} b$，径向拉伸的区域为 $r > \frac{\sqrt{2}}{2} b$，径向线性潮汐为零的位置是 $r = \frac{\sqrt{2}}{2} b$ 处的球面。

横向本征值恒为正，即横向在所有位置都压缩。所以三个方向同时压缩的区域为 $0 < r < \frac{\sqrt{2}}{2} b$



(c)（6分）用  $\nabla^{2}\Phi = 4\pi G\rho$ 求密度  $\rho(r)$，以及  $M_{\mathrm{enc}}(r) = 4\pi\int_{0}^{r}\rho(s)s^{2}\,\mathrm{d}s$，核对总质量。

\[
\nabla^2\Phi = \frac1{r^2}\frac{d}{dr}\left(r^2\frac{d\Phi}{dr}\right) = \frac{3 GM b^{2}}{(r^{2} + b^{2})^{5/2}}
\]
所以密度分布为
\[
\rho (r) = \frac{3 M b^{2}}{4 \pi (r^{2} + b^{2})^{5/2}}
\]
积分得到总质量
\[
M_{\rm enc} (r) = 4 \pi \int_{0}^{r} \rho (s) s^{2} \, \dd{s} = M \frac{r^{3}}{(r^{2} + b^{2})^{3/2}}
\]
当 $r \to \infty$ 的时候，$M_{\rm enc} (r) \to M$，总质量为 $M$



(d) （3分） 分别给出  $r \rightarrow 0$ 和  $r \gg b$ 时  $\rho$、 $M_{enc}$ 与潮汐本征值的领先行为。原点没有唯一的径向方向，这是否意味着潮汐张量在那里奇异？

当 $r \to 0$ 时，$\rho (0) \to \frac{3M}{4 \pi b^{3}}$，$M_{\rm enc} \simeq M r^{3}/b^{3} \to 0$，潮汐本征值 $\mathcal{E}_{\hat r\hat r} \to \frac{GM}{b^{3}}$，$\mathcal{E}_{\hat\theta\hat\theta} = \mathcal{E}_{\hat\phi\hat\phi} \to \frac{GM}{b^{3}}$

当 $r \gg b$ 时，$\rho(r) \simeq \frac{3 M b^{2}}{4 \pi r^{5}}$，$M_{\rm enc} (r) \simeq M\left(1 - \frac{3b^{2}}{2r^{2}}\right) \to M$，潮汐本征值 $\mathcal{E}_{\hat r\hat r} \simeq -\frac{2GM}{r^{3}}$，$\mathcal{E}_{\hat\theta\hat\theta} = \mathcal{E}_{\hat\phi\hat\phi} \simeq \frac{GM}{r^{3}}$

原点没有唯一的径向方向，但这并不意味着潮汐张量在那里奇异。用笛卡尔形式
\[
\mathcal{E}_{ij} = n_i n_j\, \partial_r^2\Phi + (\delta_{ij} - n_i n_j)\, \frac{\partial_r\Phi}{r},
\]
当 $r \to 0$ 时 $\partial_r^2\Phi$ 与 $\partial_r\Phi/r$ 都趋于同一个极限 $GM/b^{3}$，所以
\[
\mathcal{E}_{ij}(0) = \frac{GM}{b^{3}}\,\delta_{ij},
\]
有限且各向同性，这里的奇异性仅仅是坐标变换引入的。




### 相同的加速度读数，是否意味着相同的曲率？

考虑一族静态度规

$$
\mathrm{d}s^{2}=-N(x)^{2}\mathrm{d}t^{2}+\mathrm{d}x^{2}+\mathrm{d}y^{2}+\mathrm{d}z^{2},\qquad N(x)>0.
$$

取正交标架  $e_{\hat{0}} = N^{-1}\partial_{t}$、 $e_{\hat{x}} = \partial_{x}$，其余两方向同理。$N$ 为光滑函数，撇号表示对 $x$ 求导。

(a) （7分） 求全部非零 Christoffel 符号，计算  $R^{x} {}_{txt}$ 和  $R_{\hat{x}\hat{0}\hat{x}\hat{0}}$。说明其他方向的独立潮汐分量是否为零。

全部非零 Christoffel 符号为
\[
\begin{aligned}
\Gamma^{t}{}_{tx} &= \frac{N'\left(x\right)}{N\left(x\right)} \\
\Gamma^{t}{}_{xt} &= \frac{N'\left(x\right)}{N\left(x\right)} \\
\Gamma^{x}{}_{tt} &= N\left(x\right) N' \left(x\right)
\end{aligned}
\]
Riemann 张量的分量为
\[
R^{x}{}_{txt} = N(x) N''(x)
\]

\[
R_{x0x0} = g_{xx} R^{x} {}_{txt} = N(x) N''(x)
\]

转换到题给的 non-coordinate basis 下就是
\[
R_{\hat{x}\hat{0}\hat{x}\hat{0}} = N^{-2} R_{x0x0} = \frac{N''(x)}{N(x)}
\]
其他方向的独立潮汐分量都是 $0$，因为 Riemann tensor 的其他分量都为 $0$



(b)（7分）对坐标位置固定的观察者，求四速度、四加速度及加速度计读数。比较
$$
N_{1}(x)=1+ax\quad(x>-1/a),\qquad N_{2}(x)=e^{ax},\qquad a>0.
$$

两者在 $x=0$ 的加速度计读数与潮汐曲率分别如何？哪一个度规描述平直时空？仅凭 $x=0$ 处这一只静止加速度计的读数，能否区分这两个情形？

对于坐标位置固定的观测者，世界线为 $x = \text{const}$，归一化四速度为
\[
u^{\alpha} = \dv{}{\tau} x^{\alpha} = \begin{pmatrix}
N^{-1} \\
0 \\
0 \\
0
\end{pmatrix}, \qquad u_{\alpha}u^{\alpha} = -N^{2}\cdot N^{-2} = -1 .
\]
四加速度
\[
a^{\alpha} = \dv{}{\tau} u^{\alpha} + \Gamma^{\alpha}{}_{\beta\gamma}u^{\beta}u^{\gamma} = \Gamma^{\alpha}{}_{tt}(u^{t})^{2} = \frac{\Gamma^{\alpha}{}_{tt}}{N^{2}},
\]
只有 $x$ 分量非零
\[
a^{\alpha} = \begin{pmatrix}
0 \\
N'/N \\
0 \\
0
\end{pmatrix}
\]
加速度计读数
\[
\sqrt{a_{\alpha}a^{\alpha}} = \frac{|N'|}{N}
\]

比较两个函数在 $x = 0$ 处
\[
\frac{N_{1}'}{N_{1}} = \frac{a}{1 + ax} \;\xrightarrow{x = 0}\; a, \quad R_{\hat{x}\hat{0}\hat{x}\hat{0}} = \frac{N_{1}''}{N_{1}} = 0
\]
\[
\frac{N_{2}'}{N_{2}} = a,\quad R_{\hat{x}\hat{0}\hat{x}\hat{0}} = \frac{N_{2}''}{N_{2}} = a^{2} \neq 0
\]
即 $x = 0$ 处两只静止加速度计的读数都是 $a$，但潮汐曲率一个是 $0$，一个是 $a^{2}$。$N_{1}$ 描述平直时空。仅凭 $x = 0$ 处这一只静止加速度计的读数，不能区分这两个情形。



(c)（6分） 一个光子从固定于  $x_{e}$ 的发射者沿 $x$ 方向传播至固定于  $x_{r}$ 的接收者。由光子测地线方程说明  $p_{t}$ 沿途守恒，并求局部测得的能量比  $E_{r}/E_{e}$，结合  $N_{1}$，判断 “测到了频移” 是否足以证明时空具有非零曲率。

度规不依赖 $t$，$\xi = \partial_{t}$ 是 Killing 矢量，故 $p_{t} = \xi_{\mu}p^{\mu}$ 沿测地线守恒。如果直接从测地线方程出发
\[
\dv{p_{t}}{\lambda} = \frac{1}{2}g_{\alpha\beta,t}\,p^{\alpha}p^{\beta} = 0
\]

也可以得到这个结果。固定于 $x$ 的观察者局部测得的光子能量为
\[
E(x) = -p_{\mu}u^{\mu} = -p_{t}\,u^{t} = \frac{-p_{t}}{N(x)}
\]
$p_{t}$ 沿途守恒，因此
\[
\frac{E_{r}}{E_{e}} = \frac{N(x_{e})}{N(x_{r})}
\]
结合 $N_{1} = 1 + ax$
\[
\frac{E_{r}}{E_{e}} = \frac{1 + a x_{e}}{1 + a x_{r}} \neq 1
\]

上一问中已证明 $N_{1}$ 给出的是平直时空，所以测到了频移不足以证明时空具有非零曲率，频移只反映两点 $N(x)$ 之比，而曲率 $R_{\hat{x}\hat{0}\hat{x}\hat{0}} = N''/N$ 是二阶效应。



### Schwarz's child 时空：悬停与圆形自由落体

给定外部度规

$$
\mathrm{d}s^{2}=-f(r)\mathrm{d}t^{2}+\frac{\mathrm{d}r^{2}}{f(r)}+r^{2}\big(\mathrm{d}\theta^{2}+\sin^{2}\theta\mathrm{d}\phi^{2}\big),\qquad f(r)=1-\frac{2m}{r},\quad m=G M>0
$$

只考虑 $r > 2m$，不要求推导这一度规，也不讨论圆轨道的稳定性。

(a) （5分）计算  $\Gamma^{r} {}_{tt}$、 $\Gamma^{t} {}_{tr}$，以及赤道面上的  $\Gamma^{r} {}_{\phi\phi}$。无需列出全部联络系数。

\[
\Gamma^{r}{}_{tt} = \frac{1}{2}g^{rr}\left(-\partial_{r}g_{tt}\right) = \frac{f f'}{2} = \frac{m}{r^{2}}\left(1 - \frac{2m}{r}\right)
\]
\[
\Gamma^{t}{}_{tr} = \frac{1}{2}g^{tt}\partial_{r}g_{tt} = \frac{f'}{2f} = \frac{m}{r^{2}f} = \frac{m}{r(r - 2m)}
\]
\[
\Gamma^{r}{}_{\phi\phi} = -\frac{1}{2}g^{rr}\partial_{r}g_{\phi\phi} = -fr\sin^{2}\theta \xrightarrow{\theta = \pi/2}\; -fr = -(r - 2m)
\]



(b) （7分） 一个观察者固定于  $(r,\theta,\phi)$ 。求其归一化四速度、四加速度  $a^{\mu}$ 和加速度计读数  $\sqrt{a_{\mu}a^{\mu}}$ ；检验弱场极限。

固定观察者的归一化四速度为
\[
u^{\mu} = \left(f^{-1/2}, 0, 0, 0\right)
\]
四加速度为
\[
a^{\mu} = \Gamma^{\mu}{}_{tt}(u^{t})^{2} = \frac{\Gamma^{\mu}{}_{tt}}{f}
\]
只有径向分量非零
\[
a^{\mu} = \left(0, \frac{m}{r^{2}}, 0, 0\right)
\]
加速度计读数
\[
\sqrt{a_{\mu}a^{\mu}} = \sqrt{g_{rr}(a^{r})^{2}} = \frac{m}{r^{2}\sqrt{f}} = \frac{m}{r^{2}\sqrt{1 - 2m/r}}
\]
弱场极限 $r \gg m$
\[
\sqrt{a_{\mu}a^{\mu}} \simeq \frac{m}{r^{2}}\left(1 + \frac{m}{r} + \cdots\right) \xrightarrow{r \gg m} \frac{GM}{r^{2}}
\]
回到牛顿引力加速度。



(c) （9分） 一个有质量的试验粒子在赤道面上作圆形自由落体运动，$r$ 为常数。由测地线方程求  $\Omega = d\phi / dt$，再由  $u_{\mu} u^{\mu} = -1$ 求  $u^t = dt / d\tau$。计算当地静止观察者测得的粒子速率，确定允许类时圆轨道的半径范围。

赤道面上 $r = \text{const}$，故 $\dv[2]{r}{\tau} = 0$，测地线方程的径向分量给出
\[
\Gamma^{r}{}_{tt}(u^{t})^{2} + \Gamma^{r}{}_{\phi\phi}(u^{\phi})^{2} = 0
\longrightarrow
\frac{m f}{r^{2}}(u^{t})^{2} - fr(u^{\phi})^{2} = 0
\]
于是
\[
\Omega^{2} = \left(\dv{\phi}{t}\right)^{2} = \left(\frac{u^{\phi}}{u^{t}}\right)^{2} = \frac{m}{r^{3}}
\]
\[
\Omega = \sqrt{\frac{m}{r^{3}}}
\]

由归一化条件
\[
-1 = u_{\mu}u^{\mu} = -f(u^{t})^{2} + r^{2}(u^{\phi})^{2} = (u^{t})^{2}\left(-f + r^{2}\Omega^{2}\right)
\]
\[
u^{t} = \dv{t}{\tau} = \left(f - \frac{m}{r}\right)^{-1/2} = \left(1 - \frac{3m}{r}\right)^{-1/2}
\]

当地静止观察者的正交归一标架中，$u^{\hat t} = f^{1/2}u^{t}$、$u^{\hat\phi} = ru^{\phi}$，测得的粒子速率为
\[
v = \frac{u^{\hat\phi}}{u^{\hat t}} = \frac{r\Omega}{\sqrt{f}} = \sqrt{\frac{m/r}{1 - 2m/r}} = \sqrt{\frac{m}{r - 2m}}
\]
类时条件 $v < 1$ 等价于 $m < r - 2m$，所以允许类时圆轨道的半径范围为
\[
r > 3m
\]


(d) （4分） 上述两种运动都有 $r = \text{Const}$，为什么一种加速度计有读数，另一种为零？用径向四加速度的具体表达式解释，并说明  $\Omega$ 与局部测得的速率为何不是同一个物理量。

加速度计读数由四加速度 $a^{\mu} = \dd u^{\mu}/\dd\tau + \Gamma^{\mu}{}_{\nu\lambda}u^{\nu}u^{\lambda}$ 决定，联络项起关键作用。径向四加速度的具体比较
\[
a^{r}_{\rm fixed} = \Gamma^{r}{}_{tt}(u^{t})^{2} = \frac{m}{r^{2}} \neq 0
\]
\[
a^{r}_{\rm moving} = \Gamma^{r}{}_{tt}(u^{t})^{2} + \Gamma^{r}{}_{\phi\phi}(u^{\phi})^{2}
= \frac{mf}{r^{2}}(u^{t})^{2} - fr(u^{\phi})^{2} = 0
\]
悬停者没有角向运动，只有第一项，必须由火箭提供非零固有加速度；圆轨道粒子多了第二项，恰好与第一项抵消。所以圆轨道是自由落体，加速度计读数为零，粒子走测地线。

$\Omega$ 与局部测得的速率为何不是同一个物理量的原因是 $\Omega = \dd\phi/\dd t$ 是坐标角速度，其分子分母都是坐标量，$t$ 还是无穷远静止观测者的时间，它不是任何当地观测者的读数。当地速率
\[
v = \frac{r\,\dd\phi}{\sqrt{f}\,\dd t} = \frac{r\,\dd\phi}{\dd\tau_{\rm static}} = \frac{r\Omega}{\sqrt{f}}
\]
则是当地静止观测者用自己的固有时和正交归一尺测得的标架分量，是实际的仪器读数。



### 选做 会振荡的度规分量，一定能被探测到吗？

在闵可夫斯基背景上令  $C = \cos[\omega(t - z)]$， $0 < \epsilon \ll 1$、 $\omega > 0$。比较以下两组线性微扰，未列出的分量均为零：

$$
\mathbf{A}:\quad h_{00}=h_{z z}=2\epsilon C,\qquad h_{0z}=h_{z0}=-2\epsilon C;
$$

$$
\mathbf{B}:\quad h_{x x}=\epsilon C,\qquad h_{y y}=-\epsilon C.
$$

以下均只保留  $\epsilon$ 的一阶；可直接使用讲义中的线性化曲率和规范变换公式。

(a) （2分） 分别检验 Lorenz 条件  $\partial^{\nu}\bar{h}_{\mu\nu}=0$ 和真空波动方程  $\Box\bar{h}_{\mu\nu}=0$

先算迹
\[
\text{A}:  h = \eta^{\mu\nu}h_{\mu\nu} = -2\epsilon C + 2\epsilon C = 0 \\
\text{B}:  h = \epsilon C - \epsilon C = 0
\]
两组都迹零，故 $\bar{h}_{\mu\nu} = h_{\mu\nu}$

记 $\theta_{w} = \omega(t - z)$，$\partial_{t}C = -\omega\sin\theta_{w}$，$\partial_{z}C = \omega\sin\theta_{w}$，验证 Lorenz 条件
\[
\text{A}: \partial^{\nu}h_{0\nu} = -\partial_{t}h_{00} + \partial_{z}h_{0z} = 2\epsilon\omega\sin\theta_{w} - 2\epsilon\omega\sin\theta_{w} = 0
\]
\[
\partial^{\nu}h_{z\nu} = -\partial_{t}h_{z0} + \partial_{z}h_{zz} = -2\epsilon\omega\sin\theta_{w} + 2\epsilon\omega\sin\theta_{w} = 0 
\]
\[
\text{B}: \partial^{\nu}h_{x\nu} = \partial_{x}h_{xx} = 0, \quad \partial^{\nu}h_{y\nu} = \partial_{y}h_{yy} = 0
\]
两组都满足 Lorenz 条件。波动方程：两组的所有分量都正比于 $C = \cos[\omega(t-z)]$，而

\[
\Box C = (-\partial_{t}^{2} + \partial_{z}^{2})C = \omega^{2}C - \omega^{2}C = 0,
\]
所以两组都满足 $\Box\bar{h}_{\mu\nu} = 0$



(b) （4分） 计算两者的潮汐矩阵  $\pmb{\varepsilon}_{ij} = R_{i0j0}^{(1)}$，判断哪一组能产生真实的潮汐效应。

线性化 Riemann 张量为
\[
R^{(1)}_{\alpha\beta\gamma\delta} = \frac{1}{2}\left(\partial_{\gamma}\partial_{\beta}h_{\alpha\delta} - \partial_{\delta}\partial_{\beta}h_{\alpha\gamma} - \partial_{\gamma}\partial_{\alpha}h_{\beta\delta} + \partial_{\delta}\partial_{\alpha}h_{\beta\gamma}\right)
\]
潮汐矩阵
\[
\varepsilon_{ij} = R^{(1)}_{i0j0} = \frac{1}{2}\left(\partial_{j}\partial_{0}h_{i0} - \partial_{0}^{2}h_{ij} - \partial_{j}\partial_{i}h_{00} + \partial_{0}\partial_{i}h_{0j}\right)
\]

A 组：分量只涉及 $0, z$ 指标，唯一可能非零的是
\[
\varepsilon^{A}_{zz} = R_{z0z0} = \frac{1}{2}\left(\partial_{z}\partial_{0}h_{z0} - \partial_{0}^{2}h_{zz} - \partial_{z}^{2}h_{00} + \partial_{0}\partial_{z}h_{0z}\right) = -\epsilon(\partial_{t} + \partial_{z})^{2}C = 0
\]
因为 $C$ 只依赖 $t - z$，$(\partial_{t} + \partial_{z})C = 0$。故 $\varepsilon^{A}_{ij} = 0$，A 没有真实潮汐效应。

B 组：$h_{0\mu} = 0$，于是 $\varepsilon_{ij} = -\frac{1}{2}\ddot{h}_{ij}$
\[
\varepsilon^{B}_{ij} = \frac{\epsilon\omega^{2}}{2}\,C \begin{pmatrix}
1 & 0 & 0 \\
0 & -1 & 0 \\
0 & 0 & 0
\end{pmatrix}
\]
B 有真实潮汐效应。



(c) （2分） 对其中可消去的一组，给出一个具体  $\xi^{\mu}$，使  $x^{\prime\mu} = x^{\mu} + \xi^{\mu}$ 后  $h_{\mu\nu}^{\prime} = 0$；核对符号。

可消去的是 A 组。取
\[
\xi_{0} = +\frac{\epsilon}{\omega}\sin\theta_{w}, \quad \xi_{z} = -\frac{\epsilon}{\omega}\sin\theta_{w}
\]
规范变换 $x'^{\mu} = x^{\mu} + \xi^{\mu}$ 下 $h'_{\mu\nu} = h_{\mu\nu} - \partial_{\mu}\xi_{\nu} - \partial_{\nu}\xi_{\mu}$，逐项核对符号
\[
2\partial_{0}\xi_{0} = 2\cdot\frac{\epsilon}{\omega}\cdot\omega C = 2\epsilon C = h_{00}, \quad
2\partial_{z}\xi_{z} = 2\cdot\left(-\frac{\epsilon}{\omega}\right)(-\omega C) = 2\epsilon C = h_{zz}
\]
\[
\partial_{0}\xi_{z} + \partial_{z}\xi_{0} = \left(-\frac{\epsilon}{\omega}\right)(\omega C) + \frac{\epsilon}{\omega}(-\omega C) = -2\epsilon C = h_{0z}
\]
所以 $h'_{\mu\nu} = h_{\mu\nu} - h_{\mu\nu} = 0$，A 组被规范变换完全消去。



(d) （2分） 对 B，取在零阶背景中静止、位于 $z=0$ 的参考自由粒子。在其平行移动正交标架中，另三个自由粒子于时刻  $t_{0}$ 分别沿 $x, y, z$ 方向相隔 $L$，且瞬时相对速度为零。求该瞬间的相对加速度，设  $L \omega \ll 1$。

参考粒子的平行移动正交标架在零阶就是笛卡尔标架，测地偏离方程给出
\[
\frac{D^{2}\xi^{\hat i}}{\dd\tau^{2}} \approx -R^{\hat i}{}_{\hat0\hat j\hat0}\,\xi^{\hat j} = -\varepsilon_{ij}\xi^{j}
\]
$L\omega \ll 1$ 保证相距 $L$ 的粒子处场的相位差可忽略，可在同一点 $z = 0$、$t = t_{0}$ 取值，该瞬时相对速度为零，故没有一阶的运动学修正。代入潮汐矩阵，三个粒子的相对加速度为
\[
\ddot{\xi}^{x}\big|_{t_{0}} = -\frac{\epsilon\omega^{2}L}{2}\cos(\omega t_{0})
\]
\[
\ddot{\xi}^{y}\big|_{t_{0}} = +\frac{\epsilon\omega^{2}L}{2}\cos(\omega t_{0})
\]
\[
\ddot{\xi}^{z}\big|_{t_{0}} = 0
\]



## 第二次作业

### 约定与要求

>  除第 5 题另作说明外，取 $c=1$、保留 $G$，号差为 $(-,+,+,+)$；$m=GM$ 表示几何质量长度。可引用讲义已证明的通式，但须给出本题的计算与物理解释。数值题须提交程序、标有坐标与单位的图和误差检查。第 4 题后半部分与第 5 题为选做。

### Lane–Emden 方程：中心展开与数值核验

考虑牛顿多方模型 $P = K\rho_0^{1+1/n}$，其中 $\rho_0$ 是静质量密度，$K>0$。可直接使用
\[
\rho_0 = \rho_{0c}\theta^n,\quad r = \alpha\xi,\quad
\alpha^2 = \frac{(n+1)K}{4\pi G}\rho_{0c}^{1/n-1},\quad
\frac{1}{\xi^2}\frac{\mathrm{d}}{\mathrm{d}\xi}\left(\xi^2\theta'\right) = -\theta^n,
\]
以及正则中心条件 $\theta(0)=1$、$\theta'(0)=0$。$\xi_1$ 表示第一个正零点，$\omega_n = -\xi_1^2\theta'(\xi_1)$。无需重推无量纲化。

(a) (3分) 求中心展开 $\theta(\xi)$ 至 $\xi^4$ 项及 $\theta'(\xi)$ 至 $\xi^3$ 项，说明如何在小的 $\xi_0>0$ 处设置数值初值。

我们假设在中心附近 $\theta$ 可以展开为
\[
\theta (\xi) = 1 + c_{2} \xi^{2} + c_{3} \xi^{3} + c_{4} \xi^{4}
\]

\[
\theta'(\xi) = 2 c_{2} \xi + 3 c_{3} \xi^{2} + 4 c_{4} \xi^{3}
\]

所以 LE 方程的左侧可以化为
\[
\frac{1}{\xi^2}\frac{\mathrm{d}}{\mathrm{d}\xi}\left(\xi^2\theta'\right) = 6 c_{2} + 12 c_{3} \xi + 20 c_{4} \xi^{2}
\]
比较 $n$ 次方的近似形式
\[
\theta(\xi)^n
=1+n c_2\xi^2+n c_3\xi^3
+\left(n c_4+\frac{n(n-1)}{2}c_2^2\right)\xi^4
+O(\xi^5)
\]
得到 $c_{2} = -1/6,\ c_{3} = 0$，再在 $\xi^{2}$ 阶比较（$\xi^{4}$ 阶项由 $c_{6}$ 平衡，不决定 $c_{4}$），得到
\[
20 c_{4} = - n c_{2}
\]

\[
c_{4} = \frac{n}{120}
\]

所以在 $0$ 附近的展开为
\[
\theta (\xi) = 1 - \frac{1}{6} \xi^{2} + \frac{n}{120} \xi^{4}
\]

\[
\theta'(\xi) = - \frac{1}{3} \xi + \frac{n}{30} \xi^{3}
\]

在小的 $\xi_0>0$ 处，对于 $n$ 阶 LE 方程，我们根据上式设置数值初值为 $\theta(\xi_{0}), \theta'(\xi_{0})$ 即可。



(b) (2分) 由 $R=\alpha\xi_1$、$M=4\pi\alpha^3\rho_{0c}\omega_n$ 求平均密度与中心密度之比。用 $n=1$ 的解析解 $\theta=\sin\xi/\xi$ 核验 $\xi_1$、$\omega_1$ 及该密度比，作为程序的对照。

平均密度为
\[
\bar{\rho} = \frac{M}{\frac{4\pi}{3}R^{3}} = \frac{3M}{4\pi R^{3}}
= 3\rho_{0c}\frac{\omega_{n}}{\xi_{1}^{3}},
\]
所以平均密度与中心密度之比为
\[
\frac{\bar{\rho}}{\rho_{0c}} = \frac{3\omega_{n}}{\xi_{1}^{3}} .
\]
对于 $n= 1$ 的情形，由该解析解可以得到
\[
\xi_{1} = \pi, \quad \omega_{1} = -\xi_1^2\theta'(\xi_1) = - \pi^{2} \cdot (- \frac{1}{\pi}) = \pi
\]
此时密度比为
\[
\frac{\bar{\rho}}{\rho_{0c}} = \frac{3\omega_{1}}{\xi_{1}^{3}} = \frac{3}{\pi^{2}} \approx 0.3040
\]



(c) (5分) 独立积分 $n=3/2$ 的方程，画出 $\theta(\xi)$ 和 $\rho_0/\rho_{0c}$，报告 $\xi_1$、$\omega_{3/2}$ 及平均密度比。改变起始半径，并将步长减半或收紧误差容限，列表检查端点结果至少达到 $10^{-4}$ 的相对稳定性。说明零点定位方法；不得将讲义表中的数值当作边界条件，也不要把负的 $\theta$ 直接取 $3/2$ 次幂。

程序见同目录下的 `lane_emden.py`

把 Lane–Emden 方程写成一阶系统
\[
\theta' = u,\quad u' = -\theta^{n} - \frac{2}{\xi}u
\]
从小的 $\xi_0>0$ 出发，初值完全由 (a) 的中心展开 $\theta(\xi_0)$、$\theta'(\xi_0)$ 给出。采用的零点定位方法是利用 $\theta$ 的正负反转得知中间有一个零点，然后再利用 DOP853 中的插值方法得到零点的精确位置。取 $\xi_0 = 10^{-7}$、rtol $=10^{-11}$ 数值解得
\[
\xi_1 = 3.6537537362,\quad \omega_{3/2} = 2.7140551201,\quad
\frac{\bar\rho}{\rho_{0c}} = \frac{3\omega_{3/2}}{\xi_1^{3}} = 0.1669252752
\]
端点稳定性列表如下（$\Delta$ 为相对 $\xi_0=10^{-7}$、rtol $=10^{-11}$ 一行的偏差）

| $\xi_0$ | rtol | $\xi_1$ | $\omega_{3/2}$ | $\bar\rho/\rho_{0c}$ | $\Delta\xi_1/\xi_1$ | $\Delta\omega/\omega$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $10^{-3}$ | $10^{-7}$ | 3.653753712085 | 2.714055116030 | 0.166925278253 | $6.60\times10^{-9}$ | $1.51\times10^{-9}$ |
| $10^{-3}$ | $10^{-9}$ | 3.653753735698 | 2.714055119718 | 0.166925275243 | $1.41\times10^{-10}$ | $1.48\times10^{-10}$ |
| $10^{-3}$ | $10^{-11}$ | 3.653753736213 | 2.714055120087 | 0.166925275195 | $2.33\times10^{-13}$ | $1.23\times10^{-11}$ |
| $10^{-5}$ | $10^{-7}$ | 3.653753713708 | 2.714055161259 | 0.166925280812 | $6.16\times10^{-9}$ | $1.52\times10^{-8}$ |
| $10^{-5}$ | $10^{-9}$ | 3.653753735746 | 2.714055121088 | 0.166925275321 | $1.28\times10^{-10}$ | $3.57\times10^{-10}$ |
| $10^{-5}$ | $10^{-11}$ | 3.653753736212 | 2.714055120153 | 0.166925275199 | $5.42\times10^{-14}$ | $1.21\times10^{-11}$ |
| $10^{-7}$ | $10^{-7}$ | 3.653753710627 | 2.714055207521 | 0.166925284080 | $7.00\times10^{-9}$ | $3.22\times10^{-8}$ |
| $10^{-7}$ | $10^{-9}$ | 3.653753735482 | 2.714055123590 | 0.166925275511 | $2.00\times10^{-10}$ | $1.28\times10^{-9}$ |
| $10^{-7}$ | $10^{-11}$ | 3.653753736212 | 2.714055120120 | 0.166925275197 | $0$ | $0$ |

最大相对偏差为 $5.3\times10^{-8}$，远小于题目要求的 $10^{-4}$；收紧容限时 $\xi_1$ 稳定到 $10^{-12}$，$\xi_1$ 与 $\omega$ 的端点结果都是收敛的。

计算结果画在下图

![图 1　$n=3/2$ 的 Lane–Emden 解 $\theta(\xi)$ 与静质量密度分布 $\rho_0/\rho_{0c}=\theta^{3/2}$](./Gravitational%20Wave%20Astronomy%20Homework.assets/lane-emden-profiles.png)



### 各向同性坐标覆盖什么区域？

可直接引用 Schwarzschild 度规的各向同性形式与面积半径关系
\[
\mathrm{d}s^2 = -\left(\frac{1-m/(2\bar r)}{1+m/(2\bar r)}\right)^2\mathrm{d}t^2
+ \left(1+\frac{m}{2\bar r}\right)^4\left(\mathrm{d}\bar r^2 + \bar r^2\mathrm{d}\Omega^2\right),\quad
r = \bar r\left(1+\frac{m}{2\bar r}\right)^2
\]
其中 $m>0$、$\bar r>0$，$\mathrm{d}\Omega^2 = \mathrm{d}\vartheta^2 + \sin^2\vartheta\,\mathrm{d}\phi^2$

(a) (4分) 求给定 $r>2m$ 对应的两个正根 $\bar r_\pm$ 及其乘积，并求 $r(\bar r)$ 的最小值。两支是否分别对应黑洞外部和内部？说明该表达式为何不能直接覆盖 $r<2m$。
由面积半径关系 $r = \bar r\left(1 + \frac{m}{2\bar r}\right)^2$，两边乘以 $\bar r$ 得到关于 $\bar r > 0$ 的二次方程
\[
\bar{r}^{2} + (m - r)\bar{r} + \frac{m^{2}}{4} = 0,
\]
两个正根及其乘积为
\[
\bar r_{\pm} = \frac{r - m \pm \sqrt{r (r - 2m)}}{2}, \quad \bar r_{+} \bar r_{-} = \frac{m^{2}}{4}
\]
$r (\bar r)$ 的最小值出现在
\[
\dv{r}{\bar r} = \left(1 + \frac{m}{2 \bar{r}}\right)^{2}
- \frac{m}{\bar r}\left(1 + \frac{m}{2 \bar{r}}\right)
= \left(1 + \frac{m}{2 \bar{r}}\right)\left(1 - \frac{m}{2 \bar{r}}\right) = 0
\]
处，也就是
\[
\bar r = \frac{m}{2} \Rightarrow r_{\rm min} = 2m
\]
所以对于所有正的 $\bar r$，只要 $\bar r \neq \frac{m}{2}$，就有 $r > 2m$ 成立，这个表达式只对应黑洞外部。两支并不分别对应黑洞外部与内部：$\bar r_+ \in (m/2, \infty)$ 与 $\bar r_- \in (0, m/2)$ 各自都给出 $r > 2m$，它们其实分别是从 $\bar r \to \infty$ 与 $\bar r \to 0$ 两个渐近区看到的同一个外区。



(b) (3分) 令 $q=m/\bar r$，把 $g_{tt}$ 和空间共形因子展开至 $q^2$，注明余项阶次。由球面大圆周长核对 $r$ 的几何意义，并解释空间线元“各向同性”是否足以说明空间平直。
\[
g_{tt} = -\left(\frac{1-m/(2\bar r)}{1+m/(2\bar r)}\right)^2  =- \left(\frac{1 - \frac{q}{2}}{1 + \frac{q}{2}}\right)^{2} \approx -1 + 2q - 2 q^{2} + O (q^{3})
\]
“空间共形因子”展开就是
\[
\left(1+\frac{m}{2\bar r}\right)^4 = \left(1+\frac{q}{2}\right)^4 \approx 1 + 2q + \frac{3}{2}q^{2} + O(q^{3})
\]

在固定 $t$ 和 $\bar{r}$ 的时候，这里的球面大圆周长就是有关
\[
\dd{\sigma}^{2} = \left(1 + \frac{m}{2 \bar{r}}\right)^{4} \bar{r}^{2} \dd{\Omega}^{2} = r^{2} \dd{\Omega}^{2}
\]
对应着大圆周长 $2 \pi r$，所以这里的 $r$ 代表了几何量。这个度规的空间部分和平直时空是共形的，但是这并不足以说明空间平直：各向同性形式只说明空间度规与欧氏度规共形等价，没有办法同时把整个时空在非局域的意义下变换成 Minkowski 度规。




(c) (3分) 在外支 $\bar r>m/2$ 求径向光线的坐标速率 $|\mathrm{d}\bar r/\mathrm{d}t|$，展开至 $q^2$。用当地静止观察者的钟尺求测得的光速，解释接近 $\bar r=m/2$ 时坐标速率趋零的含义。

在外支上的径向光线满足
\[
0 = -\left(\frac{1-m/(2\bar r)}{1+m/(2\bar r)}\right)^2\mathrm{d}t^2
+ \left(1+\frac{m}{2\bar r}\right)^4 \mathrm{d}\bar r^2
\]
所以径向坐标速率为
\[
\left|\dv{\bar{r}}{t} \right| = \frac{\left|1 - \frac{m}{2 \bar{r}}\right|}{(1 + \frac{m}{2 \bar{r}})^{3}} \approx 1 - 2q + \frac{9}{4} q^{2} + O (q^{3}) \quad (q < 1)
\]
在当地静止观测者的参考系中，$\dd{\tau} = \left|\frac{1 - \frac{q}{2}}{1 + \frac{q}{2}} \right| \dd{t}$ ，光速测出来是 
\[
c_{\rm LIF} = \frac{(1 + \frac{q}{2})^{2} \left|\dv{\bar r}{t}\right|}{\left|\frac{1 - \frac{q}{2}}{1 + \frac{q}{2}} \right|}
= \frac{(1 + \frac{q}{2})^{2}}{\left|\frac{1 - \frac{q}{2}}{1 + \frac{q}{2}} \right|} \cdot \frac{\left|1 - \frac{q}{2}\right|}{(1 + \frac{q}{2})^{3}} = 1
\]


在接近 $\bar r = m/2$ 时坐标速率趋零的含义是：这里 $g_{tt} \to 0$、$g_{\bar r\bar r} \to \infty$，出现的是视界处的坐标奇性而非物理奇性。



### 引力红移与运动发射者

在 Schwarzschild 外部令
\[
f(r) = 1-\frac{2m}{r},\qquad
\mathrm{d}s^2 = -f\,\mathrm{d}t^2 + f^{-1}\mathrm{d}r^2 + r^2\mathrm{d}\Omega^2.
\]
光子的守恒能量为 $\mathcal{E}=-p_t>0$，观察者 $u^\mu$ 测得的能量为 $E(u)=-p_\mu u^\mu=h_{\mathrm{P}}\nu$，$h_{\mathrm{P}}$ 为普朗克常数。接收者均在无穷远静止。可引用静态发射者在 $r_e>2m$ 处的频率比
\[
\frac{\nu_\infty}{\nu_{\mathrm{em}}} = \sqrt{f(r_e)},\quad
z \equiv \frac{\lambda_\infty-\lambda_{\mathrm{em}}}{\lambda_{\mathrm{em}}} = \frac{\nu_{\mathrm{em}}}{\nu_\infty}-1
\]

(a) (4分) 把地球、太阳和下表的中子星视为孤立、静态球对称天体，计算静止表面原子的精确红移 $z$ 与弱场近似 $GM/(Rc^2)$。对中子星给出弱场近似的相对误差，分母取精确值。

| 天体 | 质量 $M$ | 面积半径 $R$ |
|:---:|:---:|:---:|
| 地球 | $5.9722\times10^{24}\,\mathrm{kg}\approx 3.0034\times 10^{-6} M_{\odot}$ | $6.371\times10^{6}\,\mathrm{m}$ |
| 太阳 | $1 M_\odot$ | $6.957\times10^{8}\,\mathrm{m}$ |
| 中子星 | $1.4M_\odot$ | $12\,\mathrm{km}$ |

数值计算取
\[
G = 6.67430\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}},\quad
c = 2.99792458\times10^{8}\,\mathrm{m\,s^{-1}}
\]
\[
M_\odot = 1.98847\times10^{30}\,\mathrm{kg}
\]

对于质量为 $M$ 的球对称天体，在表面处的径向光子满足
\[
0 = - f \dd{t}^{2} + f^{-1} \dd{r}^{2}
\]
径向出射光子满足 $\dd r/\dd t = f$。取 $p_t = -k$（$k$ 即无穷远处测得的能量），则
\[
p^{\mu} = \left(\frac{k}{f},\ k,\ 0,\ 0\right), \quad
p_{\mu} = \left(-k,\ \frac{k}{f},\ 0,\ 0\right)
\]
表面处的静止观察者 $u^{\mu} = (f^{-1/2}, 0, 0, 0)$ 测得的频率为
\[
\nu = -p_{\mu}u^{\mu} = \frac{k}{\sqrt{f}} = \frac{\nu_{\infty}}{\sqrt{1 - \frac{2m}{R}}}
\]
所以红移为
\[
z = \frac{\nu_{\rm em}}{\nu_\infty} - 1 = \frac{1}{\sqrt{1 - \frac{2m}{R}}} - 1 
\]
经过代入数据以及计算，得到对于这三种星体的红移以及弱场近似分别为
\[
z_{\rm E} \approx 6.961311318\times 10^{-10} \\
z_{\odot} \approx 2.122573512\times 10^{-6} \\
z_{\rm NS} \approx 0.2351858005
\]

\[
\frac{G M_{\rm E}}{R_{\rm E} c^{2}} \approx 6.961311311\times 10^{-10} \\
\frac{G M_{\odot}}{R_{\odot} c^{2}} \approx 2.122566754\times 10^{-6} \\
\frac{G M_{\rm NS}}{R_{\rm NS} c^{2}} \approx 0.1722781306
\]

中子星弱场近似的相对误差为
\[
\frac{z_{\rm NS} - GM_{\rm NS}/(R_{\rm NS}c^{2})}{z_{\rm NS}}
\approx \frac{0.2351858005 - 0.1722781306}{0.2351858005} \approx 26.7481\%,
\]



(b) (6分) 在发射事件处，原子相对当地静止标架以速率 $0\le\beta<1$ 向内运动，发射一个向外传播的径向光子。可写为
\[
e_{\hat 0} = f^{-1/2}\partial_t,\quad
e_{\hat r} = f^{1/2}\partial_r,\quad
u = \gamma\left(e_{\hat 0}-\beta e_{\hat r}\right),\quad
p = E_{\mathrm{stat}}\left(e_{\hat 0}+e_{\hat r}\right)
\]
其中 $\gamma=(1-\beta^2)^{-1/2}$。用内积求 $\nu_\infty/\nu_{\mathrm{em}}$，并区分原子共动系中的 $h_{\mathrm{P}}\nu_{\mathrm{em}}$、当地静止者测得的 $E_{\mathrm{stat}}$ 和守恒量 $\mathcal{E}$。忽略发射反冲及原子对几何的影响。

在发射事件处用局部静止标架 $\{e_{\hat 0}, e_{\hat r}\}$，光子沿 $+r$ 方向传播，故 $p = E_{\rm stat}(e_{\hat 0} + e_{\hat r})$。由 $e_{\hat 0}\cdot e_{\hat 0} = -1$、$e_{\hat r}\cdot e_{\hat r} = 1$、$e_{\hat 0}\cdot e_{\hat r} = 0$ 可得
\[
p\cdot e_{\hat 0} = -E_{\rm stat}, \quad p\cdot e_{\hat r} = E_{\rm stat}
\]
原子共动系中测得的频率为
\[
h_{\rm P}\nu_{\rm em} = -p\cdot u = -E_{\rm stat}\,\gamma\left(e_{\hat 0} - \beta e_{\hat r}\right)\cdot\left(e_{\hat 0} + e_{\hat r}\right)
= E_{\rm stat}\,\gamma(1 + \beta),
\]
即
\[
E_{\rm stat} = \frac{h_{\rm P}\nu_{\rm em}}{\gamma(1+\beta)} = \gamma(1-\beta)\,h_{\rm P}\nu_{\rm em}
\]
另一方面，$p_t$ 沿测地线守恒。在发射处 $p_t = g_{tt}p^t = -f\,E_{\rm stat}/\sqrt{f} = -E_{\rm stat}\sqrt{f}$，所以
\[
\mathcal{E} = h_{\rm P}\nu_\infty = E_{\rm stat}\sqrt{f(r_0)} = \sqrt{f(r_0)}\,\gamma(1-\beta)\,h_{\rm P}\nu_{\rm em}
\]
因此
\[
\frac{\nu_{\infty}}{\nu_{\rm em}} = \sqrt{f(r_0)}\,\gamma(1-\beta),
\quad f(r_0) = 1 - \frac{2m}{r_0}
\]
三个量的含义不同：$h_{\rm P}\nu_{\rm em}$ 是原子共动系中的能量；$E_{\rm stat} = \gamma(1-\beta)h_{\rm P}\nu_{\rm em}$ 是当地静止观察者测得的能量；$\mathcal{E} = \sqrt{f(r_0)}\,E_{\rm stat}$ 是沿光子世界线守恒、等于无穷远处能量的 Killing 能量。




(c) (6分) 原子改为从无穷远静止、径向自由下落。由 $u_t$ 守恒和 $u_\mu u^\mu=-1$ 求 $u^t$、$u^r$，以及当地静止者测得的 $\beta$。代入上一问，求在 $r_e$ 发射的向外径向光子的频率比。

\[
g_{tt} (u^{t})^{2} + g_{rr} (u^{r})^{2} = -1 \Rightarrow -f (u^{t})^{2} + \frac{(u^{r})^{2}}{f} = -1
\]
能量守恒意味着
\[
- f u^{t} = u_{t} = -1
\]
所以
\[
u^{t} = \frac{1}{f}, \quad u^{r} = - \sqrt{1 - f}
\]
当地静止观测者测得的 $\beta$ 为
\[
\beta = -\frac{u^{r}}{u^{t}} \cdot \frac{1}{f} = \sqrt{1 - f}
\]
这里 $\gamma = (1-\beta^{2})^{-1/2} = f^{-1/2}$。把 $\beta = \sqrt{1-f(r_e)}$ 代入上一问的结果
\[
\frac{\nu_{\infty}}{\nu_{\rm em}} = \sqrt{f(r_{e})}\,\gamma(1-\beta)
= \sqrt{f(r_e)}\cdot\frac{1}{\sqrt{f(r_e)}}\left(1-\sqrt{1-f(r_e)}\right)
= 1 - \sqrt{1 - f(r_{e})}
\]
其中 $f(r_{e}) = 1 - \frac{2m}{r_{e}}$。



(d) (4分) 在 $r_e=8m$ 比较静态原子与上述自由下落原子的频率比和红移。再以黑洞外部为背景，在 $r_e\to2m^+$ 时比较两种频率比随 $f(r_e)$ 趋零的阶次，解释运动为何会改变红移。这里的静态情形取自一族 $r_e>2m$ 的悬停者，并不假定视界上存在静止观察者。

在 $r_{e} = 8m$ 处 $f(r_e) = 1 - 2m/r_e = 3/4$。静止原子的频率比为
\[
\frac{\nu_{\infty}}{\nu_{\rm em}} = \sqrt{f (r_{e})} = \frac{\sqrt{3}}{2}
\]
红移为
\[
z_{\rm stat} = \frac{\nu_{\mathrm{em}}}{\nu_\infty}-1 = \frac{2 \sqrt{3}}{3} - 1
\]
自由下落的原子在该处 $\beta = \sqrt{1-f} = 1/2$，频率比为
\[
\frac{\nu_{\infty}}{\nu_{\rm em}} = 1 - \sqrt{1 - f(r_{e})} = 1 - \beta = \frac{1}{2}
\]
红移为
\[
z_{\rm fall} = \frac{\nu_{\mathrm{em}}}{\nu_\infty}-1 = 1
\]
以黑洞外部为背景，在 $r_e\to2m^+$（$f(r_e)\to0^+$）时两种频率比都趋零，但阶次不同：
\[
\left. \frac{\nu_{\infty}}{\nu_{\rm em}} \right|_{\rm stat} = \sqrt{f (r_{e})} \sim f(r_{e})^{1/2}
\]
\[
\left. \frac{\nu_{\infty}}{\nu_{\rm em}} \right|_{\rm fall}
= \frac{f(r_{e})}{1 + \sqrt{1 - f(r_{e})}} \sim \frac{f(r_{e})}{2} + \frac{f(r_{e})^{2}}{8} + \cdots \sim f(r_{e})
\]
运动之所以会改变红移是因为自由下落的原子相对当地静止标架以 $\beta$ 向内运动，向外发射的光子在这一步已经多了一个 Doppler 红移因子 $\gamma(1-\beta) = \sqrt{(1-\beta)/(1+\beta)}$，它会与引力红移因子 $\sqrt{f}$ 相乘。



### Penrose 过程：负能状态与分裂约束

考虑 Kerr 黑洞，$\chi = J/(GM^2)=0.8$、$m=GM$。在赤道面 $r=1.8m$ 处，已知零角动量观察者（ZAMO）的参数
\[
\alpha = 0.2469563,\quad m\omega = 0.1936108,\quad
\varpi/m = 2.1426878,\quad m\Omega_H = 0.25
\]
其中 $\alpha$ 为 lapse，$\omega$ 为拖曳角速度，$\varpi=\sqrt{g_{\phi\phi}}$。此处位于外视界 $r_+=1.6m$ 与赤道静止极限面 $r=2m$ 之间。可使用
\[
E = -p_t = \alpha E_{\mathrm{loc}}+\omega L,\qquad
L = p_\phi = \varpi p_{\hat\phi},\qquad
E-\Omega_H L \ge 0.
\]
最后一式仅是未来因果粒子穿过未来事件视界的必要条件。带帽分量及 $E_{\mathrm{loc}}$ 均由 ZAMO 测量，$E$ 为 Killing 能量。

(a) (4分) 某有质量粒子的局部三速度有以下候选值：

| | $v_{\hat r}$ | $v_{\hat\vartheta}$ | $v_{\hat\phi}$ |
|:---:|:---:|:---:|:---:|
| A | $-0.2$ | $0$ | $-0.8$ |
| B | $-0.2$ | $0$ | $-0.5$ |
| C | $-0.7$ | $0$ | $-0.8$ |

判断哪些候选值能代表有质量粒子，哪些具有负 $E$；写出此处负能所需的方位速度条件。解释负 $E$ 为何不表示当地仪器测得负能量。

对于此 Kerr 黑洞而言，在目前参数定义下的度规可以写作
\[
\dd{s}^{2}=-\alpha^{2}\dd{t}^{2}+\frac{\rho^{2}}{\Delta} \dd{r}^{2}+ \rho^{2}\dd{\theta}^{2}+\varpi^{2}(\dd{\varphi} - \omega \dd{t} )^{2}
\]

其中
$$
\Delta=r^{2}-2G M r+a^{2},\quad \rho^{2}=r^{2}+a^{2}\cos^{2}\theta,\\
\Sigma^{2}=(r^{2}+a^{2})^{2}-a^{2}\Delta\sin^{2}\theta,\\
\alpha^{2}=\frac{\rho^{2}\Delta}{\Sigma^{2}},\quad \varpi^{2}=\frac{\Sigma^{2}\sin^{2}\theta}{\rho^{2}},\quad \omega =\frac{2G M a r}{\Sigma^{2}}
$$

为了判断这些粒子的能量，我们定义局部正交的一组基（也即常见的ZAMO）为
\[
e_{\hat{0}} = \alpha^{-1} (\partial_{t} + \omega \partial_{\varphi}), \quad e_{\hat{1}} = \frac{\sqrt{\Delta}}{\rho} \partial_{r}, \quad e_{\hat{2}} = \frac{1}{\rho} \partial_{\theta}, \quad e_{\hat{3}} = \frac{1}{\varpi} \partial_{\varphi}
\]
所以在 ZAMO 测出的能量和由 Killing 矢量之间定义的能量的关系是
\[
E = - p_{t} = \alpha E_{\mathrm{\rm loc}}+ \omega \varpi p_{\hat{\varphi}} = \alpha \gamma + \omega \varpi \gamma v_{\hat{\varphi}}
\]
不妨假设粒子均具有单位质量，代入数据得到

|      | $v_{\hat r}$ | $v_{\hat\vartheta}$ | $v_{\hat\phi}$ | $E_{\rm ZAMO}$ |    $E$    |
| :--: | :----------: | :-----------------: | :------------: | :------------: | :-------: |
|  A   |    $-0.2$    |         $0$         |     $-0.8$     |    $1.7678$    | $−0.1501$ |
|  B   |    $-0.2$    |         $0$         |     $-0.5$     |    $1.1868$    | $0.0469$  |
|  C   |    $-0.7$    |         $0$         |     $-0.8$     |   $−2.7735i$   | $0.2355i$ |

从计算结果可以看出粒子 A 和 B 的数据可以表示有质量粒子，B 为正能， A 为负能。负能所需的方位速度条件是
\[
v_{\hat{\varphi}} < - \frac{\alpha}{\omega \varpi}
\]
代入位置以及黑洞的参数，得到对于速度的限制就是
\[
v_{\hat{\varphi}} < -0.5953
\]
负 $E$ 不表示当地仪器测得负能量，在 ergosphere 内 $\xi=\partial_t$ 已经变成类空矢量，$E=-p\cdot\xi$ 不再是任何观察者测得的能量；而对任意未来指向的类时观察者 $u$，$E_{\rm loc} = -p\cdot u > 0$ 恒成立；负 $E$ 只是“相对于 $\partial_t$”定义的量，这也是必须用 ZAMO 来定义当地能量的原因。



(b) (6分) 另有三个拟议的内落粒子方案，粒子静质量均为 $\mu_p>0$，且 $p_{\hat\vartheta}=0$：
\[
(E,L) = (-\mu_p,-3m\mu_p),\quad (-\mu_p,-5m\mu_p),\quad (-\mu_p,-15m\mu_p)
\]
逐一检查视界必要条件、该事件处的未来指向条件 $E_{\mathrm{loc}}>0$，以及质壳条件是否允许实数的内向 $p_{\hat r}$。解释为什么通过这些检查，仍未完成一个可实现的 Penrose 分裂过程的论证。

先在给定事件处把三个条件写成可代入的形式。由题给参数
\[
\alpha = 0.2469563,\quad m\omega = 0.1936108,\quad \frac{\varpi}{m} = 2.1426878,\quad m\Omega_H = 0.25
\]
有 $\omega\varpi = 0.4148475$，于是
\[
E - \Omega_H L = E - (m\Omega_H)\frac{L}{m},\quad
E_{\rm loc} = \frac{E - \omega L}{\alpha},\quad
p_{\hat\varphi} = \frac{L}{\varpi}
\]
质壳条件为
\[
-E_{\rm loc}^{2} + p_{\hat r}^{2} + p_{\hat\varphi}^{2} = -\mu_p^{2}
\ \Longrightarrow\
p_{\hat r}^{2} = E_{\rm loc}^{2} - \frac{L^{2}}{\varpi^{2}} - \mu_p^{2}
\]
逐一代入三个方案，得到

| 方案 | $(E,\,L)$ | $(E-\Omega_H L)/\mu_p$ | $E_{\rm loc}/\mu_p$ | $p_{\hat r}^{2}/\mu_p^{2}$ | 结论 |
|:---:|:---:|:---:|:---:|:---:|:--:|
| (1) | $(-\mu_p,\,-3m\mu_p)$ | $-0.25$ | $-1.6973$ | $<0$ | 视界判据、未来指向、质壳都不满足 |
| (2) | $(-\mu_p,\,-5m\mu_p)$ | $+0.25$ | $-0.1294$ | $<0$ | 只满足视界判据，非未来指向 |
| (3) | $(-\mu_p,\,-15m\mu_p)$ | $+2.75$ | $7.7105$ | $9.4444$ | 三条全部满足，$p_{\hat r} = \pm 3.073\,\mu_p$ |

只有第三个方案三条都通过：$E-\Omega_H L = 2.75\mu_p > 0$、$E_{\rm loc} = 7.71\mu_p > 0$、$p_{\hat r} = -3.073\mu_p$ 为实数且内向，即它确实是该事件处一个允许的、向内运动的负能粒子四动量。

但这些检查只说明“该事件处存在一个具有上述 $(E,L)$ 的单粒子四动量”，并不构成一个可实现的 Penrose 分裂过程的论证，原因是：

1. 这三条都是必要条件而不是充分条件。完整的 Penrose 过程还需要一个母粒子带着自己的 $(E_0, L_0)$ 沿未来指向的类时测地线到达同一事件，并在此分裂。四动量守恒要求
   \[
   E_0 = E_1 + E_2,\qquad L_0 = L_1 + L_2,\qquad p_{0\hat\theta} = p_{1\hat\theta} + p_{2\hat\theta},
   \]
   另一子粒子同样要满足未来指向与质壳条件。题目只给了其中一个子粒子，不知道分裂之后的另一个粒子是不是物理允许的。

2. 即使局部允许，负能子粒子还必须沿测地线真正落入并穿过视界。$E-\Omega_H L\ge0$ 只是穿过视界的必要条件，它在该事件处成立并不意味着轨迹上处处有效势允许。正能子粒子也必须真正逃到无穷远，这同样需要对完整测地线作全局分析。

   

**以下为选做（共 10分）：分裂反冲是否足够大？**

静质量为 $\mu$ 的母粒子从无穷远静止释放，$E_0=\mu$、$L_0=0$，在赤道面运动并到达上述事件，在此分裂为两个相同静质量 $\mu_d$ 的粒子。忽略分裂中的额外辐射。令 $v_*$ 为任一子粒子在母粒子瞬时静止系中的速率；此处时间平移 Killing 矢量 $\xi=\partial_t$ 满足 $\xi^2 = g_{tt} = 1/9$。

(c) (6分) 用局部四动量守恒求子粒子 Killing 能量的允许范围，以及出现负能子粒子所需的 $v_*$ 与 $\mu_d/\mu$ 条件。提示：把 $\xi$ 分解成平行和正交于母粒子四速度的两部分。

设母粒子四速度为 $u_0 = p_0/\mu$。由 $E_0 = -p_0\cdot\xi = \mu$、$L_0 = p_0\cdot\partial_\phi = 0$ 得
\[
\xi\cdot u_0 = -1, \quad u_0^{2} = -1
\]
把 $\xi$ 沿 $u_0$ 分解为平行和正交两部分
\[
\xi = \xi_{\parallel} + \eta,\quad
\xi_{\parallel} = \frac{\xi\cdot u_0}{u_0^{2}}\,u_0 = u_0,\quad
\eta = \xi - u_0
\]
则 $\eta\cdot u_0 = \xi\cdot u_0 - u_0^{2} = 0$，且
\[
\eta^{2} = \xi^{2} - 2\,\xi\cdot u_0 + u_0^{2} = \frac{1}{9} + 2 - 1 = \frac{10}{9}
\]
在母粒子瞬时静止系中，两个子粒子各自静质量为 $\mu_d$、速率为 $v_*$，四动量守恒给出 $p_\pm = \frac{1}{2}p_0 \pm q$，其中 $q\cdot u_0 = 0$，$|q| = \mu_d\gamma_* v_* = \frac{\mu}{2}v_*$，所以子粒子的 Killing 能量为
\[
E_{\pm} = -p_\pm\cdot\xi = -\frac{1}{2}p_0\cdot\xi \mp q\cdot\xi
= \frac{\mu}{2} \mp q\cdot\eta
\]
由 $|q\cdot\eta| \le |q|\,|\eta|$ ，得到 Killing 能量的允许范围是
\[
E_{\pm} \in \left[\,\mu\left(\frac{1}{2} - \frac{\sqrt{10}}{6}v_*\right),\ \mu\left(\frac{1}{2} + \frac{\sqrt{10}}{6}v_*\right)\right]
\]
出现负能子粒子要求下限小于零
\[
\frac{1}{2} - \frac{\sqrt{10}}{6}v_* < 0
\Rightarrow
v_* > \frac{3}{\sqrt{10}} \approx 0.9487
\]
再由质壳关系 $\mu = 2\mu_d\gamma_*$，$v_* > 3/\sqrt{10}$ 等价于 $\gamma_* > \sqrt{10}$，即
\[
\frac{\mu_d}{\mu} = \frac{1}{2\gamma_*} < \frac{1}{2\sqrt{10}} \approx 0.1581
\]
只有在子粒子质量足够小（$\mu_d/\mu \lesssim 0.158$）且其相对速率足够接近光速（$v_* > 0.9487$）时，才可能出现负 Killing 能量的子粒子。



(d) (4分) 判断 $\mu_d=0.2\mu$ 时能否产生负能子粒子。再求 $\mu_d=0$ 极限下另一粒子 Killing 能量的最大局部运动学值，并说明它为何尚不能直接视为逃到无穷远处的可实现能量增益。

当 $\mu_d = 0.2\mu$ 时，由 $\mu = 2\mu_d\gamma_*$ 得 $\gamma_* = 2.5$，于是 $v_* = \sqrt{1 - 1/\gamma_*^{2}} = \sqrt{0.84} \approx 0.9165$，这小于阈值 $3/\sqrt{10} \approx 0.9487$，故
\[
E_{\min} = \mu\left(\frac{1}{2} - \frac{\sqrt{10}}{6}\times 0.9165\right) \approx 0.0170\,\mu > 0
\]
即 $\mu_d = 0.2\mu$ 时不能产生负能子粒子。

当 $\mu_d\to0$ 时 $\gamma_*\to\infty$、$v_*\to1$，另一粒子 Killing 能量的最大局部运动学值为
\[
E_{\max} = \mu\left(\frac{1}{2} + \frac{\sqrt{10}}{6}\right) \approx 1.0270\,\mu
\]
这个数还不能直接看作逃到无穷远的可实现能量增益，原因有

1.  不知道这个粒子是否真的能逃逸，因为这个粒子带有角动量，必须越过有效势的离心势垒。

2.  不知道负能子粒子能否真正穿过视界，还需满足视界处的必要条件 $E_- - \Omega_H L_- \ge 0$；局部允许的负 Killing 能量并不保证这一条，若它不能落入视界，就无法从黑洞提取能量。

    

### TOV 数值模型与状态方程的有效范围

本题单独取 $G=c=1$，长度单位为 km。$\varepsilon$ 表示包括静质量能与内能的总能量密度，$P$ 为压强，$m_\star(r)$ 为包围的几何质量。采用玩具状态方程
\[
P = K\varepsilon^2,\quad K = 140\ \mathrm{km^2},
\]
以及两组中心条件，其给定的 cgs 密度均表示 $\rho_E = \varepsilon_{\mathrm{phys}}/c^2$：
\[
A: \rho_{E,c} = 2.5\times10^{15}\ \mathrm{g\,cm^{-3}},\quad
B: \rho_{E,c} = 2.5\times10^{16}\ \mathrm{g\,cm^{-3}}
\]
注意，$P=K\varepsilon^2$ 与用静质量密度写出的 $P=K\rho_0^2$ 是不同的模型，不可在数值积分中互换。结构方程为
\[
\frac{\mathrm{d}m_\star}{\mathrm{d}r} = 4\pi r^2\varepsilon,\quad
\frac{\mathrm{d}P}{\mathrm{d}r} = -\frac{(\varepsilon+P)(m_\star+4\pi r^3P)}{r(r-2m_\star)}.
\]
可引用讲义的中心展开；从足够小的 $r_0>0$ 出发，寻找第一次 $P(R)=0$ 的表面。记 $\mathcal{M}=m_\star(R)$，物理质量为 $M_{\mathrm{phys}}=c^2\mathcal{M}/G$。可取 $GM_\odot/c^2=1.476670$ km，其余常数见第 3 题。

(a) (4分) 从 SI 或 cgs 单位推导 $\rho_E$ 到 $\varepsilon$ [km$^{-2}$] 的换算，计算两组 $\varepsilon_c$ 和 $P_c$。写出中心初值的正则展开，并说明实际采用的 $r_0$ 与精度。

在几何单位制 $G=c=1$ 中，能量密度以长度倒数平方为单位。物理能量密度为 $\varepsilon_{\rm phys} = \rho_E c^{2}$，即
\[
\varepsilon = \frac{G\varepsilon_{\rm phys}}{c^{4}} = \frac{G}{c^{2}}\,\rho_E ,
\quad \frac{G}{c^{2}} = 7.42616\times10^{-28}\ \mathrm{m\,kg^{-1}}
\]
换成 km 单位
\[
\varepsilon\,[\mathrm{km^{-2}}] = 10^{6}\,\frac{G}{c^{2}}\,\rho_E\,[\mathrm{kg\,m^{-3}}]
= 7.42616\times10^{-19}\,\rho_E\,[\mathrm{g \cdot cm^{-3}}]
\]
于是

| 模型 | $\rho_{E,c}$ [g cm$^{-3}$] | $\varepsilon_c$ [km$^{-2}$] | $P_c = K\varepsilon_c^{2}$ [km$^{-2}$] |
|:---:|:---:|:---:|:---:|
| A | $2.5\times10^{15}$ | $1.856540\times10^{-3}$ | $4.825437\times10^{-4}$ |
| B | $2.5\times10^{16}$ | $1.856540\times10^{-2}$ | $4.825437\times10^{-2}$ |

中心正则展开：$r\to0$ 时 $m_\star = O(r^{3})$，TOV 方程给出
\[
m_\star(r) = \frac{4\pi}{3}\varepsilon_c r^{3} + O(r^{5})
\]
\[
\varepsilon(r) = \varepsilon_c - \frac{\pi(\varepsilon_c+P_c)\left(\dfrac{\varepsilon_c}{3}+P_c\right)}{K\varepsilon_c}\,r^{2} + O(r^{4}),
\quad
P(r) = P_c - 2\pi(\varepsilon_c+P_c)\left(\frac{\varepsilon_c}{3}+P_c\right)r^{2} + O(r^{4})
\]
其中第二式由 $P'$ 的中心展开与 $\dd P/\dd\varepsilon = 2K\varepsilon$ 得到。实际取 $r_0 = 10^{-6}$ km，程序从 $r_0$ 出发用 DOP853 积分，rtol $=10^{-10}$，atol 取 $10^{-16}$（$m_\star$）与 $10^{-22}$（$\varepsilon$）。



(b) (8分) 分别积分两个模型，报告 $R$、$M_{\mathrm{phys}}/M_\odot$ 和紧致度 $\mathcal{M}/R$，并画出 $\varepsilon(r)/\varepsilon_c$、$P(r)/P_c$ 及 $m_\star(r)/\mathcal{M}$。检查内部 $r>2m_\star(r)$ 和压强向外递减，说明表面的插值或事件定位方法。不能仅把最后一个正压网格点当作表面。

程序见同目录下的 `tov.py`。积分变量取 $(m_\star,\varepsilon)$，计算得到

| 模型 | $R$ [km] | $\mathcal{M}$ [km] | $M_{\rm phys}/M_\odot$ | 紧致度 $\mathcal{M}/R$ |
|:---:|:---:|:---:|:---:|:---:|
| A | 10.1024 | 2.2767 | 1.5418 | 0.2254 |
| B | 6.0632 | 1.8760 | 1.2704 | 0.3094 |

表面定位的方法是把 $\varepsilon = 0$ 设为 terminal event（$direction=-1$），积分在第一次穿过零时停止，半径由输出在最后一步内利用 DOP853 的插值给出，再在同一值上取 $\mathcal{M}=m_\star(R)$。

内部检查：两个模型在 $0<r<R$ 内都有 $r-2m_\star>0$，$\dd P/\dd r<0$、$\dd m_\star/\dd r>0$ 在整个内部成立。计算结果见下图

![图 2　两模型的 $\varepsilon(r)/\varepsilon_c$、$P(r)/P_c$ 与 $m_\star(r)/\mathcal{M}$](./Gravitational%20Wave%20Astronomy%20Homework.assets/tov-profiles.png)

三条曲线都在各自的 $R$ 处终止。模型 B 的中心密度高 10 倍，半径更小，引力质量略低。



(c) (4分) 将步长减半或误差容限收紧，列表展示 $R$ 与 $\mathcal{M}$ 的相对变化均小于 $10^{-3}$；另改变 $r_0$ 检查起点影响。对于此状态方程，压强在表面趋零较平缓；可以推导并积分 $\mathrm{d}\varepsilon/\mathrm{d}r$，用 $\varepsilon=0$ 定位表面。

由 $P = K\varepsilon^{2}$ 得 $\dd P/\dd\varepsilon = 2K\varepsilon$。把 TOV 压强方程除以 $2K\varepsilon$，得到直接关于 $\varepsilon$ 的正则方程
\[
\frac{\dd\varepsilon}{\dd r}
= -\frac{\left(1+K\varepsilon\right)\left(m_\star + 4\pi K\varepsilon^{2}r^{3}\right)}{2Kr\left(r-2m_\star\right)}
\]
在表面 $\varepsilon\to0$ 时，分子 $\to\mathcal{M}>0$、分母 $\to 2KR(R-2\mathcal{M})>0$，所以
\[
\left.\frac{\dd\varepsilon}{\dd r}\right|_{R} = -\frac{\mathcal{M}}{2KR(R-2\mathcal{M})}
\approx \begin{cases}
-1.45\times10^{-4}\ \mathrm{km^{-3}} \quad (\text{A})\\
-4.78\times10^{-4}\ \mathrm{km^{-3}} \quad (\text{B})
\end{cases}
\]
是有限非零值，$\varepsilon$ 以有限斜率穿过零，用 $\varepsilon=0$ 的 terminal event 定位表面是稳定的。

把容限从 $10^{-8}$ 收紧到 $10^{-12}$，并把起点 $r_0$ 从 $10^{-4}$ km 改到 $10^{-8}$ km，得到相对变化（$\Delta R/R$，$\Delta\mathcal{M}/\mathcal{M}$ 相对参考行 rtol $=10^{-12}$，$r_0=10^{-8}$ km）

| rtol | $r_0$ [km] | $\Delta R/R$（A） | $\Delta\mathcal{M}/\mathcal{M}$（A） | $\Delta R/R$（B） | $\Delta\mathcal{M}/\mathcal{M}$（B） |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $10^{-8}$ | $10^{-4}$ | $3.97\times10^{-10}$ | $1.32\times10^{-9}$ | $9.51\times10^{-10}$ | $2.91\times10^{-10}$ |
| $10^{-8}$ | $10^{-6}$ | $4.08\times10^{-10}$ | $4.41\times10^{-10}$ | $8.60\times10^{-10}$ | $2.82\times10^{-10}$ |
| $10^{-8}$ | $10^{-8}$ | $4.08\times10^{-10}$ | $4.40\times10^{-10}$ | $8.60\times10^{-10}$ | $2.86\times10^{-10}$ |
| $10^{-10}$ | $10^{-4}$ | $5.19\times10^{-12}$ | $1.51\times10^{-11}$ | $1.41\times10^{-11}$ | $7.17\times10^{-12}$ |
| $10^{-10}$ | $10^{-6}$ | $5.32\times10^{-12}$ | $1.45\times10^{-11}$ | $1.13\times10^{-11}$ | $6.46\times10^{-12}$ |
| $10^{-10}$ | $10^{-8}$ | $5.32\times10^{-12}$ | $1.45\times10^{-11}$ | $1.13\times10^{-11}$ | $6.46\times10^{-12}$ |
| $10^{-12}$ | $10^{-4}$ | $0$ | $1.95\times10^{-16}$ | $8.79\times10^{-16}$ | $1.30\times10^{-15}$ |
| $10^{-12}$ | $10^{-6}$ | $1.76\times10^{-16}$ | $1.95\times10^{-16}$ | $0$ | $8.29\times10^{-16}$ |
| $10^{-12}$ | $10^{-8}$ | $0$ | $0$ | $0$ | $0$ |

所有相对变化都不超过 $1.3\times10^{-9}$，比要求的 $10^{-3}$ 小六个量级以上；改变 $r_0$ 的影响与改变容限处于同一量级，说明起点选择没有引入系统误差。



(d) (4分) 由 $c_s^2/c^2=\mathrm{d}P/\mathrm{d}\varepsilon$ 判断两组模型实际取样的密度区间是否满足因果声速条件，并求该状态方程允许的最大 $\rho_E$。“数值积分得到静态解”“物态在取样区间满足因果性”和“星体对径向扰动稳定”是否等价？说明本题计算能够、不能支持哪些结论。

对 $P = K\varepsilon^{2}$
\[
\frac{c_s^{2}}{c^{2}} = \frac{\dd P}{\dd\varepsilon} = 2K\varepsilon
\]
它在中心取最大值，并随 $r$ 单调下降。对两个模型

| 模型 | $\max c_s^{2}/c^{2} = 2K\varepsilon_c$ | 取样区间是否因果 | 违反因果的区域 |
|:---:|:---:|:---:|:--:|
| A | $0.5198$ | 是 | 无 |
| B | $5.198$ | 否 | $r<3.389$ km |

所以模型 A 的整个取样区间满足因果条件 $c_s\le c$；模型 B 的核心区声速超过光速，其 $R$、$\mathcal{M}$ 只能作为形式解看待。该状态方程允许的最大密度由 $2K\varepsilon_{\max} = 1$ 给出

\[
\varepsilon_{\max} = \frac{1}{2K} = \frac{1}{280}\ \mathrm{km^{-2}} = 3.5714\times10^{-3}\ \mathrm{km^{-2}} \\
\rho_{E,\max} = \frac{\varepsilon_{\max}}{7.42616\times10^{-19}\ \mathrm{km^{-2}/(g\,cm^{-3})}}
\approx 4.809\times10^{15}\ \mathrm{g\,cm^{-3}}
\]
题给的三个命题并不等价，“数值积分得到静态解”只说明 TOV 方程在该中心密度下存在解（$P$ 在某个 $R$ 处为零、内部 $r>2m_\star$），这是结构方程的性质，任何正压物态都能积分出这样的解，与物态的微观因果性无关。“物态在取样区间满足因果性”是对 $P(\varepsilon)$ 本身的限制（$c_s\le c$），与解是否存在、是否稳定无关，模型 B 就是“有静态解但不因果”的例子。“星体对径向扰动稳定”是动力学性质，需要对 TOV 平衡解作扰动分析，静态积分本身给不出任何稳定性信息。

因此本题的计算能够支持：两个模型都是 TOV 方程的静态平衡解，A 是满足因果率的，B 的核心区域不满足因果率。

不能支持：任何稳定性相关的结论。




## 第三次作业

### 约定与要求

>  第五章至第七章。第 1–4 题为必做（50 分），第 5–6 题为选做（30 分）。除第 1 题使用无量纲变量外，保留 $G$, $c$。可引用讲义已证明的通式，须展示本题的计算与物理解释。数值题附程序、参数设置及收敛检查，图须标注坐标和单位。

### 高斯势垒的拟正常模

考虑无量纲波动方程的分离解 $\Phi(t, x) = e^{-i\omega t}\psi(x)$，其中

\[
\psi''(x) + \left[\omega^2 - V(x)\right]\psi(x) = 0, \quad V(x) = e^{-x^2/2}, \quad -\infty < x < \infty.
\]

我们要求两端均只有向外传播的波，并寻找 $\operatorname{Re}\omega > 0$、$\operatorname{Im}\omega < 0$ 的一个偶宇称模态。

(a) (2分) 从完整的时空相位判断 $e^{+i\omega x}$ 与 $e^{-i\omega x}$ 的传播方向，写出左右两端各自的出射条件，以及在有限边界 $x = \pm L$ 上采用的近似导数条件。先对实频率判断方向，再延拓至复频率。

对于 $e^{i \omega x}$，在这个坐标下这个平面波是向 $+x$ 方向传播的，对应着从视界射向无穷远；相反 $e^{-i\omega x}$ 的传播方向是从无穷远射向视界。左右两端各自的出射条件是左侧 $\psi(x) \sim e^{- i \omega x}$，右侧 $\psi(x) \sim e^{i \omega x}$，在有限边界下可以在右边界用  $e^{+i\omega x}$ 的导数关系
$$
\dv{}{x}e^{i\omega x}=i\omega e^{i\omega x}
$$

故

$$
\psi'(L)-i\omega\psi(L)=0
$$

在左边用  $e^{-i\omega x}$ 的导数关系

$$
\dv{}{x}e^{-i\omega x}=-i\omega e^{-i\omega x}
$$

故

$$
\psi^{\prime}(-L)+i\omega\psi(-L)=0
$$

也就是左右两端的出射边界条件为

$$
(\partial_{x}-i\omega)\psi\big|_{x=+L}=0,\quad(\partial_{x}+i\omega)\psi\big|_{x=-L}=0
$$
对于复频率的情形，$\omega = \omega_{R} + i \omega_{I}$ ，在端点处的时候振幅不仅有振动项，还有衰减项，所以对于复频率我们在处理的时候可以仍然按照上述边界来进行待定系数，但是需要把待定系数的方程改成复的。



(b) (5分) 利用 $V(-x) = V(x)$，把偶宇称条件写在 $x = 0$ 处，数值求出一个复频率。可从右端向内积分，任取 $\psi(L) = 1$，以出射条件给定 $\psi'(L)$，对中心的复残差寻根。可从 $\omega = 1 - 0.3i$ 附近尝试。报告复频率、归一化方式和残差的定义。

对于偶宇称，在原点处的条件可以表示为
\[
\psi'(0)=0
\]
所以上述待定系数可以展开为
\[
(\partial_{x}-i\omega)\psi\big|_{x=+L}=0, \quad \partial_{x} \psi \big|_{x = 0} = 0
\]
因为满足偶宇称，所以左右两个边界保留一个即可。数值求解得到的结果为 $\omega \approx 0.9749942625045449-0.3821554045911658i$ ，归一化方式是归一化 $\psi(0)=1$，残差的定义是
\[
R (\omega) = \frac{\psi'(0)}{\psi(0)}
\]



(c) (3分) 改变 $L$（例如比较 6, 7, 8），并在固定 $L$ 时减半步长或收紧容限，检查复频率的相对变化达到 $10^{-4}$ 以内。绘出有限区间上的 $|\psi(x)|$。解释为什么衰减模的空间函数可在远端增长，以及为何不能把边界条件改成 $\psi(\pm L) = 0$。参考值取 $L=12$、$h=2.5\times10^{-4}$，即 $\omega_{\rm ref}=0.974994262502-0.382155404586i$。

(i) 固定 $h=10^{-3}$，改变 $L$

| $L$ | $\operatorname{Re}\omega$ | $\operatorname{Im}\omega$ | $\lvert R\rvert$ | $\lvert\Delta\omega\rvert/\lvert\omega\rvert$ | $e^{-L^2/2}$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $3$ | $0.977684857289$ | $-0.375045588957$ | $9.7\times10^{-14}$ | $7.3\times10^{-3}$ | $1.1\times10^{-2}$ |
| $4$ | $0.974592786646$ | $-0.382102703907$ | $3.4\times10^{-14}$ | $3.9\times10^{-4}$ | $3.4\times10^{-4}$ |
| $5$ | $0.974995541746$ | $-0.382163179412$ | $1.9\times10^{-14}$ | $7.5\times10^{-6}$ | $3.7\times10^{-6}$ |
| $6$ | $0.974994314044$ | $-0.382155377826$ | $1.9\times10^{-14}$ | $5.6\times10^{-8}$ | $1.5\times10^{-8}$ |
| $7$ | $0.974994262388$ | $-0.382155404480$ | $7.5\times10^{-14}$ | $1.5\times10^{-10}$ | $2.3\times10^{-11}$ |
| $8$ | $0.974994262505$ | $-0.382155404591$ | $9.4\times10^{-14}$ | $5.4\times10^{-12}$ | $1.3\times10^{-14}$ |

相对变化与 $e^{-L^2/2}$ 同量级（只差一个 $O(1)$ 系数），说明这部分误差完全来自截断处的 $V(\pm L)\neq0$，与积分精度无关。题目要求的 $10^{-4}$ 在 $L=5$ 已满足。

(ii) 固定 $L=8$，减半步长

| $h$ | $\operatorname{Re}\omega$ | $\operatorname{Im}\omega$ | $\lvert R\rvert$ | $\lvert\Delta\omega\rvert/\lvert\omega\rvert$ |
|:---:|:---:|:---:|:---:|:---:|
| $8\times10^{-3}$ | $0.974994262510$ | $-0.382155404573$ | $5.4\times10^{-14}$ | $1.8\times10^{-11}$ |
| $4\times10^{-3}$ | $0.974994262505$ | $-0.382155404590$ | $5.6\times10^{-14}$ | $1.2\times10^{-12}$ |
| $2\times10^{-3}$ | $0.974994262505$ | $-0.382155404591$ | $9.0\times10^{-14}$ | $6.8\times10^{-14}$ |
| $10^{-3}$ | $0.974994262504$ | $-0.382155404591$ | $7.3\times10^{-14}$ | $7.2\times10^{-14}$ |
| $5\times10^{-4}$ | $0.974994262505$ | $-0.382155404591$ | $3.4\times10^{-14}$ | $1.6\times10^{-13}$ |

(iii) 固定 $L=8$、$h=10^{-3}$，收紧求根容限。容限从 $10^{-8}$ 收紧到 $10^{-12}$，复频率的 12 位有效数字完全不变

结果：取 $L=8$、$h=10^{-3}$
\[
\omega = 0.9749942625-0.3821554046i
\]

归一化 $\psi(0)=1$，$|\psi|$ 由中心的 $1$ 增长到 $\pm L$ 处的 $14.21$。可以画出 $|\psi(x)|$ 的图像

![qnm-mode](./Gravitational%20Wave%20Astronomy%20Homework.assets/qnm-mode.png)



### 双星周期的变化与累计轨道时刻偏移

以 Hulse–Taylor 系统的尺度为参照，考虑一个等质量、圆轨道的教学模型。给定初始轨道周期 $P_0 = 7.7513877$ h、两星中心间距 $a_0 = 1.950100 \times 10^{6}$ km，取 $m_1 = m_2$。这里 $a_0$ 是相对轨道半径。以下按给定模型计算，忽略外部引力场和宇宙学红移。可引用

\[
\Omega^2 = \frac{GM}{a^3}, \quad E = -\frac{G\mu M}{2a}, \quad F = \frac{32G^4\mu^2M^3}{5c^5a^5}, \quad \dot{E} = -F,
\]

其中 $M = m_1 + m_2$、$\mu = m_1m_2/M$、$P = 2\pi/\Omega$。常数取 $G = 6.67430 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$，$c = 2.99792458 \times 10^{8}\ \mathrm{m\,s^{-1}}$，$M_\odot = 1.98847 \times 10^{30}\ \mathrm{kg}$，$1\ \mathrm{yr} = 365.25 \times 86400\ \mathrm{s}$。

(a) (3分) 由 $P_0$, $a_0$ 求总质量与单星质量，并计算初始相对轨道速度与 $c$ 的比值。

角速度和轨道半长轴的关系是
\[
\Omega^{2} = \frac{G M}{a^{3}}
\]
所以
\[
\frac{4 \pi^{2}}{P_{0}^{2}} = \frac{G M}{a_{0}^{3}}
\]
 带入数据反解得到
\[
M = \frac{4\pi^{2}a_{0}^{3}}{G P_{0}^{2}} = 5.6333\times10^{30}\ \mathrm{kg} = 2.8330\,M_{\odot}
\]

\[
m_{1} = m_{2} = 2.8166\times10^{30}\ \mathrm{kg} = 1.4165\,M_{\odot}
\]

初始相对轨道速度就是两星的相对速度 $v_{0} = \Omega_{0}a_{0} = 2\pi a_{0}/P_{0}$，于是
\[
\frac{v_{0}}{c} = \frac{2\pi a_{0}}{c P_{0}} = 1.4647\times10^{-3}
\]



(b) (4分) 求初始 $\dot{P}_0$，估计 $T = 25$ yr 后周期的变化 $\Delta P$，用秒表示并保留符号。用 $|\dot{P}_0|T/P_0$ 检查将 $\dot{P}$ 视为常量的近似。

利用圆轨道引力波辐射功率的关系
\[
\dv{}{t} \left(-\frac{G\mu M}{2a}\right) = - \frac{32G^{4}\mu^{2}M^{3}}{5c^{5}a^{5}}
\]
这里取总能量就是轨道能量 $E=-G\mu M/(2a)$
\[
\dot{a} = -\frac{2Fa^{2}}{G\mu M} = - \frac{64 G^{3} \mu M^{2}}{5 c^{5} a^{3}}
= -9.4706\times10^{-9}\ \mathrm{m \cdot s^{-1}}
\]
变量换成周期就是，由 $P=2\pi a^{3/2}/\sqrt{GM}$ 得 $\dot{P} = \frac{3}{2}\frac{P}{a}\dot{a}$，
\[
\dot{P} = -\frac{96G^{3}\mu M^{2}P}{5c^{5}a^{4}}
= -\frac{96}{5}\frac{G^{3}\mu M^{2}}{c^{5}}\left(\frac{4\pi^{2}}{GMP^{2}}\right)^{4/3}P
\]
代入 $P_{0}$、$a_{0}$ 得到
\[
\dot{P}_{0} = -2.0328\times10^{-13}\ \mathrm{s\,s^{-1}} = -6.415\times10^{-6}\ \mathrm{s\,yr^{-1}}
\]

积分得到 $T = 25 \, \rm yr$ 之后的周期变化大约为
\[
\Delta P = \dot{P}_{0}T = -1.604\times10^{-4}\ \mathrm{s} = -0.160\ \mathrm{ms}
\]
$|\dot{P}_0|T/P_0$ 检查得到
\[
|\dot{P}_0|T/P_0 = 5.75\times10^{-9}
\]



(c) (3分) 以 $N(t) = \int_0^t \mathrm{d}t'/P(t')$ 定义连续累计轨道周数，令 $N(t^*) = T/P_0$。求 $\delta t = t^* - T$ 的领先项及数值，解释它与 $\Delta P$ 测量的物理量有何不同。

取 $P(t) = P_{0}+\dot{P}_{0}t$ 并把它在 $t\in[0,T]$ 内当作线性，则
\[
N(t) = \int_{0}^{t}\frac{\dd t'}{P_{0}+\dot{P}_{0}t'}
= \frac{1}{\dot{P}_{0}}\ln\left(1+\frac{\dot{P}_{0}t}{P_{0}}\right)
\]
由 $N(t^{*}) = T/P_{0}$ 解出
\[
t^{*} = \frac{P_{0}}{\dot{P}_{0}}\left(e^{\dot{P}_{0}T/P_{0}}-1\right)
= T\left[1+\frac{\dot{P}_{0}T}{2P_{0}}+O\!\left(\left(\frac{\dot{P}_{0}T}{P_{0}}\right)^{2}\right)\right]
\]
于是
\[
\delta t = t^{*}-T \approx \frac{\dot{P}_{0}T^{2}}{2P_{0}}
= \frac{T}{2P_{0}}\,\Delta P
\]
代入数值
\[
\delta t \approx -2.267\ \mathrm{s},\quad \frac{\delta t}{P_{0}} \approx -8.12\times10^{-5}
\]
它与 $\Delta P$ 的区别是 $\Delta P$ 是“周期本身”在两端之差，量级 $10^{-4}$ s；$\delta t$ 是累计的到达时刻的偏移，量级 $10^{0}$ s。



### 多方星的内部形状与潮汐 Love 数

考虑牛顿流体星 $P = K\rho^{1+1/n}$，$K > 0$。令

\[
r = \alpha s, \quad \rho = \rho_c\theta^n, \quad \alpha^2 = \frac{(n+1)K}{4\pi G}\rho_c^{1/n-1}, \quad \theta'' + \frac{2}{s}\theta' + \theta^n = 0,
\]

其中 $\theta$, $f$ 的撇号均表示对 $s$ 求导，$\theta(0) = 1$, $\theta'(0) = 0$，第一正零点为 $s_1$，$R = \alpha s_1$。可沿用第二次作业的 Lane–Emden 程序，并引用

\[
\theta = 1 - \frac{s^2}{6} + \frac{n s^4}{120} - \frac{n(8n-5)s^6}{15120} + O(s^8), \quad D(s) = \frac{\rho}{\bar\rho} = -\frac{s\theta^{n}}{3\theta'}.
\]

形状变量。以 $P_0$, $\rho_0$ 表示未扰动背景。用 $\zeta_{\ell m} = r f_{\ell m}(r)$ 表示等压面的径向形状扰动，它在 $\mathrm{d}\rho_0/\mathrm{d}r \neq 0$ 处也给出等密度面的位移。$\xi$ 专指流体元位移，二者的联系须由流体运动的条件确定。令 $y_\ell = s f'_{\ell m}/f_{\ell m}$，可直接使用 Clairaut 方程及表面匹配公式

\[
s^2 f'' + 6D\left(s f' + f\right) - \ell(\ell+1)f = 0, \quad k_\ell = \frac{\ell + 1 - y_\ell(s_1)}{2\left[\ell + y_\ell(s_1)\right]}.
\]

这里采用 $\lambda = 2k_2R^5/(3G)$ 的归一化。

(a) (6分) 从上面的中心展开求 $D(s) = 1 + d_2s^2 + d_4s^4 + O(s^6)$。再把 Clairaut 方程改写为 $y_\ell$ 的一阶方程，选取中心正则支，求 $y_\ell(s) = y_0 + a_\ell s^2 + b_\ell s^4 + O(s^6)$ 的各系数。可用 $d_2$, $d_4$, $\ell$ 表示 $a_\ell$, $b_\ell$，并列出 $\ell = 2$ 时的结果。

我们假设径向位移为
\[
\xi (r, \theta, \phi) = \sum_{lm} f_{lm} (r) Y_{lm} (\theta, \phi)
\]
此时 Clairaut 方程可以表示为
\[
s^{2} f''_{lm} + 6 D(s) (s f'_{lm} + f_{lm}) - l(l+1) f_{lm} = 0
\]
对于一个多方模型假设下的球对称系统
\[
\theta = 1 - \frac{s^2}{6} + \frac{n s^4}{120} - \frac{n(8n-5)s^6}{15120} + O(s^8)
\]

\[
\theta' = - \frac{s}{3} + \frac{n}{30} s^{3} - \frac{n(8n - 5)}{2520} s^{5} + O (s^{7})
\]

展开
\[
\theta^{n} = 1 - \frac{n s^{2}}{6} + \frac{n(8n-5)}{360} s^{4} + O(s^{6})
\]
\[
D = \frac{\theta^{n}}{1 - \frac{n}{10}s^{2} + \frac{n(8n-5)}{840}s^{4}}
\approx \left(1 - \frac{n s^{2}}{6} + \frac{n(8n-5)}{360}s^{4}\right)\left(1 + \frac{n}{10}s^{2} + \left(\frac{n^{2}}{100} - \frac{n(8n-5)}{840}\right)s^{4}\right)
\]
所以得到系数为
\[
d_{2} = -\frac{n}{15}, \quad
d_{4} = \frac{n(8n-5)}{630} - \frac{n^{2}}{150} = \frac{n(19n-25)}{3150}
\]

我们也可以通过坐标变换把 Clairaut 方程改写为 $y_\ell$ 的一阶方程
\[
y_{l} = \frac{s f'_{l m}}{f_{l m}}, \quad y'_{l} = \frac{(sf''_{lm} + f'_{lm}) f_{lm} - s f_{lm}^{\prime 2}}{f^{2}_{lm}}
\]
所以
\[
\frac{s^{2} f''_{lm}}{f_{lm}} = sy'_{l} + y_{l}^{2} - y_{l}
\]
我们把 Clairaut 方程化为
\[
s^{2} \frac{f''_{lm}}{f_{lm}} + 6 D(s) (s \frac{f'_{lm}}{f_{lm}} + 1) - l(l+1) = 0
\]
所以
\[
s y'_{l} + y^{2}_{l} - y_{l} + 6 D (s) (y_{l} + 1) - l(l + 1)  = 0
\]
即 $y_{l}$ 的一阶方程的形式。我们利用 $D(s)$ 在中心的展开，可以把上述方程写为
\[
y'_{l} \approx \frac{l(l+1) + y_{l} - y^{2}_{l} - 6 (1 + d_{2} s^{2} + d_{4} s^{4} + O(s^{6})) (y_{l} + 1)}{s} \\ \approx
\frac{l(l+1) - 6}{s} - 6 d_{2} s - 6 d_{4} s^{3} - \frac{5 y_{l} + y_{l}^{2}}{s} - 6 d_{2} y_{l} s - 6 d_{4} y_{l} s^{3}
\]
所以我们可以待定系数得到各项系数的解，对于零阶
\[
l(l+1) - 6 -5 y_{0} - y_{0}^{2} = 0
\]
解得
\[
y_{0} = l - 2 \quad \text{or}  \quad -l-3
\]
我们舍去 $-l-3$ 的根，因为它可能会在中心引起发散。

把 $y = y_{0} + a_{l}s^{2} + b_{l}s^{4}$ 与 $D = 1 + d_{2}s^{2} + d_{4}s^{4}$ 一起代入，逐阶比较。二阶项给出
\[
2a_{l} + 2y_{0}a_{l} - a_{l} + 6a_{l} + 6(1+y_{0})d_{2} = 0
\]
即 $(7+2y_{0})a_{l} = -6(1+y_{0})d_{2}$，用 $1+y_{0}=l-1$，$7+2y_{0}=2l+3$ 得
\[
a_{l} = -\frac{6(l-1)}{2l+3}d_{2}
\]
四阶项给出
\[
4b_{l} + 2y_{0}b_{l} + a_{l}^{2} - b_{l} + 6b_{l} + 6(1+y_{0})d_{4} + 6a_{l}d_{2} = 0
\]
即 $(9+2y_{0})b_{l} = -\left[a_{l}^{2} + 6a_{l}d_{2} + 6(1+y_{0})d_{4}\right]$，于是
\[
b_{l} = -\frac{a_{l}^{2} + 6a_{l}d_{2} + 6(l-1)d_{4}}{2l+5}
\]
对于 $l=2$，$y_{0}=0$，代入 $d_{2}$, $d_{4}$ 得
\[
y_{0} = 0, \quad a_{2} = -\frac{6}{7}d_{2} = \frac{2n}{35}
\]
\[
b_{2} = -\frac{a_{2}^{2} + 6a_{2}d_{2} + 6d_{4}}{9} = \frac{175n - 61n^{2}}{33075}
\]



(b) (8分) 联立求解背景与 $\ell = 2$ 形状方程，分别计算 $n = 3/2$ 和 $n = 3$ 的 $s_1$, $y_2(s_1)$, $k_2$。画出 $D$ 与 $y_2$ 随 $r/R$ 的曲线，并报告零点定位方法。用 $n = 1$ 的解析值 $k_2 = (15 - \pi^2)/(2\pi^2)$ 核验程序。改变初始半径和积分容限，检查 $k_2$ 的相对稳定性达到 $10^{-4}$。对 $n = 3/2$，应妥善处理星面附近的分数幂。

求解此方程的程序见同目录下的 `love_number.py` ，求出来的数值结果是

| $n$  | $s_{1}$ | $y_{2} (s_{1})$ | $k_{2}$ |
| :--: | :-----: | :-------------: | :-----: |
| $3/2$ | $3.653753736$ | $1.886339973$ | $0.143278771$ |
|  $3$  | $6.896848619$ | $2.859625111$ | $0.014442975$ |

$n=3/2$ 与 $n=3$ 的 $s_1$ 分别与 Lane–Emden 零点的标准值 $3.65375$、$6.89685$ 一致。零点定位的做法是：把 $\theta=0$ 写成 `solve_ivp` 的向下穿越事件，并且用 `DOP853` 的稠密输出插值求根。

$n=1$ 的核验：程序给出的结果是
\[
k_2 = 0.259908877317,\quad
\frac{15-\pi^{2}}{2\pi^{2}} = 0.259908877318
\]
相对差 $7.9\times10^{-13}$，同时 $s_1 = 3.141592653590$ 与 $\pi$ 相符。$D$ 与 $y_{2}$ 随着 $r/R$ 的曲线为

![love-number-profiles](./Gravitational%20Wave%20Astronomy%20Homework.assets/love-number-profiles.png)

稳定性检测给出：固定 $n$，分别改变中心起始半径 $s_0$ 与积分容限 $\mathrm{rtol}$，观察 $k_2$ 相对参考运行（$s_0=10^{-6}$、$\mathrm{rtol}=10^{-12}$）的变化。

| $s_{0}$ | $\mathrm{rtol}$ | $k_{2}$ ($n=3/2$) | 相对变化 | $k_{2}$ ($n=3$) | 相对变化 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $10^{-2}$ | $10^{-8}$ | $0.1432787711$ | $3.7\times10^{-9}$ | $0.0144429753$ | $1.4\times10^{-8}$ |
| $10^{-2}$ | $10^{-10}$ | $0.1432787706$ | $2.9\times10^{-10}$ | $0.0144429773$ | $1.5\times10^{-7}$ |
| $10^{-2}$ | $10^{-12}$ | $0.1432787706$ | $2.5\times10^{-11}$ | $0.0144429751$ | $2.4\times10^{-9}$ |
| $10^{-4}$ | $10^{-8}$ | $0.1432787561$ | $1.0\times10^{-7}$ | $0.0144429771$ | $1.4\times10^{-7}$ |
| $10^{-4}$ | $10^{-10}$ | $0.1432787707$ | $3.9\times10^{-10}$ | $0.0144429757$ | $4.5\times10^{-8}$ |
| $10^{-4}$ | $10^{-12}$ | $0.1432787706$ | $1.9\times10^{-11}$ | $0.0144429750$ | $4.9\times10^{-9}$ |
| $10^{-6}$ | $10^{-8}$ | $0.1432787749$ | $3.0\times10^{-8}$ | $0.0144429722$ | $2.0\times10^{-7}$ |
| $10^{-6}$ | $10^{-10}$ | $0.1432787707$ | $6.1\times10^{-10}$ | $0.0144429753$ | $1.1\times10^{-8}$ |
| $10^{-6}$ | $10^{-12}$ | $0.1432787706$ | $0$ | $0.0144429751$ | $0$ |

最大相对变化为 $1.0\times10^{-7}$（$n=3/2$）与 $2.0\times10^{-7}$（$n=3$），都远低于 $10^{-4}$ 的要求。



(c) (4分) 解释为何本题的 $k_2$ 与密度尺度 $\rho_c$ 和长度尺度 $\alpha$ 无关。将两种模型缩放到相同总质量与半径后，比较它们的 $k_2$ 和 $\lambda$，

联系密度的中心集中程度解释结果。

$k_{2}$ 和密度尺度 $\rho_{c}$ 以及长度尺度 $\alpha$ 无关的原因是 Clairaut 方程里与物态有关的量只有 $D(s) = \rho/\bar{\rho}$，而它完全由 $\theta(s)$ 决定

\[
D(s) = -\frac{s\,\theta^{n}}{3\theta'}
\]
$\theta$ 满足的 Lane–Emden 方程在无量纲变量 $s = r/\alpha$ 下是
\[
\theta'' + \frac{2}{s}\theta' + \theta^{n} = 0, \quad \theta(0) = 1, \quad \theta'(0) = 0
\]
与 $\rho_c$ 和 $\alpha$ 无关。因此 $\theta$、$D$ 只是 $n$ 的函数，$y_2$ 的方程
\[
s\,y_2' = -y_2^{2} + 5y_2 + 6D(s)(y_2 + 1) - 6, \quad y_2(0) = 0
\]
以及 $k_{2} (y_{2})$ 也只依赖 $n$。$\rho_c$ 只决定密度的整体标度，$\alpha$ 只决定长度单位，二者都不进入任何无量纲方程，所以 $k_2 = k_2(n)$。

把两个模型缩放到相同的总质量 $M$ 与半径 $R$ 后 $k_2$ 只依赖 $n$，缩放在这里不改变它，而
\[
\frac{\lambda_{3/2}}{\lambda_{3}} = \frac{k_2(3/2)}{k_2(3)} = \frac{0.143279}{0.0144430} = 9.920,
\quad \lambda = \frac{2}{3}k_2\frac{R^{5}}{G}
\]
两种模型的中心集中度用 $\rho_c/\bar{\rho} = -s_1/[3\theta'(s_1)]$ 度量

| $n$ | $s_1$ | $\theta'(s_1)$ | $\rho_c/\bar{\rho}$ | $k_2$ | $\lambda$ |
| :--: | :--: | :--: | :--: | :--: | :--: |
| $3/2$ | $3.653754$ | $-0.203301$ | $5.9907$ | $0.143279$ | $9.920$ |
| $3$ | $6.896849$ | $-0.042430$ | $54.1825$ | $0.0144430$ | $1$ |

$n=3$ 的密度比 $n=3/2$ 向中心集中得多，其质量集中在很小的中心区，外层的质量少，能参与潮汐形变的质量比例小，$k_2$ 因而小；$n=3/2$ 的密度分布更接近均匀，$k_2$ 大。所以 $\lambda$ 的排序与中心集中度的排序相反。



(d) (2分) 在 $0 < r < R$ 且 $\mathrm{d}P_0/\mathrm{d}r \neq 0$ 处，用 $\zeta = -\delta P/(\mathrm{d}P_0/\mathrm{d}r)$ 和 $\Delta P = \delta P + \xi_r\,\mathrm{d}P_0/\mathrm{d}r$ 写出 $\Delta P$ 与 $\xi_r - \zeta$ 的关系。说明内部等压面随流体元径向运动需要满足什么条件，以及求本题的静态 $k_2$ 为什么只用等压面形状就足够。

由定义
\[
\Delta P = \delta P + \xi_r\frac{\mathrm{d}P_0}{\mathrm{d}r} = -\zeta\frac{\mathrm{d}P_0}{\mathrm{d}r} + \xi_r\frac{\mathrm{d}P_0}{\mathrm{d}r}
\]
即
\[
\Delta P = \frac{\mathrm{d}P_0}{\mathrm{d}r}(\xi_r - \zeta)
\]

内部等压面随流体元一起径向运动，条件是 $\Delta P = 0$，即 $\xi_r = \zeta$。静态 $k_2$ 只需要等压面形状的原因是静态潮汐中流体在每个瞬时都处于流体静平衡，没有动力学自由度。等压面形状 $f(r)$ 一旦由 Clairaut 方程定出，$\xi_r$ 与 $\delta P$ 就由静平衡的扰动方程代数地确定，外部 $\ell$ 极引力势由 $f$ 在表面的值给出。

### 偏振基旋转与测量方向

一列平面引力波沿 $+z$ 传播。令 $u = t - z/c$，$h^{\mathrm{TT}} = h_+ e_+ + h_\times e_\times$，$e_+ = e_x \otimes e_x - e_y \otimes e_y$，$e_\times = e_x \otimes e_y + e_y \otimes e_x$。可直接引用讲义的基旋转关系

\[
e'_x = \cos\psi\, e_x + \sin\psi\, e_y, \qquad e'_y = -\sin\psi\, e_x + \cos\psi\, e_y, \qquad h'_+ + ih'_\times = e^{-2i\psi}(h_+ + ih_\times).
\]

定义横向平面内的两个正交方向 $a = (\cos\beta, \sin\beta, 0)$、$b = (-\sin\beta, \cos\beta, 0)$，并以 $s_\beta = \frac{1}{2}(a_ia_j - b_ib_j)h^{\mathrm{TT}}_{ij}$ 定义理想测量通道。

(a) (3分) 求 $s_\beta$ 与 $h_+$, $h_\times$ 的关系。在被动旋转偏振基时，写出同一物理通道的新角度，验证测得的 $s_\beta$ 不随坐标基改变。

\[
s_{\beta} = (\cos^{2} \beta - \sin^{2}\beta) h_{+} + 2 \cos \beta \sin \beta h_{\cross} \\ =
\cos (2 \beta) h_{+} + \sin (2 \beta) h_{\cross}
\]
在旋转通道的时候，新坐标下
\[
a = (\cos (\beta - \psi), \sin (\beta - \psi), 0), \quad b = (- \sin (\beta - \psi), \cos (\beta - \psi), 0)
\]
此时的可观测量为
\[
s_{\beta} = \cos (2 (\beta - \psi)) h'_{+} + \sin (2 (\beta - \psi)) h'_{\cross}
\]
在新坐标系下
\[
e'_{+} = \cos (2 \psi) e_{+} + \sin (2 \psi) e_{\cross} \\
e'_{\cross} = -\sin (2 \psi) e_{+} + \cos (2 \psi) e_{\cross}
\]
所以
\[
h'_{+} = \cos (2 \psi) h_{+} + \sin (2 \psi) h_{\cross} \\
h'_{\cross} = - \sin (2 \psi) h_{+} + \cos(2 \psi) h_{\cross}
\]
带入得到
\[
s'_{\beta} = (\cos (2 (\beta - \psi)) \cos(2 \psi) - \sin (2 (\beta - \psi)) \sin (2 \psi)) h_{+} + (\sin (2 (\beta - \psi)) \cos(2 \psi) + \cos(2 (\beta - \psi)) \sin(2 \psi)) h_{\cross} = s_{\beta}
\]
即测得的 $s_\beta$ 不随坐标基改变。



(b) (4分) 取 $h_+ = A\cos\omega u$、$h_\times = B\sin\omega u$，其中 $A \ge B \ge 0$ 且 $A > 0$。求 $\sqrt{\langle s_\beta^2 \rangle}$ 对 $\beta$ 的最大值、最小值及相应方向。什么条件下存在一个固定旋转角，使 $h'_\times(u)$ 对所有时刻都为零？

\[
\langle s^{2}_{\beta} \rangle = \langle (\cos (2 \beta) h_{+} + \sin (2 \beta) h_{\cross})^{2} \rangle = \langle (\frac{A + B}{2} \cos(2 \beta - \omega u) + \frac{A - B}{2} \cos(2 \beta + \omega u))^{2} \rangle \\ =
\langle \frac{(A + B)^{2}}{4} \cos^{2} (2 \beta - \omega u) + \frac{(A - B)^{2}}{4} \cos^{2} (2 \beta + \omega u) + \frac{A^{2} - B^{2}}{2} \cos (2 \beta + \omega u) \cos(2 \beta - \omega u) \rangle
\]
利用平均的结论
\[
\langle \cos^{2} (2\beta - \omega u) \rangle = \langle \cos^{2} (2 \beta + \omega u) \rangle = \frac{1}{2}, \quad \langle \cos (2 \beta + \omega u) \cos (2 \beta - \omega u) \rangle =  \frac{1}{2} \cos (4 \beta)
\]
所以
\[
\langle s^{2}_{\beta} \rangle = \left(\frac{A^{2} + B^{2}}{4} + \frac{A^{2} - B^{2}}{4} \cos (4 \beta) \right)
\]
 $\sqrt{\langle s_\beta^2 \rangle}$ 对 $\beta$ 的最大值、最小值分别为 $\frac{\sqrt{2}}{2} A$ 以及 $\frac{\sqrt{2}}{2} B$ ，对应方向分别在
\[
\beta = \frac{k \pi}{2}, \quad (k = 0, 1, 2, \cdots)
\]
以及
\[
\beta = \frac{\pi}{4} + \frac{k \pi}{2}, \quad (k = 0, 1, 2, \cdots)
\]
存在一个固定旋转角，使 $h'_\times(u)$ 对所有时刻都为零的条件是
\[
h'_{\cross} (u) = - \sin (2 \psi) h_{+} + \cos(2 \psi) h_{\cross} = -A \sin (2 \psi) \cos(\omega u) + B \cos (2 \psi) \sin (\omega u)
\]
所以让 $\cross$ 分量实时为 $0$ 的条件是
\[
B = 0, \quad \psi = \frac{k \pi}{2}, \quad (k = 0, 1, 2, \cdots)
\]



(c) (3分) 两个通道的方向分别为 $\beta$ 与 $\beta + \pi/4$，其输出为 $s_1(u)$, $s_2(u)$。写出重建 $h_+(u)$, $h_\times(u)$ 的公式。对 $h_+ = A\cos\omega u$, $h_\times = \pm A\sin\omega u$ 两个圆偏振态，仅比较各通道的均方根，能否确定旋向？需要保留怎样的时间信息？
\[
s_1(u) = \cos(2\beta)h_+ + \sin(2\beta)h_\times, \quad
s_2(u) = -\sin(2\beta)h_+ + \cos(2\beta)h_\times 
\]
写成矩阵形式
\[
\begin{pmatrix} s_1 \\ s_2 \end{pmatrix}
= \begin{pmatrix} \cos 2\beta & \sin 2\beta \\ -\sin 2\beta & \cos 2\beta \end{pmatrix}
\begin{pmatrix} h_+ \\ h_\times \end{pmatrix}
\]
直接求逆得
\[
h_+ = \cos(2\beta)s_1 - \sin(2\beta)s_2, \quad
h_\times = \sin(2\beta)s_1 + \cos(2\beta)s_2
\]
圆偏振态：$h_+ = A\cos\omega u$、$h_\times = \pm A\sin\omega u$，代入得
\[
s_1 = A\cos(2\beta)\cos\omega u \pm A\sin(2\beta)\sin\omega u = A\cos(\omega u \mp 2\beta)
\]
\[
s_2 = -A\sin(2\beta)\cos\omega u \pm A\cos(2\beta)\sin\omega u = \pm A\sin(\omega u \mp 2\beta)
\]
两路都是纯单色振荡，均方根
\[
\sqrt{\langle s_1^{2}\rangle} = \sqrt{\langle s_2^{2}\rangle} = \frac{A}{\sqrt{2}}
\]
只比较两路各自的 RMS 不能确定旋向。

旋向需要的是两路之间的相对相位，看 $s_2$ 相对 $s_1$ 是超前还是滞后 $\pi/2$。这要求保留 $s_1(u)$ 与 $s_2(u)$ 的时间关系或者它们的互相关，单个 RMS 已经对时间平均掉，恰好把相位信息抹掉了。



### 四极辐射的角分布与相干叠加（选做）

给定源的时变对称无迹四极矩

\[
Q_{ij}(t) = q_0\left[
\begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix}\cos\omega t
+ \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}\sin\omega t
\right], \qquad q_0 > 0.
\]

观测方向为 $n = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$。令 $P_{ij} = \delta_{ij} - n_in_j$，$(\Lambda Q)_{ij} = \left(P_{ik}P_{jl} - \frac{1}{2}P_{ij}P_{kl}\right)Q_{kl}$。可直接使用

\[
h^{\mathrm{TT}}_{ij}(t, r, n) = \frac{2G}{c^4r}(\Lambda Q)_{ij}(t - r/c), \quad \frac{\mathrm{d}F}{\mathrm{d}\Omega} = \frac{c^3r^2}{32\pi G}\left\langle \dot{h}^{\mathrm{TT}}_{ij}\dot{h}^{\mathrm{TT}}_{ij} \right\rangle
\]

(a) (8分) 求周期平均的 $\mathrm{d}F/\mathrm{d}\Omega$，说明其为何与 $\phi$ 无关，并积分求总功率。用 $F = \frac{G}{5c^5}\langle \dddot{Q}_{ij}\dddot{Q}_{ij} \rangle$ 独立核验。计算中可引用讲义的 TT 投影缩并恒等式和球面角积分。

记 $Q_{ij} = q_0\left[A_{ij}\cos\omega t + B_{ij}\sin\omega t\right]$，其中 $A = \mathrm{diag}(1,-1,0)$，$B$ 是 $xy$ 面内的对称非对角矩阵，二者都无迹，并且
\[
A^{2} = B^{2} = \mathrm{diag}(1,1,0), \quad AB + BA = 0
\]

由 $\dot{h} = \frac{2G}{c^{4}r}\Lambda Q^{(3)}$
\[
\frac{\mathrm{d}F}{\mathrm{d}\Omega} = \frac{c^{3}r^{2}}{32\pi G}\left\langle \dot{h}^{\mathrm{TT}}_{ij}\dot{h}^{\mathrm{TT}}_{ij}\right\rangle
= \frac{G}{8\pi c^{5}}\left\langle (\Lambda Q^{(3)})_{ij}(\Lambda Q^{(3)})_{ij}\right\rangle 
\]
对任意对称无迹的 $\mathcal{Q}$ 有缩并恒等式
\[
(\Lambda\mathcal{Q})_{ij}(\Lambda\mathcal{Q})_{ij} = \mathcal{Q}_{ij}\mathcal{Q}_{ij} - 2\,n_i\mathcal{Q}^{2}_{ij}n_j + \frac{1}{2}\left(n_i\mathcal{Q}_{ij}n_j\right)^{2}
\]
它由 $\Lambda^{2} = \Lambda$ 与 $\mathcal{Q}:\Lambda\mathcal{Q} = \Lambda\mathcal{Q}:\Lambda\mathcal{Q}$ 得到。取 $\mathcal{Q} = Q^{(3)} = q_0\omega^{3}\left[A\sin\omega u - B\cos\omega u\right]$，逐项计算
\[
\left\langle \mathcal{Q}_{ij}\mathcal{Q}_{ij}\right\rangle = q_0^{2}\omega^{6}\left(\frac{1}{2}\mathrm{tr}A^{2} + \frac{1}{2}\mathrm{tr}B^{2}\right) = 2q_0^{2}\omega^{6}
\]
\[
\mathcal{Q}^{2} = q_0^{2}\omega^{6}\left(A^{2}\sin^{2}\omega u + B^{2}\cos^{2}\omega u\right) = q_0^{2}\omega^{6}\,\mathrm{diag}(1,1,0)
\;\Longrightarrow\; n_i\mathcal{Q}^{2}_{ij}n_j = q_0^{2}\omega^{6}\sin^{2}\theta
\]
\[
s \equiv n_i\mathcal{Q}_{ij}n_j = q_0\omega^{3}\sin^{2}\theta\,\sin(\omega u - 2\phi)
\;\Longrightarrow\; \left\langle s^{2}\right\rangle = \frac{1}{2}q_0^{2}\omega^{6}\sin^{4}\theta
\]
于是
\[
\left\langle (\Lambda Q^{(3)})^{2}\right\rangle = q_0^{2}\omega^{6}\left[2 - 2\sin^{2}\theta + \frac{1}{4}\sin^{4}\theta\right]
= \frac{q_0^{2}\omega^{6}}{4}\left(1 + 6\cos^{2}\theta + \cos^{4}\theta\right)
\]
\[
\frac{\mathrm{d}F}{\mathrm{d}\Omega} = \frac{Gq_0^{2}\omega^{6}}{32\pi c^{5}}\left(1 + 6\cos^{2}\theta + \cos^{4}\theta\right)
\]

与 $\phi$ 无关的原因：$Q(t)$ 绕 $z$ 轴转 $\pi/2$ 并把 $t$ 平移 $\pi/(2\omega)$ 下不变，辐射场因此只可能有 $\theta$ 依赖

总功率
\[
F = \frac{Gq_0^{2}\omega^{6}}{32\pi c^{5}}\int (1+6\cos^{2}\theta+\cos^{4}\theta)\,\mathrm{d}\Omega
= \frac{Gq_0^{2}\omega^{6}}{32\pi c^{5}}\cdot 2\pi\int_{-1}^{1}(1+6x^{2}+x^{4})\,\mathrm{d}x
= \frac{Gq_0^{2}\omega^{6}}{32\pi c^{5}}\cdot\frac{64\pi}{5}
\]
\[
F = \frac{2Gq_0^{2}\omega^{6}}{5c^{5}} 
\]

独立核验
\[
Q^{(3)} = \omega^{3}q_0\left[-A\sin\omega t + B\cos\omega t\right]
\]
\[
\left\langle Q^{(3)}_{ij}Q^{(3)}_{ij}\right\rangle = \omega^{6}q_0^{2}\left(\frac{1}{2}\mathrm{tr}A^{2} + \frac{1}{2}\mathrm{tr}B^{2}\right) = 2q_0^{2}\omega^{6}
\]
\[
F = \frac{G}{5c^{5}}\left\langle Q^{(3)}_{ij}Q^{(3)}_{ij}\right\rangle = \frac{2Gq_0^{2}\omega^{6}}{5c^{5}}
\]
与角分布积分的结果一致。



(b) (6分) 求两个极冠 $0 \le \theta \le \pi/3$ 和 $2\pi/3 \le \theta \le \pi$ 内辐射功率占总功率的比例，和它们占全天的固体角比例比较。

极冠 $[0,\theta_0]$ 内的功率份额
\[
\frac{P(\theta_0)}{F} = \frac{\int_0^{\theta_0}(1+6\cos^{2}\theta+\cos^{4}\theta)\sin\theta\,\mathrm{d}\theta}{\int_0^{\pi}(1+6\cos^{2}\theta+\cos^{4}\theta)\sin\theta\,\mathrm{d}\theta}
= \frac{\left[\cos\theta + 2\cos^{3}\theta + \frac{1}{5}\cos^{5}\theta\right]_{\cos\theta_0}^{1}}{32/5}
\]
取 $\theta_0 = \pi/3$，$c_0 = 1/2$
\[
c_0 + 2c_0^{3} + \frac{c_0^{5}}{5} = 0.5 + 0.25 + 0.00625 = 0.75625
\]
\[
\frac{P(\pi/3)}{F} = \frac{3.2 - 0.75625}{6.4} = \frac{2.44375}{6.4} = 0.3818
\]
两个极冠由 $\theta \to \pi - \theta$ 对称，各占 $38.18\%$，合计 $76.37\%$。而它们占的立体角为
\[
\frac{1-\cos(\pi/3)}{2} = 0.25
\]
每个极冠 $25\%$，合计 $50\%$。功率份额与立体角份额之比 $38.18/25 = 1.53$，辐射沿 $z$ 轴明显集中。



(c) (6分) 在同一源区再叠加一项 $\tilde{Q}_{ij}(t) = Q_{ij}(t + \delta/\omega)$，设两项振幅、频率相同且相位差 $\delta$ 恒定。求 $Q + \tilde{Q}$ 的总功率随 $\delta$ 的变化。哪些固定相位差使功率恰可相加？若相位差在观测中随机变化，怎样的平均条件使交叉项消失？

\[
\tilde{Q}_{ij}(t) = Q_{ij}(t+\delta/\omega) = q_0\left[A_{ij}\cos(\omega t+\delta) + B_{ij}\sin(\omega t+\delta)\right]
\]
和差化积
\[
Q + \tilde{Q} = q_0\left[A_{ij}\left(\cos\omega t + \cos(\omega t+\delta)\right) + B_{ij}\left(\sin\omega t + \sin(\omega t+\delta)\right)\right]
\]
\[
= 2\cos\frac{\delta}{2}\,q_0\left[A_{ij}\cos\left(\omega t + \frac{\delta}{2}\right) + B_{ij}\sin\left(\omega t + \frac{\delta}{2}\right)\right]
\]
功率正比于振幅平方
\[
F(\delta) = 4\cos^{2}\frac{\delta}{2}\,F_0, \quad F_0 = \frac{2Gq_0^{2}\omega^{6}}{5c^{5}}
\]
当 $\delta = 0 \pmod{2\pi}$：$F = 4F_0$，两项同相，振幅相加

当 $\delta = \pi \pmod{2\pi}$：$F = 0$，完全相消

当 $\delta = \pm\pi/2$：$F = 2F_0$，交叉项为零，两功率相加

随机相位的情形：$F = F_0 + F_0 + 2F_0\langle\cos\delta\rangle$。只要在观测时标内 $\delta$ 遍历 $0 \sim 2\pi$ 且分布均匀，交叉项消失，$F = 2F_0$



### 弹簧振子的引力波（选做）

两个质量为 $m_1, m_2$ 的质点由一根轻弹簧连接，沿 $z$ 轴运动，系统质心静止。弹簧的平衡长度为 $d_0 > 0$、劲度系数为 $k$，相对分离为

\[
d(t) = d_0 + a\cos\Omega t, \qquad 0 < a < d_0, \qquad \Omega^2 = \frac{k}{\mu}, \qquad \mu = \frac{m_1m_2}{m_1 + m_2}.
\]

两质点间的自引力相对弹力可忽略。系统孤立且作慢运动。取 $a\Omega \ll c$、$\Omega d_0 \ll c$，并使弹性内能相对 $m_1c^2$, $m_2c^2$ 很小。在领先质量四极阶用两质点的静质量计算 $Q_{ij}$，弹簧负责系统内的应力和动量交换。辐射反作用在一个振动周期内可忽略。

观察者位于波区，距离 $r \gg c/\Omega$，方向为 $(\theta, \phi)$，偏振基取通常的球坐标单位矢量 $(e_\theta, e_\phi)$，并定义

\[
e_+ = e_\theta \otimes e_\theta - e_\phi \otimes e_\phi, \qquad e_\times = e_\theta \otimes e_\phi + e_\phi \otimes e_\theta, \qquad h_A = \frac{1}{2}e^{ij}_A h^{\mathrm{TT}}_{ij}.
\]

(a) (3分) 写出两质点在质心系中的位置及完整的 $Q_{ij}(t)$，说明单独取其中一个质点为什么不足以描述本题的孤立辐射源。

质心系中（$M = m_1+m_2$，相对分离沿 $z$ 轴）
\[
\mathbf{r}_1 = -\frac{m_2}{M}\,d\,\hat{z}, \quad \mathbf{r}_2 = +\frac{m_1}{M}\,d\,\hat{z} 
\]
\[
Q_{ij} = \sum_a m_a\left(r_{ai}r_{aj} - \frac{1}{3}r_a^{2}\delta_{ij}\right)
= \frac{m_1m_2^{2} + m_2m_1^{2}}{M^{2}}\,d^{2}\left(\hat{z}_i\hat{z}_j - \frac{1}{3}\delta_{ij}\right)
= \mu d^{2}\left(\hat{z}_i\hat{z}_j - \frac{1}{3}\delta_{ij}\right)
\]
即 $Q_{zz} = \frac{2}{3}\mu d^{2}$、$Q_{xx} = Q_{yy} = -\frac{1}{3}\mu d^{2}$，其余分量为零。

单独取一个质点不够的原因是孤立源的辐射由整个质量分布的总四极矩决定，两个质点都贡献。只用其中一个质点会得到 $m_1(m_2d/M)^{2} = \mu^{2}d^{2}/m_1$ 这样的量，缺少另一个质点的部分。



(b) (4分) 用四极矩公式求 $h_+(t, r, \theta, \phi)$ 与 $h_\times(t, r, \theta, \phi)$，保留 $d(t)^2$ 中的全部时间依赖。列出出现的两个频率及其振幅之比，判断在 $a/d_0 \ll 1$ 时哪个分量占主导。若只保留振幅 $a$ 的一次项，会丢失哪一部分？

对 $Q_{ij} = f(t)\left(\hat{z}_i\hat{z}_j - \delta_{ij}/3\right)$（$f = \mu d^{2}$）作 TT 投影
\[
(\Lambda \hat{z}\hat{z})_{\theta\theta} = \frac{1}{2}\sin^{2}\theta, \quad
(\Lambda \hat{z}\hat{z})_{\phi\phi} = -\frac{1}{2}\sin^{2}\theta, \quad
(\Lambda \hat{z}\hat{z})_{\theta\phi} = 0
\]
迹的部分被 $\Lambda$ 消掉，所以 $-\delta_{ij}/3$ 不出现。于是
\[
h^{\mathrm{TT}}_{ij} = \frac{2G}{c^{4}r}(\Lambda Q)_{ij}
\;\Longrightarrow\;
h_+ = \frac{1}{2}\left[h_{\theta\theta} - h_{\phi\phi}\right] = \frac{G}{c^{4}r}\,f''(t - r/c)\,\sin^{2}\theta
\]
\[
h_+ = \frac{G\mu}{c^{4}r}\,\frac{\mathrm{d}^{2}}{\mathrm{d}t^{2}}\left[d(t)^{2}\right]\sin^{2}\theta,
\quad h_\times = 0
\]
$h_\times = 0$ 是因为源绕 $z$ 轴对称，只激发 $e_+$ 模式。保留 $d(t)^{2}$ 的全部时间依赖得到

\[
d^{2} = d_0^{2} + \frac{a^{2}}{2} + 2d_0a\cos\Omega t + \frac{a^{2}}{2}\cos 2\Omega t
\]
\[
\frac{\mathrm{d}^{2}}{\mathrm{d}t^{2}}\left(d^{2}\right) = -2d_0a\Omega^{2}\cos\Omega t - 2a^{2}\Omega^{2}\cos 2\Omega t
\]
\[
h_+ = -\frac{2G\mu\Omega^{2}a}{c^{4}r}\sin^{2}\theta\left[d_0\cos\Omega(t - r/c) + a\cos 2\Omega(t - r/c)\right]
\]
两个频率是 $\Omega$ 与 $2\Omega$，振幅比
\[
\frac{A_{2\Omega}}{A_{\Omega}} = \frac{a}{d_0}
\]
$a/d_0 \ll 1$ 时 $\Omega$ 分量主导。

若只保留振幅 $a$ 的一次项：丢掉 $d^{2}$ 中的 $a^{2}/2$ 常数与 $(a^{2}/2)\cos 2\Omega t$，也就是丢掉二次谐波 $2\Omega$ 分量，以及四极矩的一个常数偏移。二次谐波虽小 $a/d_0$ 倍，却是这个源唯一的非刚性特征。



(c) (3分) 求周期平均总功率，并将两个谐波的贡献分别写出。由 $E_{\mathrm{osc}} = \frac{1}{2}ka^2$ 估计 $E_{\mathrm{osc}}/F$，说明它与瞬时振幅衰减时标 $a/|\dot{a}|$ 的关系，并写出忽略单周期辐射反作用需要满足的条件。

$Q_{ij}$ 的无迹形式给出 $Q^{(3)}_{ij}Q^{(3)}_{ij} = \frac{2}{3}\left[\frac{\mathrm{d}^{3}}{\mathrm{d}t^{3}}(d^{2})\right]^{2}$，所以
\[
F = \frac{G}{5c^{5}}\left\langle Q^{(3)}_{ij}Q^{(3)}_{ij}\right\rangle
= \frac{2G\mu^{2}}{15c^{5}}\left\langle \left[\frac{\mathrm{d}^{3}}{\mathrm{d}t^{3}}(d^{2})\right]^{2}\right\rangle
\]
\[
\frac{\mathrm{d}^{3}}{\mathrm{d}t^{3}}\left(d^{2}\right) = 2d_0a\Omega^{3}\sin\Omega t + 4a^{2}\Omega^{3}\sin 2\Omega t
\]
\[
\left\langle\left[\frac{\mathrm{d}^{3}}{\mathrm{d}t^{3}}(d^{2})\right]^{2}\right\rangle
= \Omega^{6}\left(2d_0^{2}a^{2} + 8a^{4}\right)
\]
其中交叉项 $\langle \sin\Omega t\,\sin 2\Omega t\rangle = 0$。因此
\[
F = \frac{4G\mu^{2}\Omega^{6}}{15c^{5}}\left(d_0^{2}a^{2} + 4a^{4}\right) = F_{\Omega} + F_{2\Omega}
\]
\[
F_{\Omega} = \frac{4G\mu^{2}\Omega^{6}d_0^{2}a^{2}}{15c^{5}}, \quad
F_{2\Omega} = \frac{16G\mu^{2}\Omega^{6}a^{4}}{15c^{5}}, \quad
\frac{F_{2\Omega}}{F_{\Omega}} = 4\left(\frac{a}{d_0}\right)^{2}
\]

由 $E_{\mathrm{osc}} = \frac{1}{2}ka^{2} = \frac{1}{2}\mu\Omega^{2}a^{2}$
\[
\frac{E_{\mathrm{osc}}}{F} = \frac{15c^{5}}{8G\mu\Omega^{4}\left(d_0^{2} + 4a^{2}\right)}
\approx \frac{15c^{5}}{8G\mu\Omega^{4}d_0^{2}} \quad (a \ll d_0)
\]
能量守恒要求 $\mathrm{d}E_{\mathrm{osc}}/\mathrm{d}t = \mu\Omega^{2}a\dot{a} = -F$，所以
\[
\dot{a} = -\frac{F}{\mu\Omega^{2}a}, \quad
\frac{a}{|\dot{a}|} = \frac{\mu\Omega^{2}a^{2}}{F} = \frac{2E_{\mathrm{osc}}}{F}
\]
即 $a/|\dot{a}|$ 是 $E_{\mathrm{osc}}/F$ 的两倍。忽略单周期辐射反作用的条件是振幅在一个周期内的相对变化远小于 $1$

\[
\frac{|\dot{a}|}{a}\cdot\frac{2\pi}{\Omega} = \frac{\pi F}{E_{\mathrm{osc}}\Omega} \ll 1
\]
即 $\frac{E_{\rm osc}}{F} \gg \frac{\pi}{\Omega}$ 
\[
\frac{15c^{5}}{8G\mu\Omega^{4}d_0^{2}} \gg \frac{\pi}{\Omega}
\]

\[
\Omega \ll \left(\frac{15c^{5}}{8G\pi \mu d_0^{2}}\right)^{1/3}
\]



## 第四次作业

### 约定与要求

> 第六章、第八章及探测器物理专题讲座。第 1–4 题必做（70 分），第 5 题选做（20 分）。可引用讲义中的通式，请写出关键推导。数值积分须附程序或算法说明，并通过加密网格或收紧容限检查结果。沿用第八章的傅里叶变换与单边谱约定：

\[
\tilde{x}(f)=\int_{-\infty}^{\infty}x(t)e^{2\pi i f t}\,\mathrm{d}t,\qquad
(a|b)=4\operatorname{Re}\int_{\mathcal{B}}\frac{\tilde{a}^*(f)\tilde{b}(f)}{S_n(f)}\,\mathrm{d}f,
\]

其中 $\mathcal{B}$ 为正频率分析频带，$S_n(f)>0$ 为噪声的真实单边功率谱密度。

### 噪声谱估错了，匹配滤波会损失多少信噪比？

设 $d=h+n$，$h$ 已知，$n$ 为零均值平稳噪声。用给定的估计谱 $\hat{S}_n>0$ 构造统计量

\[
X=4\operatorname{Re}\int_{\mathcal{B}}\frac{\tilde{h}^*\tilde{d}}{\hat{S}_n}\,\mathrm{d}f,\qquad
\rho_X=\frac{\langle X\rangle_{h+n}-\langle X\rangle_n}{\sqrt{\operatorname{Var}_n X}}.
\]

(a)（4分）用真实谱求 $\operatorname{Var}_n X$，证明 $\rho_X\le\rho_{\mathrm{opt}}=\sqrt{(h|h)}$。给出取等条件，并说明若 $\hat{S}_n=2S_n$ 在全频带成立，实际信噪比是否改变。

由于噪声为零均值，在纯噪声假设下有

\[
\langle X\rangle_n = 4\operatorname{Re}\int_{\mathcal{B}}\frac{\tilde{h}^*(f)\langle\tilde{n}(f)\rangle}{\hat{S}_n(f)}\,\mathrm{d}f = 0,
\]

因此 $\operatorname{Var}_n X = \langle X^2\rangle_n$。将实部写成 $2\operatorname{Re} z = z + z^*$ 并展开得

\[
\langle X^2\rangle_n = 4\left\langle\int_{\mathcal{B}}\mathrm{d}f\int_{\mathcal{B}}\mathrm{d}f'\,\frac{\big(\tilde{h}^*(f)\tilde{n}(f)+\tilde{h}(f)\tilde{n}^*(f)\big)\big(\tilde{h}^*(f')\tilde{n}(f')+\tilde{h}(f')\tilde{n}^*(f')\big)}{\hat{S}_n(f)\hat{S}_n(f')}\right\rangle.
\]

在正频率分析频带 $\mathcal{B}\subset(0,\infty)$ 上，平稳实噪声满足

\[
\langle\tilde{n}(f)\tilde{n}^*(f')\rangle = \frac{1}{2}S_n(f)\delta(f-f'),\qquad
\langle\tilde{n}(f)\tilde{n}(f')\rangle = \langle\tilde{n}(f)\tilde{n}^*(-f')\rangle = 0,
\]

其中第二个等式在 $f,f'>0$ 时因 $f+f'>0$ 严格成立。代入上式并利用 $\delta(f-f')$ 积分得到

\[
\operatorname{Var}_n X = 4\int_{\mathcal{B}}\mathrm{d}f\int_{\mathcal{B}}\mathrm{d}f'\,\frac{\frac{1}{2}\tilde{h}^*(f)\tilde{h}(f')S_n(f)\delta(f-f') + \mathrm{c.c.}}{\hat{S}_n(f)\hat{S}_n(f')} = 4\int_{\mathcal{B}}\frac{|\tilde{h}(f)|^2 S_n(f)}{\hat{S}_n(f)^2}\,\mathrm{d}f.
\]

在含信号假设 $d=h+n$ 下，均值之差为

\[
\langle X\rangle_{h+n} - \langle X\rangle_n = 4\operatorname{Re}\int_{\mathcal{B}}\frac{\tilde{h}^*(f)\tilde{h}(f)}{\hat{S}_n(f)}\,\mathrm{d}f = 4\int_{\mathcal{B}}\frac{|\tilde{h}(f)|^2}{\hat{S}_n(f)}\,\mathrm{d}f.
\]

记权重 $w(f) = S_n(f)/\hat{S}_n(f) > 0$，利用真实谱内积 $(a|b)$ 可将 $\rho_X$ 改写为

\[
\rho_X = \frac{\langle X\rangle_{h+n}-\langle X\rangle_n}{\sqrt{\operatorname{Var}_n X}} = \frac{(h\mid wh)}{\sqrt{(wh\mid wh)}}.
\]

由 Cauchy–Schwarz 不等式 $(h\mid wh)\le\sqrt{(h|h)}\sqrt{(wh\mid wh)}$，即得

\[
\rho_X \le \sqrt{(h|h)} = \rho_{\mathrm{opt}}.
\]

取等条件为 $h$ 与 $wh$ 在真实谱内积意义下正比例共线，即在 $\tilde{h}(f)\ne 0$ 的频段上存在常数 $\alpha>0$ 使得 $\hat{S}_n(f)=\alpha S_n(f)$（几乎处处成立）。若 $\hat{S}_n=2S_n$ 在全频带成立，对应 $\alpha=2$，分子与 $\sqrt{\operatorname{Var}_n X}$ 同时变为原来的 $1/2$，实际信噪比不变，仍有 $\rho_X=\rho_{\mathrm{opt}}$。



(b)（3分）将 $\mathcal{B}$ 分为低、高两个频段。低频段贡献了 $\rho_{\mathrm{opt}}^2$ 的比例 $r$，该段 $\hat{S}_n=4S_n$，高频段 $\hat{S}_n=S_n$。求 $\rho_X/\rho_{\mathrm{opt}}$ 关于 $r$ 的表达式。

将内积按低频段 $\ell$ 与高频段 $h$ 拆分为 $(a|b)=(a|b)_\ell+(a|b)_h$。低频段有 $w=1/4$ 且 $(h|h)_\ell=r(h|h)$，高频段有 $w=1$ 且 $(h|h)_h=(1-r)(h|h)$。代入 (a) 的表达式得到

\[
\frac{\rho_X}{\rho_{\mathrm{opt}}} = \frac{(h\mid wh)}{\sqrt{(h|h)\,(wh\mid wh)}} = \frac{\frac{1}{4}(h|h)_\ell + (h|h)_h}{\sqrt{(h|h)\left[\frac{1}{16}(h|h)_\ell + (h|h)_h\right]}} = \frac{1-\frac{3}{4}r}{\sqrt{1-\frac{15}{16}r}}.
\]



(c)（3分）求 $1-\rho_X/\rho_{\mathrm{opt}}$ 的最大值及相应的 $r$。解释为何 $r=0$ 和 $r=1$ 时损失相同。

记损失函数

\[
f(r) = 1 - \frac{\rho_X}{\rho_{\mathrm{opt}}} = 1 - \frac{1-\frac{3}{4}r}{\sqrt{1-\frac{15}{16}r}},\qquad r\in[0,1].
\]

对 $r$ 求导并令 $f'(r)=0$：

\[
-\frac{-\frac{3}{4}\sqrt{1-\frac{15}{16}r} - \left(1-\frac{3}{4}r\right)\cdot\frac{1}{2}\cdot\frac{-\frac{15}{16}}{\sqrt{1-\frac{15}{16}r}}}{1-\frac{15}{16}r} = 0,
\]

化简得

\[
\frac{15}{32}\left(1-\frac{3}{4}r\right) = \frac{3}{4}\left(1-\frac{15}{16}r\right) \;\Longleftrightarrow\; 5\left(1-\frac{3}{4}r\right) = 8\left(1-\frac{15}{16}r\right) \;\Longleftrightarrow\; \frac{15}{4}r = 3,
\]

解得 $r = \frac{4}{5} = 0.8$。边界值满足 $f(0)=f(1)=0$，而内部 $f(r)\ge 0$，故在 $r=\frac{4}{5}$ 处取得最大值

\[
\left(1-\frac{\rho_X}{\rho_{\mathrm{opt}}}\right)_{\max} = f\!\left(\frac{4}{5}\right) = 1 - \frac{1-\frac{3}{5}}{\sqrt{1-\frac{3}{4}}} = 1 - \frac{2/5}{1/2} = \frac{1}{5} = 0.2.
\]

当 $r=0$ 时信号全部位于高频段，有 $\hat{S}_n=S_n$；当 $r=1$ 时信号全部位于低频段，有 $\hat{S}_n=4S_n$。两种情形下估计谱在信号支撑集上均与真实谱成固定正常数比例，由 (a) 的缩放不变性可知 $\rho_X=\rho_{\mathrm{opt}}$，损失均为 $0$。



### 双中子星旋近的信噪比与啁啾质量测量

一对中子星沿准圆轨道旋近，两星均无自旋，质量各为 $1.3M_\odot$，距离 $D=30\,\mathrm{Mpc}$。视线在轨道平面内，即与轨道角动量夹角 $\iota=\pi/2$。取单台探测器的天线因子 $F_+=1$、$F_\times=0$。忽略红移和潮汐效应。取 $\mathcal{B}=[20,1000]\,\mathrm{Hz}$，令 $x=f/(245.4\,\mathrm{Hz})$，探测器噪声谱取为

\[
S_n(f)=10^{-48}\,\mathrm{Hz}^{-1}\left[0.0152x^{-4}+0.2935x^{-9/4}+2.7951x^{3/2}-6.508x^{3/4}+17.7622\right].
\]

(a)（5分）用第六章的领先阶驻相近似写出 $\tilde{h}_{\det}(f)$ 的振幅和相位，计算啁啾质量 $\mathcal{M}$ 及 $|\tilde{h}_{\det}(100\,\mathrm{Hz})|$。若仅将倾角改为 $\iota=0$，振幅改变多少？

由第六章领先阶驻相近似并恢复 SI 单位，正频率处两偏振波形为

\[
\tilde{h}_+(f) \simeq q_+\mathcal{A}_0 f^{-7/6}e^{i\Psi(f)},\qquad
\tilde{h}_\times(f) \simeq iq_\times\mathcal{A}_0 f^{-7/6}e^{i\Psi(f)},
\]

其中几何因子、振幅系数与相位分别为

\[
q_+ = \frac{1+\cos^2\iota}{2},\qquad q_\times = \cos\iota,\qquad
\mathcal{A}_0 = \sqrt{\frac{5}{24}}\,\pi^{-2/3}\,\frac{c}{D}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/6},
\]

\[
\Psi(f) = 2\pi f t_c - \varphi_c - \frac{\pi}{4} + \frac{3}{128}\left(\frac{\pi G\mathcal{M}f}{c^3}\right)^{-5/3}.
\]

传播时间 $D/c$ 已吸收进形式并合时刻 $t_c$。本题 $\iota=\pi/2$ 给出 $q_+=1/2$、$q_\times=0$，结合 $F_+=1$、$F_\times=0$，探测器记录的标量响应为

\[
\tilde{h}_{\det}(f) = F_+\tilde{h}_+(f) + F_\times\tilde{h}_\times(f) = \frac{1}{4}\sqrt{\frac{5}{6}}\,\pi^{-2/3}\,\frac{c}{D}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/6} f^{-7/6}e^{i\Psi(f)}.
\]

由 $m_1=m_2=1.3M_\odot$ 得总质量 $M=2.6M_\odot$、对称质量比 $\eta=m_1m_2/M^2=1/4$，因此啁啾质量为

\[
\mathcal{M} = \eta^{3/5}M = 2.6\times\left(\frac{1}{4}\right)^{3/5}M_\odot = 1.1317\,M_\odot \approx 1.132\,M_\odot.
\]

代入 $G\mathcal{M}/c^3=5.57425\times10^{-6}\,\mathrm{s}$、$D/c=3.08781\times10^{15}\,\mathrm{s}$，得到振幅系数 $\mathcal{A}_{\det}=\frac{1}{2}\mathcal{A}_0=1.4424\times10^{-21}\,\mathrm{s}^{-1/6}$，在 $f=100\,\mathrm{Hz}$ 处

\[
|\tilde{h}_{\det}(100\,\mathrm{Hz})| = \mathcal{A}_{\det}\,(100\,\mathrm{Hz})^{-7/6} = 6.695\times10^{-24}\,\mathrm{Hz}^{-1}.
\]

若仅将倾角改为 $\iota=0$，则 $q_+$ 由 $1/2$ 增大为 $1$，$q_\times$ 由 $0$ 增大为 $1$。由于探测器天线因子为 $F_+=1$、$F_\times=0$，只响应 $+$ 偏振分量，因此 $|\tilde{h}_{\det}(f)|$ 变为原来的 $2$ 倍。



(b)（7分）计算 $\rho_{\mathrm{opt}}$。以 $150\,\mathrm{Hz}$ 为分界，按第 1 题 (b) 的设定求 $r$ 和 $\rho_X$。将所得的信噪比损失与第 1 题的最大损失作比较，保留三位有效数字。

数值计算与收敛性检验程序见同目录下的 `rho_opt.nb`

\[
\rho_{\mathrm{opt}} = \sqrt{4\int_{20}^{1000}\frac{\mathcal{A}_{\det}^2 f^{-7/3}}{S_n(f)}\,\mathrm{d}f} = 49.154 \approx 49.2.
\]

以 $150\,\mathrm{Hz}$ 为分界，低频段 $[20,150]\,\mathrm{Hz}$ 贡献的比例为

\[
r = \frac{4\int_{20}^{150}|\tilde{h}_{\det}(f)|^2/S_n(f)\,\mathrm{d}f}{\rho_{\mathrm{opt}}^2} = 0.80007 \approx 0.800.
\]

在低频段 $\hat{S}_n=4S_n$、高频段 $\hat{S}_n=S_n$ 的设定下，直接数值积分与第 1(b) 题解析式均给出

\[
\rho_X = \frac{4\int_{20}^{1000}|\tilde{h}_{\det}(f)|^2/\hat{S}_n(f)\,\mathrm{d}f}{\sqrt{4\int_{20}^{1000}|\tilde{h}_{\det}(f)|^2 S_n(f)/\hat{S}_n(f)^2\,\mathrm{d}f}} = 39.324 \approx 39.3,\qquad
\frac{\rho_X}{\rho_{\mathrm{opt}}} = 0.80000 \approx 0.800.
\]

对应的信噪比损失为 $1-\rho_X/\rho_{\mathrm{opt}}=0.200$。因为 $r=0.80007$ 几乎恰好落在第 1(c) 题的最大损失点 $r=4/5=0.800$ 上，本次损失与第 1 题的最大损失 $1/5=0.200$ 在三位有效数字下完全一致。



(c)（10分）暂时固定并合时刻 $t_c$ 和相位 $\varphi_c$，只拟合 $\ln(\mathcal{M}/M_\odot)$ 和 $\ln(D/\mathrm{Mpc})$。写出两个波形导数，用真实谱构造 Fisher 矩阵并由其逆求 $\sigma_{\mathcal{M}}/\mathcal{M}$ 和 $\sigma_D/D$。对质量求导时保留振幅和相位两项。

记 $\lambda_1=\ln(\mathcal{M}/M_\odot)$、$\lambda_2=\ln(D/\mathrm{Mpc})$。对 $\tilde{h}_{\det}(f)$ 求偏导并保留振幅和相位两项：

\[
\frac{\partial\tilde{h}_{\det}}{\partial\ln\mathcal{M}} = \left[\frac{5}{6} - \frac{5i}{128}\left(\frac{\pi G\mathcal{M}f}{c^3}\right)^{-5/3}\right]\tilde{h}_{\det}(f),\qquad
\frac{\partial\tilde{h}_{\det}}{\partial\ln D} = -\tilde{h}_{\det}(f).
\]

由 $\Gamma_{ij}=(\partial_i h\mid\partial_j h)$ 构造 $2\times2$ Fisher 矩阵（交叉虚部在取实部时消去）：

\[
\Gamma_{11} = 4\int_{20}^{1000}\frac{|\tilde{h}_{\det}(f)|^2}{S_n(f)}\left[\frac{25}{36}+\frac{25}{16384}\left(\frac{\pi G\mathcal{M}f}{c^3}\right)^{-10/3}\right]\mathrm{d}f,
\]

\[
\Gamma_{12} = \Gamma_{21} = -\frac{5}{6}\cdot 4\int_{20}^{1000}\frac{|\tilde{h}_{\det}(f)|^2}{S_n(f)}\,\mathrm{d}f = -\frac{5}{6}\rho_{\mathrm{opt}}^2,\qquad
\Gamma_{22} = 4\int_{20}^{1000}\frac{|\tilde{h}_{\det}(f)|^2}{S_n(f)}\,\mathrm{d}f = \rho_{\mathrm{opt}}^2.
\]

其中 $\Gamma_{11}$ 的振幅项仅贡献 $1677.89$，而相位项贡献 $9.4807\times10^{10}$，比振幅项大 $5.650\times10^7$ 倍。数值积分及其逆矩阵为

\[
\Gamma^{(2)} = \begin{pmatrix} 9.4807\times10^{10} & -2013.464 \\ -2013.464 & 2416.157 \end{pmatrix},\qquad
\left(\Gamma^{(2)}\right)^{-1} = \begin{pmatrix} 1.0548\times10^{-11} & 8.7898\times10^{-12} \\ 8.7898\times10^{-12} & 4.1388\times10^{-4} \end{pmatrix}.
\]

由此得到两个相对误差

\[
\frac{\sigma_{\mathcal{M}}}{\mathcal{M}} = \sqrt{\left(\Gamma^{(2)}\right)^{-1}_{11}} = 3.248\times10^{-6},\qquad
\frac{\sigma_D}{D} = \sqrt{\left(\Gamma^{(2)}\right)^{-1}_{22}} = 2.034\times10^{-2}.
\]



(d)（8分）将 $t_c$, $\varphi_c$ 也作为待估参数，重新求上述两项边缘化误差。再将频带下限提高到 $40\,\mathrm{Hz}$，比较 $\rho_{\mathrm{opt}}$ 与四参数拟合的 $\sigma_{\mathcal{M}}/\mathcal{M}$ 各自变化的倍数。结合相位导数的频率依赖，解释为何两者对低频数据的敏感程度不同。

>  可取 $GM_\odot/c^3=4.92549\times10^{-6}\,\mathrm{s}$，$1\,\mathrm{Mpc}/c=1.02927\times10^{14}\,\mathrm{s}$。所有积分上下限均与参数无关。

取参数顺序 $\big(\ln(\mathcal{M}/M_\odot),\,\ln(D/\mathrm{Mpc}),\,t_c,\,\varphi_c\big)$，补充导数

\[
\frac{\partial\tilde{h}_{\det}}{\partial t_c} = 2\pi i f\,\tilde{h}_{\det}(f),\qquad
\frac{\partial\tilde{h}_{\det}}{\partial\varphi_c} = -i\,\tilde{h}_{\det}(f).
\]

因 $\partial_{\ln D}\tilde{h}_{\det}$ 与 $\partial_{t_c}\tilde{h}_{\det}$、$\partial_{\varphi_c}\tilde{h}_{\det}$ 的比值为纯虚数，故 $\Gamma_{23}=\Gamma_{24}=0$。在 $[20,1000]\,\mathrm{Hz}$ 下数值计算得完整 $4\times4$ Fisher 矩阵

\[
\Gamma^{(4)} = \begin{pmatrix}
9.481\times10^{10} & -2013.464 & -3.075\times10^{9} & 1.042\times10^{7} \\
-2013.464 & 2416.157 & 0 & 0 \\
-3.075\times10^{9} & 0 & 2.635\times10^{9} & -1.711\times10^{6} \\
1.042\times10^{7} & 0 & -1.711\times10^{6} & 2416.157
\end{pmatrix}.
\]

求逆得到边缘化误差（同时有 $\sigma_{t_c}=3.081\times10^{-5}\,\mathrm{s}$、$\sigma_{\varphi_c}=4.352\times10^{-2}\,\mathrm{rad}$）

\[
\frac{\sigma_{\mathcal{M}}}{\mathcal{M}} = 5.208\times10^{-6},\qquad
\frac{\sigma_D}{D} = 2.034\times10^{-2}.
\]

将频带下限提高到 $40\,\mathrm{Hz}$ 后，重新积分并求逆得到

\[
\rho_{\mathrm{opt}}^{40} = 43.938,\qquad
\left(\frac{\sigma_{\mathcal{M}}}{\mathcal{M}}\right)^{40} = 1.545\times10^{-5},\qquad
\left(\frac{\sigma_D}{D}\right)^{40} = 2.276\times10^{-2}.
\]

两者相对 $[20,1000]\,\mathrm{Hz}$ 结果的变化倍数为

\[
\frac{\rho_{\mathrm{opt}}^{40}}{\rho_{\mathrm{opt}}^{20}} = 0.894,\qquad
\frac{(\sigma_{\mathcal{M}}/\mathcal{M})^{40}}{(\sigma_{\mathcal{M}}/\mathcal{M})^{20}} = 2.967.
\]

两者对低频数据敏感程度不同的原因来自两方面。第一，$\rho_{\mathrm{opt}}^2$ 的被积函数权重为 $|\tilde{h}_{\det}|^2/S_n\propto f^{-7/3}/S_n$，而质量参数的信息主要由相位导数 $\partial_{\ln\mathcal{M}}\Psi\propto f^{-5/3}$ 提供，它在 $\Gamma_{11}$ 中额外引入了 $f^{-10/3}$ 的强低频权重，使总权重变为 $f^{-17/3}/S_n$；去掉 $[20,40]\,\mathrm{Hz}$ 后，$\rho_{\mathrm{opt}}^2$ 仅下降 $20.1\%$（，而 $\Gamma_{11}$ 下降为原来的 $1/5.261$，单独由 $1/\sqrt{\Gamma_{11}}$ 给出的误差就放大了 $2.294$ 倍。第二，失去低频段的长期相位演化后，幂律项 $f^{-5/3}$ 与 $t_c$ 对应的线性项 $f$ 以及 $\varphi_c$ 对应的常数项在窄频带内更难区分，参数相关性增强，使边缘化放大因子 $\sqrt{(\Gamma^{-1})_{11}\Gamma_{11}}$ 从 $1.604$ 增大到 $2.074$。两个因素相乘恰给出 $2.294\times1.294=2.967$ 倍。



### 从探测器数据中扣除相关噪声

两个零均值、联合平稳的实过程 $u,v$ 分别表示主通道和辅助通道的噪声。按第八章约定，互谱中复共轭作用在第一个量上。对 $f>0$，

\[
S_{uv}(f)=\lim_{T\to\infty}\frac{2}{T}\big\langle \tilde{u}_T^*(f)\tilde{v}_T(f)\big\rangle,\qquad S_u=S_{uu}>0,\quad S_v=S_{vv}>0,
\]

其中下标 $T$ 表示时长为 $T$ 的数据段。允许离线滤波，各频率的复权重满足 $W(-f)=W^*(f)$。

(a)（3分）从定义推导 $S_{u+v}$。如果 $S_{uv}$ 是非零纯虚数，直接将两路相加时，互谱对总功率有无贡献？能否据此断言两个过程在所有时延下均不相关？

对 $f>0$，由互谱定义展开

\[
S_{u+v}(f) = \lim_{T\to\infty}\frac{2}{T}\left\langle\big(\tilde{u}_T^*(f)+\tilde{v}_T^*(f)\big)\big(\tilde{u}_T(f)+\tilde{v}_T(f)\big)\right\rangle = S_u(f) + S_v(f) + S_{uv}(f) + S_{vu}(f).
\]

因为 $S_{vu}(f)=S_{uv}^*(f)$，所以

\[
S_{u+v}(f) = S_u(f) + S_v(f) + 2\operatorname{Re} S_{uv}(f).
\]

如果 $S_{uv}$ 是非零纯虚数，则 $S_{uv}+S_{vu}=2\operatorname{Re}S_{uv}=0$，直接将两路相加时互谱对总功率没有贡献。

但不能据此断言两个过程在所有时延下均不相关。

记 $S_{uv}(f)=iF(f)$，由实过程的共轭对称性 $\tilde{u}_T(-f)=\tilde{u}_T^*(f)$、$\tilde{v}_T(-f)=\tilde{v}_T^*(f)$ 可知 $S_{uv}(-f)=S_{uv}^*(f)=-S_{uv}(f)$，即 $F(-f)=-F(f)$ 为奇函数。由  Wiener–Khintchine 定理
\[
C_{uv}(\tau) = \langle u(t)v(t+\tau)\rangle = \operatorname{Re}\int_0^\infty S_{uv}(f)e^{-2\pi i f\tau}\,\mathrm{d}f = \int_0^\infty F(f)\sin(2\pi f\tau)\,\mathrm{d}f.
\]

在 $\tau=0$ 时确有 $C_{uv}(0)=0$；而在 $\tau\ne 0$ 时，由于 $F(f)\not\equiv 0$，该正弦变换一般非零，两个过程在非零时延下仍可能存在相关。



(b)（4分）对 $\tilde{r}=\tilde{u}-W\tilde{v}$，求使 $S_r$ 最小的 $W$，并用平方相干度 $\gamma^2=|S_{uv}|^2/(S_uS_v)$ 写出 $S_{r,\min}/S_u$。若只允许实权重，纯虚互谱还能用于降低噪声吗？

残差的单边功率谱密度为

\[
S_r = \lim_{T\to\infty}\frac{2}{T}\left\langle(\tilde{u}_T^*-W^*\tilde{v}_T^*)(\tilde{u}_T-W\tilde{v}_T)\right\rangle = S_u - W^*S_{vu} - WS_{uv} + |W|^2 S_v.
\]

利用 $S_{vu}=S_{uv}^*$ 对复数 $W$ 配方

\[
S_r = S_v\left|W - \frac{S_{uv}^*}{S_v}\right|^2 + S_u - \frac{|S_{uv}|^2}{S_v}.
\]

第一项非负且仅在 $W=S_{uv}^*/S_v$ 处取零，故唯一最优复权重为

\[
W_{\mathrm{opt}}(f) = \frac{S_{uv}^*(f)}{S_v(f)},
\]

它也自动满足 $W_{\mathrm{opt}}(-f)=W_{\mathrm{opt}}^*(f)$。用平方相干度 $\gamma^2=|S_{uv}|^2/(S_uS_v)$ 表示最小残差谱之比

\[
\frac{S_{r,\min}}{S_u} = 1 - \gamma^2.
\]

若只允许实权重 $W\in\mathbb{R}$，在 $S_{uv}$ 为纯虚数时 $W^*S_{vu}+WS_{uv}=2W\operatorname{Re}S_{uv}=0$，于是

\[
S_r = S_u + W^2 S_v \ge S_u
\]

（仅在 $W=0$ 时取等），因此实权重不能利用纯虚互谱降低噪声。



(c)（3分）在一个窄频带内，$S_u=S_v=S_0$，$S_{uv}=0.8iS_0$。主通道为 $\tilde{h}+\tilde{u}$，辅助通道却混入了信号，输出为 $i\tilde{h}/2+\tilde{v}$。仍用 (b) 的最优复权重相减。求信号振幅和噪声振幅谱密度各自变为原来的几倍。该频带内的信噪比提高了吗？

由 (b) 得最优复权重为

\[
W_{\mathrm{opt}} = \frac{S_{uv}^*}{S_v} = \frac{-0.8iS_0}{S_0} = -0.8i.
\]

相减后的输出为

\[
(\tilde{h}+\tilde{u}) - (-0.8i)\left(\frac{i}{2}\tilde{h}+\tilde{v}\right) = (1-0.4)\tilde{h} + \tilde{u} + 0.8i\tilde{v} = 0.6\tilde{h} + \tilde{u} + 0.8i\tilde{v}.
\]

信号振幅由 $\tilde{h}$ 变为 $0.6\tilde{h}$，即变为原来的 $0.6$ 倍。残差噪声的功率谱密度为

\[
S_r = S_u - \frac{|S_{uv}|^2}{S_v} = S_0 - 0.64S_0 = 0.36S_0,
\]

因此噪声振幅谱密度 $\sqrt{S_r}=\sqrt{0.36S_0}=0.6\sqrt{S_0}$，也变为原来的 $0.6$ 倍。该频带内的信噪比 $\propto |\tilde{h}_{\mathrm{out}}|/\sqrt{S_r}$ 变为原来的 $0.6/0.6=1$ 倍，没有提高。



### 干涉仪的量子噪声与读出方式

提高激光功率能否同时改善低频和高频的灵敏度？考虑一个理想、无损的干涉仪，忽略经典噪声和臂腔的频率响应。臂长 $L=4\,\mathrm{km}$，四面镜子的质量均为 $M=40\,\mathrm{kg}$。以 $Lh$ 表示引力波引起的两臂长度差，差模有效质量为 $\mu=M/4$。设 $\Omega=2\pi f$，等效应变噪声为

\[
\tilde{n}_h=\frac{1}{L}\left(\tilde{Z}-\frac{\tilde{F}}{\mu\Omega^2}\right),
\]

其中 $Z$ 是折算到位移的读出噪声，$F$ 是辐射压力涨落产生的反作用力。下文均用每赫兹的单边对称化谱，互谱取实数，满足 $S_{ZZ}S_{FF}-S_{ZF}^2\ge\hbar^2$。令 $p=P/P_0>0$ 为光功率与参考功率之比，$f_0=100\,\mathrm{Hz}$，$K_0=\mu(2\pi f_0)^2$。对通常的相位读出，$Z=Z_0$ 为散粒噪声，且有

\[
S_{Z_0Z_0}=\frac{\hbar}{pK_0},\qquad S_{FF}=\hbar pK_0,\qquad S_{Z_0F}=0.
\]

(a)（5分）写出应变噪声功率谱 $S_h=S_{n_hn_h}$。在给定 $f$ 处调节 $p$，求最优功率比和噪声下限 $S_h^{\mathrm{SQL}}(f)$，即标准量子极限。说明此时两项噪声的贡献有何关系。

应变噪声单边功率谱密度的一般形式为

\[
S_h(f) = S_{n_hn_h} = \frac{1}{L^2}\left[S_{ZZ} - \frac{1}{\mu\Omega^2}(S_{ZF}+S_{FZ}) + \frac{1}{\mu^2\Omega^4}S_{FF}\right].
\]

代入常规相位读出条件 $S_{Z_0Z_0}=\hbar/(pK_0)$、$S_{FF}=\hbar pK_0$、$S_{Z_0F}=0$，得

\[
S_h(f) = \frac{1}{L^2}\left(\frac{\hbar}{pK_0} + \frac{\hbar pK_0}{\mu^2\Omega^4}\right).
\]

在给定频率 $f$ 处，由均值不等式，当且仅当两项噪声相等时 $S_h(f)$ 取最小值：

\[
\frac{\hbar}{pK_0} = \frac{\hbar pK_0}{\mu^2\Omega^4} \;\Longrightarrow\; p_{\mathrm{opt}}(f) = \frac{\mu\Omega^2}{K_0} = \left(\frac{f}{f_0}\right)^2.
\]

对应的噪声下限即标准量子极限为

\[
S_h^{\mathrm{SQL}}(f) = \frac{2\hbar}{\mu\Omega^2 L^2}.
\]

此时散粒噪声与辐射压力反作用噪声的贡献恰好相等，各占总噪声功率谱的一半。



(b)（4分）在 50 和 200 Hz 处，分别计算将 $p$ 从 1 提到 4 后 $\sqrt{S_h}$ 变为原来的几倍。结合自由质量的力学响应，解释这两个频率上的变化。

利用 $K_0=\mu(2\pi f_0)^2$ 可将 $S_h(f)$ 写成

\[
S_h(f) = \frac{\hbar}{L^2 K_0}\left[\frac{1}{p} + p\left(\frac{f_0}{f}\right)^4\right].
\]

在 $f=50\,\mathrm{Hz}$ 处，$f_0/f=2$、$(f_0/f)^4=16$。$p=1$ 时括号内为 $1+16=17$，$p=4$ 时为 $\frac{1}{4}+64=\frac{257}{4}$，因此 $\sqrt{S_h}$ 变为原来的

\[
\sqrt{\frac{257/4}{17}} = \frac{\sqrt{257}}{2\sqrt{17}} \approx 1.944.
\]

在 $f=200\,\mathrm{Hz}$ 处，$f_0/f=1/2$、$(f_0/f)^4=1/16$。$p=1$ 时括号内为 $1+\frac{1}{16}=\frac{17}{16}$，$p=4$ 时为 $\frac{1}{4}+\frac{4}{16}=\frac{1}{2}=\frac{8}{16}$，因此 $\sqrt{S_h}$ 变为原来的

\[
\sqrt{\frac{8/16}{17/16}} = \sqrt{\frac{8}{17}} = 2\sqrt{\frac{2}{17}} \approx 0.686.
\]

物理上，自由质量在辐射压力 $\tilde{F}$ 下的位移响应为 $\tilde{x}=-\tilde{F}/(\mu\Omega^2)$，所以辐射压力噪声功率谱按 $p/\Omega^4$ 缩放，而散粒噪声功率谱按 $1/p$ 缩放。在 $50\,\mathrm{Hz}$ 处辐射压力噪声占绝对主导，增大光功率会放大反作用力涨落，使 $\sqrt{S_h}$ 接近按 $\sqrt{p}=2$ 倍变大；在 $200\,\mathrm{Hz}$ 处散粒噪声占主导，提高光功率有效抑制了散粒噪声，从而将 $\sqrt{S_h}$ 降至原来的 $0.686$ 倍。



(c)（6分）以下固定 $p=1$。改变输出光场的读出角，使 $\tilde{Z}=\tilde{Z}_0+a\tilde{F}/K_0$，其中 $a$ 为实数，信号增益不变。这一关联来自对输出光场不同正交分量的组合，无须另行测量 $F$。验证 $S_{ZZ}S_{FF}-S_{ZF}^2=\hbar^2$。选取一个常数 $a$ 使 100 Hz 处的噪声最小，求这一读出设置下 $S_h<S_h^{\mathrm{SQL}}$ 的频率区间。

固定 $p=1$ 并利用 $S_{Z_0F}=0$，计算各单边谱密度

\[
S_{ZZ} = S_{Z_0Z_0} + \frac{a}{K_0}(S_{Z_0F}+S_{FZ_0}) + \frac{a^2}{K_0^2}S_{FF} = \frac{\hbar}{K_0}(1+a^2),
\]

\[
S_{ZF} = S_{Z_0F} + \frac{a}{K_0}S_{FF} = \hbar a,\qquad S_{FF} = \hbar K_0.
\]

因此

\[
S_{ZZ}S_{FF} - S_{ZF}^2 = \frac{\hbar}{K_0}(1+a^2)\cdot(\hbar K_0) - (\hbar a)^2 = \hbar^2,
\]

最小不确定关系严格成立。将其代入应变噪声谱

\[
S_h(f) = \frac{1}{L^2}\left[\frac{\hbar}{K_0}(1+a^2) - \frac{2\hbar a}{\mu\Omega^2} + \frac{\hbar K_0}{\mu^2\Omega^4}\right] = \frac{\hbar}{L^2 K_0}\left[1 + \left(a - \frac{f_0^2}{f^2}\right)^2\right].
\]

在 $f=f_0=100\,\mathrm{Hz}$ 处 $f_0^2/f^2=1$，故取常数 $a=1$ 时该频点噪声最小，为 $S_h^{\min}(100\,\mathrm{Hz})=\frac{\hbar}{L^2 K_0}=\frac{1}{2}S_h^{\mathrm{SQL}}(100\,\mathrm{Hz})$。固定 $a=1$ 时，条件 $S_h(f)<S_h^{\mathrm{SQL}}(f)$ 化为

\[
\frac{\hbar}{L^2 K_0}\left[2 - 2\left(\frac{f_0}{f}\right)^2 + \left(\frac{f_0}{f}\right)^4\right] < \frac{2\hbar}{L^2 K_0}\left(\frac{f_0}{f}\right)^2.
\]

令 $x=f/f_0>0$，即

\[
2x^2 + \frac{1}{x^2} < 4 \;\Longleftrightarrow\; 2x^4 - 4x^2 + 1 < 0 \;\Longleftrightarrow\; 1 - \frac{\sqrt{2}}{2} < x^2 < 1 + \frac{\sqrt{2}}{2}.
\]

因此 $S_h<S_h^{\mathrm{SQL}}$ 的频率区间为

\[
f \in \left(\sqrt{1-\frac{\sqrt{2}}{2}}\cdot 100\,\mathrm{Hz},\;\sqrt{1+\frac{\sqrt{2}}{2}}\cdot 100\,\mathrm{Hz}\right) \approx (54.12,\;130.66)\,\mathrm{Hz}.
\]



(d)（5分）若用理想滤波腔使读出角随频率变化，求逐频最优的 $a(f)$。列出该方案与 (c) 的固定读出在 50、100、200 Hz 处的 $S_h/S_h^{\mathrm{SQL}}$。指出推导标准量子极限时用到的哪一假设在此失效，并说明为什么噪声低于该极限仍满足不确定关系。

由 (c) 的配方表达式 $S_h(f)=\frac{\hbar}{L^2 K_0}\left[1+\big(a(f)-f_0^2/f^2\big)^2\right]$ 可知，逐频最优读出参数为

\[
a(f) = \left(\frac{f_0}{f}\right)^2.
\]

此时反作用噪声被完全抵消，仅剩常值散粒噪声 $S_h^{\mathrm{opt}}(f)=\frac{\hbar}{L^2 K_0}$。与 $S_h^{\mathrm{SQL}}(f)=\frac{2\hbar}{L^2 K_0}\left(\frac{f_0}{f}\right)^2$ 相比得

\[
\frac{S_h^{\mathrm{opt}}(f)}{S_h^{\mathrm{SQL}}(f)} = \frac{1}{2}\left(\frac{f}{f_0}\right)^2,\qquad
\frac{S_h^{a=1}(f)}{S_h^{\mathrm{SQL}}(f)} = \left(\frac{f}{f_0}\right)^2 - 1 + \frac{1}{2}\left(\frac{f_0}{f}\right)^2.
\]

在 50、100、200 Hz 处的比值为

| 读出方案 | 50 Hz ($f/f_0=1/2$) | 100 Hz ($f/f_0=1$) | 200 Hz ($f/f_0=2$) |
| :---: | :---: | :---: | :---: |
| 逐频最优 $a(f)=(f_0/f)^2$ | $1/8$ | $1/2$ | $2$ |
| 固定读出 $a=1$ | $5/4$ | $1/2$ | $25/8$ |

推导标准量子极限时用到“读出噪声与反作用力互不相关”，即 $S_{ZF}=0$。引入变分读出角后 $S_{ZF}=\hbar a\ne 0$，该假设不再成立，所以交叉项 $-2S_{ZF}/(\mu\Omega^2)$ 不再为零。然而完整的 Heisenberg 不确定关系 $S_{ZZ}S_{FF}-S_{ZF}^2\ge\hbar^2$ 仍严格满足；正是利用正的互关联 $S_{ZF}>0$ 在输出端对辐射压力噪声产生相消干涉，才能在满足不确定关系的前提下突破标准量子极限。



### 频率标准的稳定性与 Allan 方差

测量一台钟的频率时，延长平均时间是否总能提高精度？设钟的相位为 $\phi(t)$，标称角频率为 $\omega_0$。定义无量纲的分数频率偏差 $y(t)$ 及其在一个时间段内的平均值

\[
y(t)=\frac{\dot{\phi}(t)-\omega_0}{\omega_0},\qquad
\bar{y}_\tau(t)=\frac{1}{\tau}\int_t^{t+\tau}y(t')\,\mathrm{d}t'.
\]

将两段相邻、等长且互不重叠的平均值相减，定义

\[
z_\tau(t)=\frac{\bar{y}_\tau(t+\tau)-\bar{y}_\tau(t)}{\sqrt{2}},\qquad
\sigma_y^2(\tau)=\langle z_\tau^2(t)\rangle.
\]

$\sigma_y^2(\tau)$ 称为 Allan 方差，$\sigma_y(\tau)$ 称为 Allan 偏差。在 (b)–(d) 中，假定 $y$ 的均值为零。

**从相位记录到频率稳定性**

(a)（4分）只用 $t, t+\tau, t+2\tau$ 三个时刻的相位读数写出 $z_\tau(t)$。若在随机噪声之外，$y(t)$ 还含有确定性的偏差 $b+kt$，分别求 $b$ 和 $k$ 对 $z_\tau$ 的贡献。

直接积分得

\[
\bar{y}_\tau(t) = \frac{1}{\tau}\int_t^{t+\tau}\frac{\dot{\phi}(t')-\omega_0}{\omega_0}\,\mathrm{d}t' = \frac{\phi(t+\tau)-\phi(t)}{\omega_0\tau} - 1,
\]

\[
\bar{y}_\tau(t+\tau) = \frac{\phi(t+2\tau)-\phi(t+\tau)}{\omega_0\tau} - 1.
\]

相减并除以 $\sqrt{2}$ 得到

\[
z_\tau(t) = \frac{\phi(t+2\tau) - 2\phi(t+\tau) + \phi(t)}{\sqrt{2}\,\omega_0\tau}.
\]

若在随机噪声之外附加确定性偏差 $y_{\mathrm{det}}(t)=b+kt$，则

\[
\bar{y}_{\tau,\mathrm{det}}(t) = \frac{1}{\tau}\int_t^{t+\tau}(b+kt')\,\mathrm{d}t' = b + k\left(t+\frac{\tau}{2}\right),
\]

\[
z_{\tau,\mathrm{det}}(t) = \frac{\bar{y}_{\tau,\mathrm{det}}(t+\tau)-\bar{y}_{\tau,\mathrm{det}}(t)}{\sqrt{2}} = \frac{k\tau}{\sqrt{2}}.
\]

因此常值频偏 $b$ 对 $z_\tau$ 的贡献为 $0$，线性频漂 $kt$ 对 $z_\tau$ 的贡献为 $k\tau/\sqrt{2}$。



(b)（6分）对有低、高频截止的平稳频率噪声，求从 $y$ 到 $z_\tau$ 的传递函数 $H_\tau(f)$，将 Allan 方差写为

\[
\sigma_y^2(\tau)=\int_0^\infty |H_\tau(f)|^2 S_y(f)\,\mathrm{d}f.
\]

给出 $|H_\tau(f)|^2$ 在 $f\tau\ll1$ 时的首项和 $f\tau\gg1$ 时的包络，找出它的第一个正频率零点。若 $S_y(f)\propto f^{-2}$，为什么去掉低频截止后，$y$ 的普通方差发散而 Allan 方差仍可有限？

沿用正号傅里叶变换约定 $\tilde{x}(f)=\int_{-\infty}^\infty x(t)e^{2\pi i f t}\,\mathrm{d}t$。先对 $\bar{y}_\tau(t)$ 交换积分次序：

\[
\tilde{\bar{y}}_\tau(f) = \frac{1}{\tau}\int_{-\infty}^\infty y(t')\left(\int_{t'-\tau}^{t'} e^{2\pi i f t}\,\mathrm{d}t\right)\mathrm{d}t' = \frac{1-e^{-2\pi i f\tau}}{2\pi i f\tau}\,\tilde{y}(f).
\]

再对 $z_\tau(t)$ 利用时间平移 $\int\bar{y}_\tau(t+\tau)e^{2\pi i f t}\,\mathrm{d}t = e^{-2\pi i f\tau}\tilde{\bar{y}}_\tau(f)$

\[
\tilde{z}_\tau(f) = \frac{e^{-2\pi i f\tau}-1}{\sqrt{2}}\,\tilde{\bar{y}}_\tau(f) = -\frac{1-e^{-2\pi i f\tau}}{\sqrt{2}}\,\tilde{\bar{y}}_\tau(f).
\]

两者相乘并利用 $1-e^{-2i\theta}=2ie^{-i\theta}\sin\theta$ 得传递函数

\[
H_\tau(f) = \frac{\tilde{z}_\tau(f)}{\tilde{y}(f)} = -\frac{\left(1-e^{-2\pi i f\tau}\right)^2}{\sqrt{2}\,i(2\pi f\tau)} = -i\sqrt{2}\,e^{-2\pi i f\tau}\,\frac{\sin^2(\pi f\tau)}{\pi f\tau}.
\]

其模平方为

\[
|H_\tau(f)|^2 = 2\,\frac{\sin^4(\pi f\tau)}{(\pi f\tau)^2}.
\]

由于 $z_\tau$ 是零均值实平稳过程，其方差等于单边功率谱密度 $S_{z_\tau}(f)=|H_\tau(f)|^2 S_y(f)$ 在正频率上的积分，即

\[
\sigma_y^2(\tau) = \langle z_\tau^2(t)\rangle = \int_0^\infty |H_\tau(f)|^2 S_y(f)\,\mathrm{d}f.
\]

当 $f\tau\ll 1$ 时，$\sin(\pi f\tau)\simeq\pi f\tau$，首项为 $|H_\tau(f)|^2 \simeq 2\pi^2 f^2\tau^2$。当 $f\tau\gg 1$ 时，$\sin^4(\pi f\tau)\le 1$，高频端上包络为 $2/(\pi f\tau)^2\propto f^{-2}$。令 $\sin(\pi f\tau)=0$（$f>0$）得第一个正频率零点 $f_1=1/\tau$。

若 $S_y(f)\propto f^{-2}$，去掉低频截止后 $y$ 的普通方差 $\int_0^\infty S_y(f)\,\mathrm{d}f$ 在 $f\to 0^+$ 处按 $1/f$ 发散；而在 Allan 方差积分中，低频极限下

\[
|H_\tau(f)|^2 S_y(f) \propto (\pi f\tau)^2\cdot f^{-2} = \text{C},
\]

传递函数的 $f^2$ 零点恰好抵消了 $f^{-2}$ 的红外发散，因此 Allan 方差仍保持有限。



**白频率噪声与随机游走**

设两类噪声彼此不相关，分数频率偏差的单边功率谱为

\[
S_y(f)=h_0+\frac{h_{-2}}{f^2}\quad (f_\ell<f<f_h),\qquad S_y(f)=0.
\]

取 $f_\ell\tau\ll1\ll f_h\tau$，先对差分后的量写出积分，再取宽频带极限。

(c)（6分）分别求两部分对 $\sigma_y^2(\tau)$ 的贡献，包括数值系数。只保留 $h_{-2}$ 项时，若把平均时间延长为原来的四倍，Allan 偏差变为原来的多少倍？

对白频率噪声部分作换元 $x=\pi f\tau$

\[
\left.\sigma_y^2(\tau)\right|_{h_0} = \int_{f_\ell}^{f_h}\frac{2\sin^4(\pi f\tau)}{(\pi f\tau)^2}\,h_0\,\mathrm{d}f = \frac{h_0}{\pi\tau}\int_{\pi f_\ell\tau}^{\pi f_h\tau}\frac{2\sin^4 x}{x^2}\,\mathrm{d}x.
\]

利用 $\int_0^\infty \frac{\sin^4 x}{x^2}\,\mathrm{d}x=\frac{\pi}{4}$，并在低频端用 $\frac{2\sin^4 x}{x^2}\simeq 2x^2$、在高频端换元 $u=1/x$ 得 $\int_{\pi f_h\tau}^\infty \frac{2\sin^4 x}{x^2}\,\mathrm{d}x = \int_0^{1/(\pi f_h\tau)} 2\sin^4(1/u)\,\mathrm{d}u \simeq \frac{3}{4\pi f_h\tau}$，于是

\[
\left.\sigma_y^2(\tau)\right|_{h_0} \simeq \frac{h_0}{\pi\tau}\left[\frac{\pi}{2} - \frac{2}{3}(\pi f_\ell\tau)^3 - \frac{3}{4\pi f_h\tau}\right] \xrightarrow{f_\ell\tau\ll 1\ll f_h\tau} \frac{h_0}{2\tau}.
\]

对随机游走频率噪声部分同样作换元 $x=\pi f\tau$

\[
\left.\sigma_y^2(\tau)\right|_{h_{-2}} = \int_{f_\ell}^{f_h}\frac{2\sin^4(\pi f\tau)}{(\pi f\tau)^2}\,\frac{h_{-2}}{f^2}\,\mathrm{d}f = 2h_{-2}\pi\tau\int_{\pi f_\ell\tau}^{\pi f_h\tau}\frac{\sin^4 x}{x^4}\,\mathrm{d}x.
\]

利用 $\int_0^\infty \frac{\sin^4 x}{x^4}\,\mathrm{d}x=\frac{\pi}{3}$，低频尾项 $\int_0^{\pi f_\ell\tau}\frac{\sin^4 x}{x^4}\,\mathrm{d}x\simeq\pi f_\ell\tau$，高频尾项 $\int_{\pi f_h\tau}^\infty\frac{\sin^4 x}{x^4}\,\mathrm{d}x\simeq\int_{\pi f_h\tau}^\infty\frac{3}{8x^4}\,\mathrm{d}x=\frac{1}{8(\pi f_h\tau)^3}$，得到

\[
\left.\sigma_y^2(\tau)\right|_{h_{-2}} \simeq 2h_{-2}\pi\tau\left[\frac{\pi}{3} - \pi f_\ell\tau - \frac{1}{8(\pi f_h\tau)^3}\right] \xrightarrow{f_\ell\tau\ll 1\ll f_h\tau} \frac{2}{3}\pi^2 h_{-2}\tau.
\]

只保留 $h_{-2}$ 项时，Allan 方差 $\sigma_y^2(\tau)=\frac{2}{3}\pi^2 h_{-2}\tau\propto\tau$ 在 $\tau$ 延长为原来的 $4$ 倍时变为原来的 $4$ 倍，因此 Allan 偏差 $\sigma_y(\tau)\propto\tau^{1/2}$ 变为原来的 $\sqrt{4}=2$ 倍。



(d)（4分）取 $h_0=2.0\times10^{-24}\,\mathrm{Hz}^{-1}$，$h_{-2}=3.0\times10^{-29}\,\mathrm{Hz}$。在上述宽频带近似下，求使 Allan 偏差最小的平均时间及最小值。在双对数坐标中画出总 Allan 偏差及两种噪声各自的贡献，标出两侧的渐近斜率。在最优平均时间处，两类噪声对 Allan 方差的贡献之比是多少？

积分提示：可直接使用

\[
\int_0^\infty\frac{\sin^4 x}{x^2}\,\mathrm{d}x=\frac{\pi}{4},\qquad
\int_0^\infty\frac{\sin^4 x}{x^4}\,\mathrm{d}x=\frac{\pi}{3}.
\]

在宽频带近似下，总 Allan 方差为

\[
\sigma_y^2(\tau) = \frac{h_0}{2\tau} + \frac{2}{3}\pi^2 h_{-2}\tau.
\]

由均值不等式，当两项相等时 Allan 方差与 Allan 偏差同时取得最小值

\[
\frac{h_0}{2\tau_{\mathrm{opt}}} = \frac{2}{3}\pi^2 h_{-2}\tau_{\mathrm{opt}} \;\Longrightarrow\; \tau_{\mathrm{opt}}^2 = \frac{3h_0}{4\pi^2 h_{-2}} \;\Longrightarrow\; \tau_{\mathrm{opt}} = \frac{\sqrt{3}}{2\pi}\sqrt{\frac{h_0}{h_{-2}}}.
\]

代入 $h_0=2.0\times10^{-24}\,\mathrm{Hz}^{-1}$ 与 $h_{-2}=3.0\times10^{-29}\,\mathrm{Hz}$ 得

\[
\tau_{\mathrm{opt}} = \frac{\sqrt{3}}{2\pi}\sqrt{\frac{2.0\times10^{-24}}{3.0\times10^{-29}}}\,\mathrm{s} = \frac{100\sqrt{5}}{\pi}\,\mathrm{s} \approx 71.18\,\mathrm{s},
\]

对应的最小 Allan 方差与最小 Allan 偏差分别为

\[
\sigma_{y,\min}^2 = 2\pi\sqrt{\frac{h_0 h_{-2}}{3}} \approx 2.810\times10^{-26},\qquad
\sigma_{y,\min} = \sqrt{2\pi}\left(\frac{h_0 h_{-2}}{3}\right)^{1/4} \approx 1.676\times10^{-13}.
\]

在最优平均时间 $\tau_{\mathrm{opt}}$ 处，白频率噪声与随机游走噪声对 Allan 方差的贡献之比为 $1:1$

![allan-deviation](./Gravitational%20Wave%20Astronomy%20Homework.assets/allan-deviation.png)



