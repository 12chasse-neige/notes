# Black Hole and Compact Objects

## 恒星的结构和演化

本讲先解释恒星内部的压强、产能和能量输运，再讨论核燃烧后的演化，以及光谱、赫罗图、星震和中微子怎样检验模型。恒星初始质量强烈影响其寿命和遗迹，但质量损失、组成、双星相互作用与自转也会改变结局。

### 恒星结构：引力如何与压强平衡

#### 模型的变量与四类方程

取球对称、准静态的平均模型。$r$ 是距中心的半径，$R$ 是表面半径，$M(r)$ 是半径 $r$ 内的质量，$L(r)$ 是穿过该半径球面的净能量流率；局部状态由密度 $\rho(r)$、总压强 $P(r)$、温度 $T(r)$ 和化学组成描述。下标 $c$ 表示中心值，$\odot$ 表示太阳参考值。局部对流或振荡可以存在，并不必然破坏平均静力学平衡。

| 需要回答的问题 | 结构方程 | 所需微观输入 |
| --- | --- | --- |
| 半径 $r$ 内有多少物质？ | 质量守恒 | 密度 $\rho$ |
| 为什么不整体坍缩？ | 静力学平衡 | 状态方程 $P(\rho,T,X_{i})$ |
| 能量从哪里来？ | 能量守恒 | 净产能率 $\epsilon$ |
| 能量怎样流向表面？ | 辐射或对流输运 | 不透明度 $\kappa$ 与温度梯度 |

$X_{i}$ 是各核素的质量分数；常用 $X,Y,Z$ 分别表示氢、氦和重元素质量分数。完整模型还需要中心与表面边界条件。快速自转、强磁场和潮汐形变超出了这个零阶近似。

#### 质量守恒与静力学平衡

厚度为 $\mathrm{d}r$ 的球壳质量为 $\mathrm{d}M=4\pi r^{2}\rho\,\mathrm{d}r$，因此
$$
\frac{\mathrm{d}M}{\mathrm{d}r}=4\pi r^{2}\rho(r).
$$
球壳内外的压强差抵抗内部质量 $M(r)$ 的引力。在静力学平衡下，
$$
\frac{\mathrm{d}P}{\mathrm{d}r}=-\frac{GM(r)\rho(r)}{r^{2}}.
$$
负号表示压强通常从中心向外递减。把上式写成 $r^{2}\rho^{-1}\mathrm{d}P/\mathrm{d}r=-GM(r)$，再对 $r$ 求导并代入质量守恒，得到
$$
\frac{1}{r^{2}}\frac{\mathrm{d}}{\mathrm{d}r}
\left(\frac{r^{2}}{\rho}\frac{\mathrm{d}P}{\mathrm{d}r}\right)
=-4\pi G\rho.
$$
这是后面求多方球结构的出发点。压力的来源可以包括离子和电子的热压、辐射压，以及在高密度时重要的电子简并压。

#### 状态方程与多方近似

对充分电离的理想气体，
$$
P_{\rm gas}=n_{\rm tot}k_{\rm B}T
=\frac{\rho k_{\rm B}T}{\mu m_{\rm u}},\qquad
P_{\rm rad}=\frac{a_{\rm rad}}{3}T^{4},\qquad
a_{\rm rad}=\frac{4\sigma_{\rm B}}{c}.
$$
$n_{\rm tot}$ 计入离子和自由电子，$m_{\rm u}$ 是原子质量单位，$\mu=\rho/(n_{\rm tot}m_{\rm u})$ 是平均分子量，随组成和电离状态而变。电子热压与电子简并压是同一电子群状态方程的不同极限，不能作为两群独立粒子的压强重复相加。

为了研究压强与密度的关系，常采用多方模型
$$
P=K\rho^{1+1/n}=K\rho^{\gamma},\qquad \gamma=1+\frac1n.
$$
这里 $\gamma$ 是结构关系的指数，通常不等同于绝热扰动指数。不同物理条件可给出相同的 $n$：

| 有条件成立的近似 | $\gamma$ | $n$ |
| --- | ---: | ---: |
| 单原子理想气体的等熵绝热关系 | $5/3$ | $3/2$ |
| 固定组成的非相对论电子简并物质 | $5/3$ | $3/2$ |
| 固定组成的相对论电子简并物质 | $4/3$ | $3$ |
| 辐射压主导，且 $T^{3}/\rho$ 不变 | $4/3$ | $3$ |

多方关系提供可解的结构近似，并非适用于所有半径和演化阶段的普适状态方程。

#### Lane–Emden 方程

令
$$
\rho(r)=\rho_{c}\theta^{n}(\xi),\qquad r=a\xi,\qquad
P(r)=K\rho_{c}^{1+1/n}\theta^{n+1}(\xi).
$$
其中 $\xi$ 是无量纲半径，$a$ 是长度尺度，$\theta$ 是无量纲函数；实际的归一化密度是 $\rho/\rho_{c}=\theta^{n}$，一般不是 $\theta$ 本身。对 $n>0$，取
$$
a^{2}=\frac{(n+1)K}{4\pi G}\rho_{c}^{1/n-1},
$$
代入上面的压强方程，消去量纲后得到 Lane–Emden 方程
$$
\frac{1}{\xi^{2}}\frac{\mathrm{d}}{\mathrm{d}\xi}
\left(\xi^{2}\frac{\mathrm{d}\theta}{\mathrm{d}\xi}\right)=-\theta^{n},
\qquad \theta(0)=1,\quad \theta'(0)=0.
$$
中心条件分别保证中心密度有限，以及中心没有优先的径向方向。若解有第一个零点 $\xi_{1}$，它定义理想多方球表面，$R=a\xi_{1}$。固定 $n$ 后，$\theta(\xi)$ 给出结构形状，$K$ 与 $\rho_{c}$ 决定实际尺度。

常见解析例子有 $n=0$ 时 $\theta=1-\xi^{2}/6$，$n=1$ 时 $\theta=\sin\xi/\xi$，以及 $n=5$ 时 $\theta=(1+\xi^{2}/3)^{-1/2}$。通常 $n<5$ 有有限半径；$n=5$ 的半径无限，但总质量有限。$n=0$ 表示均匀密度、不可压缩极限，不能直接代入含 $1/n$ 的 $a$ 定义。

<img src="./Black Hole and Compact Objects.assets/image-20260924150621312.png" alt="不同多方指数的 Lane–Emden 结构曲线">

#### 从剖面得到总质量和半径

质量积分可由 Lane–Emden 方程转成表面导数
$$
M=4\pi\int_{0}^{R} r^{2}\rho(r)\,\mathrm{d}r
=4\pi a^{3}\rho_{c}\int_{0}^{\xi_{1}}\xi^{2}\theta^{n}\,\mathrm{d}\xi
=4\pi a^{3}\rho_{c}[-\xi_{1}^{2}\theta'(\xi_{1})],
\qquad R=a\xi_{1}
$$
若固定 $K,n$ 且 $n\ne3$，由 $a\propto\rho_{c}^{(1-n)/(2n)}$ 和 $M\propto a^{3}\rho_{c}$ 消去 $\rho_{c}$，得到
$$
R\propto M^{(1-n)/(3-n)}.
$$
例如 $n=0$ 的固定密度球有 $R\propto M^{1/3}$；非相对论简并白矮星的 $n=3/2$ 近似给出 $R\propto M^{-1/3}$：越重，半径越小。对 $n=3$，上述指数分母为零，需要单独处理；此时 $M\propto K^{3/2}$，不依赖中心密度，在相对论简并模型中对应特征质量尺度。多方模型本身尚未包含真实白矮星的全部微观物理。

#### 爱丁顿标准模型与真实恒星

若气体压占总压的比例
$$
\beta\equiv\frac{P_{\rm gas}}{P_{\rm gas}+P_{\rm rad}}
$$
在整颗恒星内假设为常数，则
$$
\frac{1-\beta}{\beta}=\frac{P_{\rm rad}}{P_{\rm gas}}
=\frac{a_{\rm rad}\mu m_{\rm u}}{3k_{\rm B}}\frac{T^{3}}{\rho}
$$
若 $\mu$ 也固定，便有 $T^{3}/\rho=$ 常数，从而 $P\propto\rho^{4/3}$，即 $n=3$。更具体地，
$$
P_{\rm total}=
\left(\frac{3c k_{\rm B}^{4}}{4\sigma_{\rm B}\mu^{4}m_{\rm u}^{4}}
\frac{1-\beta}{\beta^{4}}\right)^{1/3}\rho^{4/3}
$$
这就是爱丁顿标准模型使用的多方关系。恒定 $\beta$ 是较强的理想化假设；真实恒星内部的气体压、辐射压及输运机制通常随半径改变。该结构模型并不靠预先指定核能来源而成立。

真实的球对称准静态模型还需同时求解
$$
\frac{\mathrm{d}M}{\mathrm{d}r}=4\pi r^{2}\rho,\qquad
\frac{\mathrm{d}P}{\mathrm{d}r}=-\frac{GM\rho}{r^{2}},\qquad
\frac{\mathrm{d}L}{\mathrm{d}r}=4\pi r^{2}\rho\epsilon.
$$
$\epsilon$ 是单位质量的**净**产能率，单位为 $\mathrm{erg\,s^{-1}\,g^{-1}}$：除核反应外，还可包含中微子能量损失及热能、引力能变化。在辐射扩散适用的区域，第四个方程为
$$
\frac{\mathrm{d}T}{\mathrm{d}r}
=-\frac{3\kappa\rho L}{16\pi a_{\rm rad}c r^{2} T^{3}},
$$
其中不透明度 $\kappa$ 的单位是 $\mathrm{cm^{2}\,g^{-1}}$。中心条件为 $M(0)=L(0)=0$，表面需与恒星大气相匹配；还要输入 $P(\rho,T,X_{i})$、$\kappa$、$\epsilon$ 和组成的演化。

定义 $\nabla=\mathrm{d}\ln T/\mathrm{d}\ln P$。由辐射扩散和静力学平衡可得纯辐射所需梯度
$$
\nabla_{\rm rad}=\frac{3\kappa L P}{16\pi a_{\rm rad}cGM T^{4}}.
$$
在组成近似均匀时，若 $\nabla_{\rm rad}>\nabla_{\rm ad}$，辐射输运不能维持稳定分层，需要考虑对流。太阳有辐射区和外层对流区；恒定 $\beta$ 的模型不能代替这样的完整计算。自转、磁场、质量损失和双星作用也会进入更精细的模型。

### 核反应

#### 引力收缩的时间不够

把太阳的引力能储备粗略取为 $E_{\rm grav}\sim GM_{\odot}^{2}/R_{\odot}\sim10^{48}\,\mathrm{erg}$，再用 $L_{\odot}\sim4\times10^{33}\,\mathrm{erg\,s^{-1}}$ 除，得到 Kelvin–Helmholtz 时间
$$
t_{\rm KH}\sim\frac{GM_{\odot}^{2}}{R_{\odot} L_{\odot}}
\sim10^{7}\text{--}3\times10^{7}\,\mathrm{yr}.
$$
其中 $M_{\odot}\simeq2\times10^{33}\,\mathrm{g}$、$R_{\odot}\simeq7\times10^{10}\,\mathrm{cm}$。这个时间远小于太阳系约 $4.6\times10^{9}$ 年的年龄，所以单靠持续收缩无法解释太阳长期辐射。引力收缩仍会在恒星演化的某些阶段释放能量。

#### 库仑势垒、隧穿和 Gamow 峰

太阳中心 $k_{\rm B}T_{c}\sim1\,\mathrm{keV}$，而两核接近到核力作用距离时的经典库仑势垒可达 $\mathrm{MeV}$ 量级。聚变仍能进行，关键是量子隧穿与热分布高能尾共同作用；等离子体中的电子屏蔽会修正反应率，但不是主要机制。

对电荷数 $Z_{1},Z_{2}$、约化质量 $\mu_{r}$ 的两核，低能隧穿因子可写成
$$
P_{\rm tunnel}(E)\propto\exp\!\left[-\sqrt{\frac{E_{G}}{E}}\right],
\qquad E_{G}=2\mu_{r} c^{2}(\pi\alpha_{\rm fs}Z_{1}Z_{2})^{2}.
$$
热分布中能量为 $E$ 的粒子又受到 $\exp[-E/(k_{\rm B}T)]$ 抑制。忽略变化较慢的截面因子，反应贡献的指数部分为
$$
\exp[-\phi(E)],\qquad
\phi(E)=\frac{E}{k_{\rm B}T}+\sqrt{\frac{E_{G}}{E}}.
$$
令 $\mathrm{d}\phi/\mathrm{d}E=0$，得到贡献最大的 **Gamow 峰能量**
$$
E_{0}=\left(\frac{E_{G}(k_{\rm B}T)^{2}}{4}\right)^{1/3}.
$$
它体现两种相反趋势的折中：粒子越快越少，却越容易穿透势垒。$E_{0}$ 不是“必须超过”的经典阈值，也不意味着所有反应都恰在单一能量发生。

#### 从 Gamow 峰估算反应率的局部温度指数

$\langle\sigma v\rangle$ 是截面乘两核相对速度的热平均，单位为体积每时间，并不是单独的碰撞速度。对非共振的低能带电粒子反应，写成 $\sigma(E)=S(E)E^{-1}\exp[-\sqrt{E_{G}/E}]$；若天体物理 $S$ 因子在 Gamow 峰附近变化缓慢，麦克斯韦平均的主要温度依赖为
$$
\langle\sigma v\rangle\propto (k_{\rm B}T)^{-3/2}
\int_{0}^{\infty} S(E)\exp\!\left[-\frac{E}{k_{\rm B}T}
-\sqrt{\frac{E_{G}}{E}}\right]\mathrm{d}E.
$$
在 $E_{0}$ 附近把指数 $\phi(E)$ 展开到二阶。由 $\phi(E_{0})=3E_{0}/(k_{\rm B}T)$ 与 $\phi''(E_{0})=3/(2E_{0}k_{\rm B}T)$，积分的峰宽因子正比于 $(E_{0}k_{\rm B}T)^{1/2}$。由于 $E_{0}\propto T^{2/3}$，得到
$$
\langle\sigma v\rangle\propto
S(E_{0})T^{-2/3}\exp\!\left[-\frac{3E_{0}}{k_{\rm B}T}\right],
\qquad
\frac{\mathrm{d}\ln\langle\sigma v\rangle}{\mathrm{d}\ln T}
\simeq-\frac23+\frac{E_{0}}{k_{\rm B}T}.
$$
最后一步忽略 $S(E_{0})$ 的缓慢变化及屏蔽修正。对作业给出的 $E_{G}=493\,\mathrm{keV}$、$k_{\rm B}T=1.3\,\mathrm{keV}$，应先算得 $E_{0}\simeq5.93\,\mathrm{keV}$，于是局部指数约为 $-2/3+5.93/1.3\simeq3.9$。在固定密度与组成、pp 首步控制反应速率时，单位质量产能率也近似有这一温度指数，与幻灯片的 $\epsilon_{pp}\propto T^{4}$ 一致。要估算 $\langle\sigma v\rangle$ 的绝对值，还必须知道 $S(E)$ 或相应截面及修正；仅靠 $E_{G}$ 和 $T$ 只能得到主要温度依赖。

#### 氢燃烧门槛与主序反应

低质量天体收缩时中心温度上升，但密度也增大。若质量不足，电子简并压会在达到持续氢燃烧所需温度之前显著支撑天体，继续收缩升温受限。主序氢燃烧的近似下限是 $0.075\text{--}0.08M_{\odot}$，对应的中心温度约需达到 $4\times10^{6}\,\mathrm{K}$；边界随组成和模型变化。约 $13M_{J}$ 常被用作氘燃烧的参考尺度，不能当作普适的行星分类定义；褐矮星可能短暂燃烧氘或锂，但不能长期稳定燃烧氢。

主序氢燃烧的净效果是四个质子形成一个氦核，并释放正电子、中微子和能量：
$$
4p\longrightarrow{}^{4}\mathrm{He}+2e^{+}+2\nu_{e}+\text{能量}.
$$
直接四体碰撞的概率极低，实际沿一系列较易发生的反应进行。以 pp-I 链为例，前两步各发生两次：
$$
p+p\longrightarrow d+e^{+}+\nu_{e},\qquad
d+p\longrightarrow{}^{3}\mathrm{He}+\gamma,\qquad
{}^{3}\mathrm{He}+{}^{3}\mathrm{He}\longrightarrow{}^{4}\mathrm{He}+2p.
$$
第一步涉及弱相互作用，是慢速瓶颈。另一条途径是 CNO 循环，碳、氮、氧参与反应并在循环中再生，起催化作用。

| 性质 | pp 链 | CNO 循环 |
| --- | --- | --- |
| 典型主导区域 | 太阳类及较低质量主序星 | 核心更热的较高质量主序星 |
| 局部温度依赖示意 | $\epsilon_{pp}\propto T^{4}$ | $\epsilon_{\rm CNO}\propto T^{15\text{--}20}$ |
| 结构影响 | 产能分布较平缓 | 核心产能更集中，容易形成对流核 |

约 $1.3M_{\odot}$ 是两类机制主导性改变的教学参考值，并非精确分界；太阳的 CNO 能量贡献很小（课件给出 $<2\%$）。表中幂指数也是局域温度近似，不能在任意温度和组成下直接套用。

#### 为什么大质量主序星寿命较短

燃料储备约为参与燃烧的质量 $f_{\rm burn}XM$ 乘以氢转化为氦的质量亏损效率 $\eta_{H}\simeq0.007$，故
$$
t_{\rm MS}\sim\frac{f_{\rm burn}XM c^{2}\eta_{H}}{L}.
$$
用太阳作数量级估算，$X\sim0.7$、$f_{\rm burn}\sim0.1$，可得 $t_{\odot}\sim10\,\mathrm{Gyr}$。若仅在适用的主序质量区间近似 $L\propto M^{3.5}$，且 $f_{\rm burn}$ 不变，则 $t_{\rm MS}\propto M^{-2.5}$：$10M_{\odot}$ 的估算寿命约 $3\times10^{7}$ 年。高质量星虽然燃料更多，消耗速度却增长得更快；真实寿命还受质量范围、组成和混合影响。

### 燃料耗尽之后

#### 两类主要路径

核心氢耗尽后，核心失去原有的核能供应而收缩，外围氢仍可在壳层燃烧。核心温度升高可能点燃后续燃料，恒星的半径和光度也随之改变。

| 初始质量的粗略范围 | 典型演化和遗迹 | 应注意的限制 |
| --- | --- | --- |
| 约 $0.08\text{--}8M_{\odot}$ | 红巨星、氦燃烧、渐近巨星支（AGB）和包层损失；最终多为白矮星 | 最低质量恒星的寿命超过目前宇宙年龄；部分包层抛射阶段可见为行星状星云 |
| 约 $8\text{--}20M_{\odot}$ | 后期燃烧更重元素，核心坍缩后典型遗迹为中子星 | 是否爆发及最终质量取决于核心状态 |
| 约 $20M_{\odot}$ 以上 | 可能形成黑洞 | 初始质量不是逐颗预测遗迹的唯一变量 |

这些是课件用于建立直觉的区间。约 $8M_{\odot}$ 等边界会受金属丰度、质量损失、双星剥离或增质量、自转与磁场影响。太阳不会稳定经历硅燃烧形成铁核，也不会成为典型核心坍缩超新星；停掉核反应也不意味着它会立刻变成黑洞。

大质量恒星可形成多层“洋葱结构”：由外到内依次出现较轻元素的燃烧壳层，以及更重燃料燃烧的核心区域，晚期可形成铁族核心。前一种燃料耗尽，核心收缩升温，才可能点燃下一种；后期燃烧阶段通常越来越短。铁族核的平均核子结合能接近最大，继续聚变不能提供维持恒星的持续净产能。不过核心失稳不只是“热压消失”：电子简并支撑、核心质量增长、电子俘获和光致蜕变等过程都重要。

#### 行星状星云和白矮星

AGB 星强烈失去外包层后，暴露的高温中心星发出紫外光，电离周围稀薄气体，形成行星状星云；名称与行星形成无关。可见阶段的典型量级为 $10^{4}$ 年。星云常见的 $[\mathrm{O\,III}]\,\lambda4959,\lambda5007\,\text{Å}$ 是 $\mathrm{O}^{2+}$ 的禁线；在低密度气体中碰撞退激发少，这些低概率辐射跃迁因而能被观测到。中心残核最终由电子简并压支撑，成为白矮星。

#### 重元素怎样产生

原初的氢、氦和少量锂主要来自大爆炸核合成；恒星内部及爆炸性燃烧形成碳、氧至铁族附近的许多核素。铁族以上的一些核素需要中子俘获，也有光致反应和质子捕获等路径。同一种元素可能由多个环境共同贡献，不能把每个元素与单一事件一一对应。

区分慢、快中子俘获的核心是俘获时间 $\tau_{n\gamma}$ 与不稳定核的 β 衰变时间 $\tau_{\beta}$ 的比较：

| 过程 | 时间尺度关系 | 核素图中的路径和典型环境 |
| --- | --- | --- |
| $s$ 过程 | $\tau_{n\gamma}\gg\tau_{\beta}$ | 不稳定核常先衰变再俘获，路径靠近稳定核素；AGB 星和大质量恒星的有关阶段 |
| $r$ 过程 | $\tau_{n\gamma}\ll\tau_{\beta}$ | 快速连续俘获先形成富中子核，中子通量降低后经 β 衰变回归稳定区；中子星并合及其他候选富中子环境 |

具体速率随核素及物理环境变化，不能只凭“秒”和“年”定义 $r$ 与 $s$。课件也提及 $p$ 过程和 $i$ 过程，表明重元素来源不止两条路线。

### 怎样用观测检验内部模型

#### 光度、温度和星等

**光度** $L$ 是恒星每秒辐射的总能量；**辐射流量** $F$ 是单位面积每秒收到的能量。把恒星光球近似为黑体并定义有效温度 $T_{\rm eff}$，则
$$
L=4\pi R^{2}\sigma_{\rm B}T_{\rm eff}^{4},\qquad
F=\frac{L}{4\pi d^{2}}
=\sigma_{\rm B}T_{\rm eff}^{4}\left(\frac{R}{d}\right)^{2}.
$$
太阳的约 $5800\,\mathrm{K}$ 指光球的**有效温度**，不是整颗太阳、尤其不是中心的局部温度。真实光谱偏离理想黑体；观测流量还可能受星际消光影响。

在相同波段与零点定义下，视星等的差与流量比满足
$$
m-m_{\rm ref}=-2.5\log_{10}\frac{F}{F_{\rm ref}}.
$$
绝对星等 $M_{\rm abs}$ 是把天体放在 $10\,\mathrm{pc}$ 时的视星等；忽略消光时，距离模数为
$$
m-M_{\rm abs}=5\log_{10}\left(\frac{d}{10\,\mathrm{pc}}\right).
$$
若有消光，右侧还需加相应波段的消光量。这里 $M_{\rm abs}$ 与表示恒星质量的 $M$ 是不同物理量，应由上下文区分。

#### 光谱分类与赫罗图

光谱型依从热到冷的大致次序排列为 **O–B–A–F–G–K–M**，高温恒星偏蓝，低温恒星偏红；太阳属 G 型。谱线强度还由原子的激发和电离状态、表面重力及元素丰度决定，不能只凭单条谱线读取温度。双波段星等差构成颜色指标，在适当大气模型下可约束有效温度。光度级（如 I–III 巨星或超巨星、IV 亚巨星、V 主序矮星）进一步反映光谱中的表面重力信息。

赫罗图把光度或绝对星等与有效温度或颜色放在一起：常见画法中**越向左越热，越向上越亮**。主序、巨星分支和白矮星占据不同区域。由
$$
R=\sqrt{\frac{L}{4\pi\sigma_{\rm B}T_{\rm eff}^{4}}}
$$
可知两颗有效温度相同的星若光度相差 $100$ 倍，半径相差 $10$ 倍。将观测位置与演化轨迹比较，可约束半径和演化阶段；质量、年龄仍需结合组成、双星信息等进一步判断。

#### 星震学：从振荡读内部结构

恒星振荡的模态和频率间隔取决于内部声速、密度、对流区和旋转。对相应的太阳型声学振荡，大频间隔近似跟平均密度的平方根成正比：
$$
\frac{\Delta\nu}{\Delta\nu_{\odot}}
\simeq\left(\frac{M}{M_{\odot}}\right)^{1/2}
\left(\frac{R}{R_{\odot}}\right)^{-3/2}.
$$
$\Delta\nu$ 是相邻径向阶声学模的频率间隔。这是经太阳标定的标度关系，并非所有类型恒星和振荡都严格适用。它把可测“共鸣频率”与不可直接看见的平均内部结构联系起来。

#### 太阳中微子：从核心直接获取信号

在恒星内，光子会反复被吸收、发射或散射，抵达光球的光不再直接保留核心产生时的简单信息。中微子与物质的相互作用极弱，近乎直接离开太阳；例如取靶粒子数密度 $n\sim10^{26}\,\mathrm{cm^{-3}}$、截面 $\sigma_{\nu}\sim10^{-44}\,\mathrm{cm^{2}}$，平均自由程约为
$$
\lambda_{\nu}\sim\frac1{n\sigma_{\nu}}\sim10^{18}\,\mathrm{cm}\gg R_{\odot}.
$$
因此中微子通量和能谱可以检验当前太阳核心的核反应。早期实验测到的电子中微子少于“标准太阳模型且不发生味转化”的预言，这构成太阳中微子问题；不同能段和不同反应通道的后续测量支持**中微子振荡**，课件展示了 Borexino 的太阳中微子能谱。

味态和传播中的质量态可用混合矩阵 $U$ 表示；采用课件的相位约定，
$$
|\nu_{\alpha}\rangle=\sum_{i} U_{\alpha i}^{*}|\nu_{i}\rangle,
\qquad \alpha=e,\mu,\tau.
$$
传播中的味成分能够改变，意味着质量平方差非零，至少部分中微子具有非零质量。振荡测量本身不单独给出绝对质量。早期某些实验的“约三分之一”结果不能概括所有探测器或能段。

#### 恒星群体的初始质量函数

初始质量函数描述恒星**形成时**各质量区间的数量。课件中的 Kroupa 分段近似写为
$$
\psi(M)\equiv\frac{\mathrm{d}N}{\mathrm{d}M}\propto M^{-\alpha},
\qquad
\alpha\simeq
\begin{cases}
1.3,&0.08<M/M_{\odot}<0.5,\\
2.3,&M/M_{\odot}\gtrsim0.5.
\end{cases}
$$
按对数质量计数时，
$$
\frac{\mathrm{d}N}{\mathrm{d}\log_{10}M}
=(\ln10)M\psi(M)\propto M^{1-\alpha}.
$$
所以两种定义的幂指数相差 $1$，不能混用。低质量星在数量上较多，高质量星虽少却有很强的辐射和反馈。当前观测到的质量分布还受到恒星寿命、形成历史及选择效应影响。这里的质量函数符号 $\xi(M)$ 若在其他资料中出现，与 Lane–Emden 的无量纲半径 $\xi$ 无关。



## 白矮星的理论和观测

### 白矮星的状态方程

假设球对称、非旋转、牛顿引力
\[
\frac{\mathrm{d}P}{\mathrm{d}r}=-\frac{GM(r)\rho(r)}{r^{2}}.
\]
白矮星的典型参数
\[
M \sim 0.6 M_{\odot} , \quad R \sim 0.01 R_{\odot}, \quad T_{c} \sim 10^{7} K
\]
经过估算可以得到热压力和辐射压无法支撑白矮星，支撑白矮星的主要来源是简并压。

简并压可以由费米统计容易得到
\[
P \propto \rho^{5/3} \quad v \ll c \\
P \propto \rho^{4/3} \quad v \sim c
\]
低密度白矮星是非相对论性的
\[
M = 0.7011 \left(\frac{R}{10^{4} \, \rm km}\right)^{-3} \left(\frac{\mu_{e}}{2}\right)^{-5} M_{e}
\]
高密度白矮星趋近于极端相对论性，所以高密度白矮星存在质量极限，即钱德拉塞卡极限
\[
M_{ch} = 1.457 \left(\frac{\mu_{e}}{2}\right)^{-2} M_{e}
\]

#### 对该方程的修正

库伦相互作用、中子化过程（逆 beta 衰变、中子滴析出）

<img src="./Black%20Hole%20and%20Compact%20Objects.assets/image-20260928203807299.png" alt="image-20260928203807299" style="zoom:50%;" />

### 白矮星的结构和演化

白矮星的结构：电子简并核，非简并表层、大气（大约米量级）

在电子简并核中，内部按元素分层，越重的元素在越里面，导热性非常好，所以白矮星简并核温度约 $10^{7} \rm K$ 

#### 白矮星的演化

前约 20 Myr：中微子冷却，Urca 过程
\[
e^{-} + p \to n + \nu_{e}
\]
热辐射冷却，冷却时标为 $10^{9}$ yr，白矮星会逐渐结晶（电子动能小于德拜势能，被束缚进晶格中）

中质量白矮星冷却最慢，因为相变会释放潜热

#### 质量和半径测量

半径：SED

质量：利用伴星、引力红移等

#### 白矮星的光谱特征

吸收线少，线宽大



## 双星系统演化

双星是一个非常普遍的情况

### 拉格朗日点和洛希瓣

在 COM 的 inertial frame 里面考虑双星系统，存在共轴拉格朗日点 $L_{1}, L_{2}, L_{3}$ 以及离轴拉格朗日点 $L_{4}, L_{5}$ （和双星构成等边三角形）。

#### 洛希瓣

我们把经过 $L_{1}$ 的等势面成为洛希瓣。

#### 洛希半径

$$
R_{1}=\frac{0.49q^{-2/3}}{0.6q^{-2/3}+\ln(1+q^{-1/3})}a,\quad R_{2}=\frac{0.49q^{2/3}}{0.6q^{2/3}+\ln(1+q^{1/3})}a
$$

质量比 $q \ll 1$: （也称希尔半径）

$$
R_{2}\approx a\left(\frac{q}{3}\right)^{1/3}
$$

质量比 $q \lesssim 0.5$:

$$
R_{2}\approx0.46a\left(\frac{q}{1+q}\right)^{1/3}
$$

#### 不相接双星（detached binary）

半径接近洛希半径→椭球变星（Ellipsoidal variable）

#### 半相接双星（semi-detached binary）

洛希瓣超流（Roche lobe overflow, RLOF）质量转移，吸积盘

#### 相接双星（contact binary）

公共包层 (common envelope, CE)

### 双星之间质量转移

总角动量
\[
J = M_{1} a_{1}^{2} \omega + M_{2} a_{2}^{2} \omega = M_{1} M_{2} \sqrt{\frac{Ga}{M}}
\]
假设总角动量以及质量守恒
\[
\frac{\dot{a}}{a} = - \frac{2 \dot{M}_{1}}{M_{1}} \left(1 - \frac{M_{1}}{M_{2}}\right)
\]
如果我们假设 $M_{1}$ 充满洛希瓣，失去质量

如果 $M_{1}<M_{2}$， $\dot{a}>0$，轨道扩张

如果 $M_{1}>M_{2}$， $\dot{a}<0$，轨道收缩 -> 洛希瓣变小 -> 质量转移加速 -> 轨道进一步收缩 -> 失控质量转移（runaway mass transfer）-> 公共包层

### 双星的观测

#### 食变双星

![image-20261012204344277](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261012204344277.png)

存在主食以及次食

#### 反射效应

\[
\frac{\Delta F_{refl}}{F}\approx\alpha_{refl}\left(\frac{R_{2}}{a}\right)^{2}\sin i
\]

#### 椭球和集束效应

受到潮汐变形以及多普勒效应导致
\[
\frac{\Delta F_{ellip}}{F}\approx\alpha_{ellip}\left(\frac{R}{a}\right)^{3}\frac{M_{2}}{M_{1}}\sin^{2}i
\]

$$
F_{obs}\approx F_{0}\left(1-\frac{V_{r}}{c}\right)^{4}\rightarrow\frac{\Delta F}{F}\approx\frac{4V_{r}}{c}
$$

### 双星中的白矮星以及爆发现象

#### 激变双星

物质要能损失角动量才能被吸积

输质星需要满足条件

$$
R_{2}\gtrsim0.46a\left(\frac{q}{1+q}\right)^{1/3}
$$

结合开普勒第三定律可以得到激变变星轨道周期

$$
P\lesssim\frac{10}{\sqrt{G\overline{{\rho}}_{2}}}\approx10\Bigg(\frac{\overline{{\rho}}_{2}}{\mathrm{g/c m}^{3}}\Bigg)^{-1/2}\mathrm{h r}
$$

从双星轨道周期可得输质星的平均密度；双星间距 $\leq 2R_{\odot}$

#### 激变双星的演化

P $\geq$ 3 hr: 输质星的磁阻尼（magnetic braking）和双星的潮汐作用 $\rightarrow$轨道角动量损失，双星周期减小。

P~3 hr: 输质星完全对流化，磁场减弱（消失） $\rightarrow M_{2} < M_{1}$，稳定质量转移，双星脱离接触。

2  $\lesssim$ P/hr  $\lesssim$ 3: 引力波辐射主导角动量损失 $\rightarrow$双星周期继续减小，但互不接触。

1  $\leq$ P/hr  $\leq$ 2: 引力波辐射增强，双星间距收缩速度再次超过输质星半径收缩速度，双星重新开始接触 $\rightarrow$CV再形成。

P~1.5 hr: 输质星仅剩简并核，稳定 RLOF要求双星间距增大→周期增大。

#### 矮新星及其光变

 核聚变供能的能量转换率： $\epsilon_{n} \approx 0.7\%$;

 被吸积物质的引力能与静止能量之比

$$
\epsilon_{g}=\frac{G M m/R}{m c^{2}}=\frac{G M}{c^{2}R}=0.5\Bigg(\frac{R_{\mathrm{S}}}{R}\Bigg)
$$

白矮星  $(R \sim R_{\oplus}) : \epsilon_g < \epsilon_n$

-  矮新星（不稳定吸积主导）光变小于经典新星（不稳定核燃烧主导）光变。

中子星和黑洞（ $R \sim R_{S}$）： $\epsilon_{g} \gg \epsilon_{n}$， 吸积供能是“看见”中子星和黑洞的重要方式。

#### Ia型超新星

银河系：几百年一次，白矮星质量达到钱德拉塞卡极限时发生失控核燃烧

1. （吸积或双星并合）白矮星质量接近极限；

2. 星体收缩，核心温度升高，核燃烧开始；

3. 简并压对温度不敏感 $\rightarrow$星体继续收缩，核心温度进一步升高，核燃烧更加迅速；

4. 热压力超过引力→星体爆炸



## 相对论的可观测效应

没什么好记的



## 超新星以及中子星

超出白矮星极限质量

$$
M_{\mathrm{m a x}}=\frac{0.197}{\mu_{e}^{2}m_{p}^{2}}\left(\frac{h c}{G}\right)^{3/2}=1.4M_{\odot}\left(\frac{\mu_{e}}{2}\right)^{-2}
$$
对于铁核部分，电子简并压无法支撑引力所以开始塌缩。

### 核塌缩型超新星爆发

超新星爆发伴随（大量）中微子辐射:

a. 铁核温度过高 ( $>10^{9}$ K)，中微子大量产生并逃逸，塌缩不可避免

b. 内核等比例塌缩，外核自由落体（时标 $t_{ff} < 1\ s$）

C. 内核超过原子核密度 $\rightarrow$反弹

d. 反弹内核与塌缩外核碰撞，产生反弹激波（prompt shock）

e. 反弹激波逐渐停止，中微子开始大量逃离

f. 中微子加热物质，激波重新加速，星体爆炸（delayed explosion）

### 中子星结构

需要EoS+TOV方程来描写

<img src="./Black%20Hole%20and%20Compact%20Objects.assets/image-20261026214405507.png" alt="image-20261026214405507" style="zoom:50%;" />

广义相对论下的静力学平衡方程（TOV方程）

$$
\frac{dP}{dr}=-\frac{G\left[m(r)+\frac{4\pi r^{3}P(r)}{c^{2}}\right]\left[\rho(r)+\frac{P(r)}{c^{2}}\right]}{r^{2}\left[1-\frac{2Gm(r)}{rc^{2}}\right]}
$$

### 质量分布

近3000颗中子星/脉冲星中，约90%为单星系统。

双星中质量测量方法：

质量函数，近心点进动，引力红移，Shapiro delay，轨道衰减（引力波辐射）

<img src="./Black%20Hole%20and%20Compact%20Objects.assets/image-20261026214508214.png" alt="image-20261026214508214" style="zoom:50%;" />



## 脉冲星

### 脉冲星的本质

脉冲周期性

-   动力学时标： $\tau \approx \frac{0.5}{\sqrt{G\rho}} \lesssim P \rightarrow \rho \gtrsim 10^{6} \left(\frac{P}{1.3\mathrm{~s}}\right)^{-2} \mathrm{~g}/\mathrm{cm}^{3}$

-  脉冲持续时标： $R \lesssim c \cdot \delta t \approx 10^{5} \left( \frac{\delta t}{0.3 \, \text{s}} \right) \, \text{km}$

光束圆柱（light cylinder）

磁偶极辐射

磁矩： $m = BR^{3}$

辐射功率

$$
P_{\mathrm{r a d}}=\frac{2}{3c^{3}}\ddot{m}_{\perp}^{2}\approx\frac{2}{3c^{3}}B^{2}R^{6}\sin^{2}\alpha\cdot\Omega^{4}
$$

 频率： $\Omega \lesssim 10^{3} Hz$

特征年龄

$$
\tau=0.5P\dot{P}^{-1}
$$

自旋减慢光度

$$
\dot{E}_{\mathrm{r o t}}=4\pi^{2}I\dot{P}P^{-3}
$$

最低磁场强度

$$
B_{\mathrm{m i n}}=\sqrt{\frac{3c^{3}}{8\pi^{2}}\frac{I}{R^{6}\sin^{2}\alpha}P\dot{P}}
$$

### 观测和分类

-  自转供能脉冲星

-  吸积供能脉冲星

   X射线双星中的脉冲星

   毫秒脉冲星 ( $P \lesssim 10ms$，低磁场)

-  磁能供能脉冲星

   磁星（magnetar）： $B \gtrsim 10^{13} \mathrm{G}$

#### 毫秒脉冲星物理模型

脉冲星诞生，自转供能，$B~10^{12} G$，脉冲星→“安静”中子星，脉冲星重生为毫秒脉冲星，吸积加速（P ≤ 10ms）$B\sim10^{8} G$



## 瞬变源

### 伽马射线暴

Gamma Ray Burst

伽马光子
$$
E>100keV,\lambda<0.1 \AA \\
\quad kT=E\quad\rightarrow\quad T\approx10^{7}K\left(\frac{E}{keV}\right)
$$
GRB服从各向同性非均匀分布

![image-20261109200307968](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261109200307968.png)

各向同性辐射总能量
$$
E_{\mathrm{i s o}}=10^{52}\Bigg(\frac{F\cdot t}{10^{-4}\mathrm{e r g/c m^{2}}}\Bigg)\Bigg(\frac{D}{\mathrm{G p c}}\Bigg)^{2}\mathrm{e r g}\sim0.01M_{\odot}c^{2}
$$
GRB现象应该伴随更长波段的辐射：余辉（afterglow）

解决方法：相对论性“火球”沿视向方向运动。巨大辐射压会导致火球以极端相对论速度膨胀。

以洛伦兹因子 $\gamma$ 运动的火球，火球静止参考系中的光深为观测者参考系中光深的 $\gamma^{-6}$ 倍。

相对论性蓝移导致单光子能量升高 $\gamma$倍，同样 $f_{e}$增大；

致密性问题的解决需要 $\gamma>100$相对论性粒子运动。

相对论性集束效应→实际释放能量远小于各向同性能量，并且实际辐射在 X 波段。

#### 长暴和短暴

短暴：< ~2s，占比30%，能谱更“硬”；

长暴：> ~2s，占比70%，能谱更“软”。

一般而言，短暴→中子星并合，长暴→超新星爆发

### 快速射电暴

Fast Radio Burst

考虑典型频段宽度 (~100 MHz) 和爆发时长 (~毫秒)，FRB的总辐射能量~$10^{38} \rm erg$

首次测量到极强的磁场环境，法拉第旋转效应：在磁场环境下，线偏振的电磁波的偏振角发生旋转；旋转量（Rotation Measure，RM）是视线方向磁场沿路径的积分，所以RM/DM~视向方向磁场 $B_{\parallel}$；FRB121102的强磁场且动态变化的磁场环境只在中子星和黑洞环境中存在。



## 恒星级黑洞

### X射线双星

#### 低质量X射线双星（LMXBs）

伴星质量小（<~3倍太阳质量）

洛希瓣超流（RLOF），稳定吸积，X射线强于光学辐射，寿命长（ $10^{7}-10^{9}$年）；

已知绝大多数双星中黑洞（或候选体）属于此类。

#### 大质量X射线双星（HMXBs）

伴星质量大 (>~3倍太阳质量，一般为OB型星/超巨星， $>10M_{\text{sun}}$)；

星风主导的吸积，光学辐射强于X射线辐射，寿命短（10^{5}-10^{7}年）；

仅个别黑洞X射线双星属于此类。

### 黑洞吸积：吸积率和能量转化率

假设球对称吸积（总角动量为零的吸积）

考虑温度T的介质处于质量M天体的引力场，可定义吸积半径 $R_{a}$，此处粒子（热运动）动能与引力势能之和为零。

$$
k T-\frac{G M m}{R_{\mathrm{a}}}\approx0\rightarrow R_{\mathrm{a}}\approx\frac{G M}{k T/m}\approx\frac{G M}{c_{\mathrm{s}}^{2}}
$$

此处 $c_{s}=\sqrt{P/\rho}$是介质声速。Bondi吸积率： $\dot{M} \approx \pi R_{a}^{2} c_{s}\rho$如介质有运动速度V（总角动量仍为零），用 $\sqrt{c_s^2 + V^2}$代替 $c_s$.

例如HMXB星风吸积，孤立黑洞的吸积等。

辐射压与引力平衡 $\rightarrow$爱丁顿光度

$$
L_{\mathrm{E d d}}\equiv\frac{4\pi G M m_{p}c}{\sigma_{T}}\approx\left\{\begin{aligned}&3\times10^{4}\left(\frac{M}{M_{\odot}}\right)L_{\odot}\\ &10^{38}\left(\frac{M}{M_{\odot}}\right)\mathrm{e r g/s}\end{aligned}\right.
$$

爱丁顿吸积率

$$
\dot{M}_{\mathrm{E d d}}\equiv\frac{4\pi G M m_{p}}{\epsilon\sigma_{T}c}\approx10^{-8}\left(\frac{\epsilon}{0.1}\right)^{-1}\left(\frac{M}{M_{\odot}}\right)\frac{M_{\odot}}{\mathrm{y r}}\\
$$
其中 $\epsilon$ 为吸积的能量转化率。

### 辐射机制

若引力能转化为一个光子（非热辐射极限）

$$
e_{1}\approx\frac{G M m_{\mathrm{p}}}{R}=137\Bigg(\frac{M}{M_{\odot}}\Bigg)\Bigg(\frac{R}{10\mathrm{k m}}\Bigg)^{-1}\mathrm{M e V}
$$

若引力能以黑体辐射形式释放（热辐射极限）

$$
e_{2}\approx k\left(\frac{L}{4\pi R^{2}\sigma}\right)^{1/4}=1.7\left(\frac{L}{L_{\mathrm{E d d}}}\right)^{1/4}\left(\frac{R}{10\mathrm{k m}}\right)^{-1/2}\mathrm{k e V}
$$

实际情况下，吸积粒子具有不充分的热化

$$
e_{2}<h\nu<e_{1}
$$

中子星/黑洞吸积产生高能辐射（X射线或 $\gamma$射线）

### 黑洞吸积盘及分类

#### 吸积盘的分类依据

盘的几何特性：盘厚度相较盘径向的延展 (aspect ratio, H/r);

盘的光学特性：盘厚度相较光子的平均自由程大小；

<table><tr><td>种类</td><td>几何特性</td><td>光学特性</td></tr><tr><td>alpha
  盘</td><td>薄</td><td>厚</td></tr><tr><td>SLE盘</td><td>薄</td><td>薄</td></tr><tr><td>slim盘</td><td>厚</td><td>厚</td></tr><tr><td>ADAF盘</td><td>厚</td><td>薄</td></tr></table>

#### 标准吸积模型

如果吸积能完全以黑体辐射形式释放

$$
T_{\mathrm{e f f}}\approx\left(\frac{G M\dot{M}}{4\pi\sigma r^{3}}\right)^{1/4}\propto r^{-3/4}
$$

考虑吸积盘的稳定性后

$$
\sigma T_{\mathrm{e f f}}^{4}=\frac{3G M\dot{M}}{8\pi r^{3}}\Biggl[1-\Biggl(\frac{r_{\mathrm{i n}}}{r}\Biggr)^{1/2}\Biggr]
$$
边缘：几何薄，光学厚 -> 黑体谱

中心：类似晕，光子没有办法充分热化，光学薄 -> 幂律谱

吸积盘总的热辐射
$$
{\cal L}_{\mathrm{d i s k}}=\int_{r_{\mathrm{i n}}}^{\infty}\sigma T_{\mathrm{e f f}}^{4}\cdot4\pi r d r=\frac{1}{2}\frac{G M\dot{M}}{r_{\mathrm{i n}}}
$$
剩下一半引力势能在中子星表面剧烈释放，而黑洞表面直接落入视界

### 黑洞的 Mass Distribution

X射线双星中的黑洞：质量集中在~5-10  $M_{\odot}$

→黑洞质量间隙：

低质量间隙（ $\sim2-5 M_{\odot}$）——最大质量中子星和最小质量黑洞之间存在“鸿沟”？

高质量间隙（ $\sim50-130 M_{\odot}$）——对不稳定超新星爆发。

高质量间隙来源：对不稳定性（pair instability）， $\gamma \rightarrow e^{-} + e^{+}$

高能光子产生正负电子对 $\rightarrow$辐射压降低 $\rightarrow$引力塌缩，热核反应增强 $\rightarrow$更多高能光子产生...

对不稳定性超新星爆发无致密星遗留。

（微）引力透镜方法探测流浪黑洞。



## 类星体和 AGN

Carl Seyfert (1943)

部分旋臂星系的核球区域存在明亮的氢发射线，线宽可达8500 km/s!

~1-10%的星系为塞弗特星系。

![image-20261130200047549](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261130200047549.png)

类星体的红移是宇宙学红移：不是多普勒，不然有蓝移；不是引力，不然会有对应展宽

宇宙学距离的类星体意味着什么？

距离远：

$$
D=\frac{cz}{H_{0}}\approx680\left(\frac{z}{0.158}\right)\left(\frac{H_{0}}{70\mathrm{k m}\mathrm{s}^{-1}\mathrm{M p c}^{-1}}\right)^{-1}\mathrm{M p c}
$$

远大于塞弗特星系距离 (~10Mpc) !

光度大： $L \sim 10^{45-46}$ erg/s，与整个星系的亮度相当或更亮!

### AGN 的观测性质

光度极高，最高可达 $10^{48} erg/s$

发射区域极小，约 $10^{-3}$ pc（由光变时标确定）

在电磁波各个波段（从射电到伽马）都有辐射

光度存在宇宙学演化

### AGN 的统一模型

超大质量黑洞：中心引擎；

吸积盘：薄盘（几何薄光学厚），辐射峰值在UV波段；

热冕：光学薄，高能辐射（X射线）；

宽线区（BLR）/窄线区（NLR）：距离黑洞近/远、电子密度高/低，气体云团组成的区域 → 决定塞弗特星系类别；

尘埃环（dust torus）：吸积盘外围（几何厚），红外辐射；

（相对论性）喷流（jet，~10%）：辐射覆盖包括射电在内的多个波段 → 决定射电辐射与否

![image-20261130201218938](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261130201218938.png)

电子同步辐射→射电波段辐射

$$
\nu=\frac{1}{2\pi}\frac{eB}{\gamma m_{e}c}\approx100\gamma^{-1}\left(\frac{B}{1G}\right)MHz
$$

#### 黑洞喷流的视超光速运动

喷流的自行速度：

$$
\frac{v^{\prime}}{c}=\frac{\beta\sin\theta}{1-\beta\cos\theta}\leq\beta\gamma
$$

极值： $\cos\theta_{\max}=\beta$

### 谱线

热冕（ADAF，几何厚光学薄）产生幂律谱的非热辐射：逆康普顿散射。

高能光子经（较冷）吸积盘反射，产生的反射能谱含有多条特征发射线，以铁K-alpha线最为显著。

### 测量 AGN 中 SMBH 的质量

#### 反响映射法

$$
M_{\mathrm{BH}}=f\frac{v_{\mathrm{BLR}}^{2}R_{\mathrm{BLR}}}{G}
$$

宽线区：Broad-Line Region (BLR)

 $v_{BLR}$：宽线区的线宽

 $f$：线性系数， $\sim1$，取决于几何和动力学模型

$R_{BLR}$：宽线区的尺度

$$
R_{_{BLR}}=c\cdot\tau
$$

利用AGN的时变特征，测量连续谱和线谱之间的时间延迟 $\tau$



## 临近宇宙的超大质量黑洞

### 临近宇宙有多少 SMBH

SMBH主要以吸积来获得质量 $\rightarrow$AGN光度正比于SMBH的质量增长速度 $\rightarrow$从AGN辐射的能量密度，可以估计SMBH的质量密度（Soltan论据）

$$
\rho_{\mathrm{SMBH}}^{\mathrm{QSO}}=\int_{0}^{\infty}dt\int_{0}^{\infty}\frac{(1-\epsilon)L}{\epsilon c^{2}}\Phi(L,t)dL
$$
星系的空间数密度：

$$
n_{\mathrm{Gal}}\approx6\times10^{-3}\mathrm{M p c}^{-3}
$$

星系光度服从Schechter函数分布（幂律函数+指数截断）；假定所有星系都与银河系质量类似。

平均每个星系的SMBH质量为

$$
\mathrm{\frac{\rho_{SMBH}}{n_{Gal}}}\approx7\times10^{7}\mathrm{M_{\odot}}
$$

几乎每个星系都应该存在超大质量黑洞！

### 对临近 SMBH 的搜索

势力范围大约
\[
r_{\rm infl} \equiv \frac{GM_{\rm BH}}{\sigma^{2}} \approx 1 - 100 \, \rm pc
\]
需要极高的空间分辨率

#### 银河系中心的 SMBH

测量到广义相对论效应：引力红移效应；史瓦西进动。

#### 河外星系的 SMBH 搜寻

无碰撞体系的动力学方程

$$
\frac{\rho V^{2}}{r}=\frac{G M(r)\rho}{r^{2}}+\frac{d P_{\mathrm{e f f}}}{d r}
$$

$M(r)$：半径r以内的总质量（中心天体+恒星）

 $\rho(r)$：半径r处的质量密度

等效“压强” $P_{eff} = \rho \sigma_{r}^{2}$，其中 $\sigma_{r}$为沿径向的速度弥散（等效于热运动中的随机速度）

考虑动力学系统的各向异性后，得Jeans方程

$$
M(r)=\frac{V^{2}r}{G}+\frac{\sigma_{r}^{2}r}{G}\left[-\frac{d\ln\rho_{t}}{d\ln r}-\frac{d\ln\sigma_{r}^{2}}{d\ln r}-\left(1-\frac{\sigma_{\theta}^{2}}{\sigma_{r}^{2}}\right)-\left(1-\frac{\sigma_{\phi}^{2}}{\sigma_{r}^{2}}\right)\right]
$$
利用速度弥散以及旋转曲线的特征来确定

![image-20261207195522407](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261207195522407.png)

除恒星外，也可利用SMBH周围气体的运动来测量黑洞质量。

#### 利用 maser 观测

GC 4258水脉泽观测：

脉泽是微波波段的激光，

宽度窄，强度大，可以通过射电干涉阵列获得极高分辨率

![image-20261207195728455](./Black%20Hole%20and%20Compact%20Objects.assets/image-20261207195728455.png)

### SMBH 的形成和演化

黑洞质量 $M_{BH}$与星系（或星系核）中恒星的速度弥散 $\sigma$强相关，即 $M - \sigma$关系

$$
\frac{M_{\mathrm{B H}}}{10^{8}M_{\odot}}=C\left(\frac{\sigma}{200\mathrm{k m/s}}\right)^{\alpha}
$$

比例系数 $C \approx 2-3$，幂指数 $\alpha \approx 5$。
