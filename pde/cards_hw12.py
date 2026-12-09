# -*- coding: utf-8 -*-
# 第 12 周作业题卡: 习题 2 十章 + 习题 3 七题, 正面题干, 背面只写思路.
# 每条 (tag, front, back); 换行写 <br>; 不等式用 &lt; &gt;.

CARDS = [

# ---------------- 第 2 章 位势方程 ----------------
("pdeq::hw12",
 r"**week12 · 习题 2.1**<br><br>在 $B_{1/2}=\{(x,y)\in\mathbb{R}^2:x^2+y^2&lt;\frac14\}$ 上定义 $u=(x^2-y^2)(-\ln(x^2+y^2))^{\frac12}$ 于 $(x,y)\ne(0,0)$, $u(0,0)=0$, 以及 $f=-\frac{x^2-y^2}{x^2+y^2}(4(-\ln(x^2+y^2))^{-\frac12}+(-\ln(x^2+y^2))^{-\frac32})$ 于 $(x,y)\ne(0,0)$, $f(0,0)=0$.<br><br>试证: $u\in C^1(B_{1/2})\cap C^2(B_{1/2}\setminus\{0\})$, $f\in C^0(B_{1/2})$, 在 $B_{1/2}\setminus\{0\}$ 中 $\Delta u=f$; 但 $u\notin C^2(B_{1/2})$.",
 r"思路: 写极坐标看结构, $L=-\ln r^2$ 只含 $r$, 角向因子 $x^2-y^2=r^2\cos2\theta$ 让 $\Delta u$ 的径向三项与角向项同乘一个 $\cos2\theta$, 合并后 $L^{\frac12}$ 的系数 $2-4+2$ 恰好为零, 只剩 $L^{-\frac12}$ 与 $L^{-\frac32}$, 故 $\Delta u=f$ 且有极限 $f(0)=0$, 即 $f$ 连续.<br><br>正则性: $u=O(r^2L^{\frac12})$, $\nabla u=O(rL^{\frac12})$, 都连续, 故 $u\in C^1$; 而二阶导数里 $L^{\frac12}$ 的项不被抵消, 按 $(-\ln r^2)^{\frac12}$ 缓慢发散, 故 $u\notin C^2$.<br><br>要点: $L$ 的半次幂比任何 $r^\alpha$ 都慢, 正好卡在 $C^1$ 与 $C^2$ 之间; $\Delta u\in C^0$ 只给 $C^1$, 要 $C^{2,\alpha}$ 必须 $f\in C^\alpha$, 这是 Schauder 估计的临界, 不是技术缺陷."),

("pdeq::hw12",
 r"**week12 · 习题 2.5**<br><br>设 $\Omega\subset\mathbb{R}^n$ 有界, $\varphi\in C^0(\partial\Omega)$, $u\in C^2(\Omega)\cap C^0(\bar\Omega)$ 解 $\Delta u=u^3-u$ 于 $\Omega$, $u=\varphi$ 于 $\partial\Omega$. 证明: 若 $\max_{\partial\Omega}\lvert\varphi\rvert\le1$, 则 $\max_{\bar\Omega}\lvert u\rvert\le1$.",
 r"思路: 先读 $f(u)=u^3-u$ 的符号, 零点为 $-1$, $0$, $1$, 在 $(-\infty,-1)$ 与 $(0,1)$ 上为负, 在 $(-1,0)$ 与 $(1,\infty)$ 上为正, 故 $[-1,1]$ 是不变区间.<br><br>若 $u$ 在某点大于 $1$, 就在 $\bar\Omega$ 上取到正极大, 这个极大不能在内点 ($\Delta u\le0$ 但 $u^3-u&gt;0$ 矛盾), 只能在边界, 而边界上 $\varphi\le1$; $u&lt;-1$ 同法取负极小.<br><br>结论: 上下界只由边界值与 $f$ 的零点定, 与 $\Omega$ 的尺寸无关, 这是极值原理把非线性项变成符号条件的样子."),

("pdeq::hw12",
 r"**week12 · 习题 2.6**<br><br>设 $\Omega\subset\mathbb{R}^n$ 有界, $f\in C^0(\bar\Omega)$, $\varphi\in C^0(\partial\Omega)$. 证明外问题 $\Delta u=f$ 于 $\mathbb{R}^n\setminus\bar\Omega$, $u=\varphi$ 于 $\partial\Omega$, $\lim_{x\to\infty}u(x)=0$ 的解在 $C^2(\mathbb{R}^n\setminus\bar\Omega)\cap C^0(\mathbb{R}^n\setminus\Omega)$ 中唯一且稳定 (解连续依赖边界数据).",
 r"思路: 唯一性靠把无穷远这条“边界”压成一点. 三维用 Kelvin 反演 $y=x/\lvert x\rvert^2$, $v=\lvert x\rvert^{2-n}u$ 在球内调和, $\lim_{x\to\infty}u=0$ 变成 $0$ 处的可去奇点, 于是归到有界区域上的极值原理; 二维没有这种压平, 只能靠 $\lim_{x\to\infty}u=0$ 把常数模掉, 否则 $u\equiv C$ 就是零方程的另一个解.<br><br>稳定性取差解 $w=u_1-u_2$, 调和, $w|_{\partial\Omega}=\varphi_1-\varphi_2$, $w\to0$; 在 $\Omega_R=\Omega\cap\{\lvert x\rvert&lt;R\}$ 上用极值原理, 再令 $R\to\infty$ 得 $\sup\lvert w\rvert\le\max\lvert\varphi_1-\varphi_2\rvert$.<br><br>要点: 外问题的“边界”是 $\partial\Omega$ 加无穷远, 两个条件缺一个, 唯一性就塌."),

("pdeq::hw12",
 r"**week12 · 习题 2.9**<br><br>设 $\varphi\in C^0(\mathbb{R}^{n-1})\cap L^\infty(\mathbb{R}^{n-1})$, $u(x)=\frac{2x_n}{\omega_n}\int_{\mathbb{R}^{n-1}}\frac{\varphi(y')}{(\lvert x'-y'\rvert^2+x_n^2)^{\frac n2}}dy'$ (上半空间 Poisson 公式). 试证: $u\in C^\infty(\mathbb{R}^n_+)\cap L^\infty(\mathbb{R}^n_+)$, $\Delta u=0$ 于 $\mathbb{R}^n_+$, 且 $\lim_{x\to x_0}u(x)=\varphi(x_0)$ 对每个 $x_0\in\partial\mathbb{R}^n_+$.",
 r"思路: 三件事分开做. 光滑性: 核 $P=2x_n/(\omega_n\lvert x-y\rvert^n)$ 在 $x_n&gt;0$ 内解析且 $\Delta_xP=0$, $\varphi$ 有界使积分在每个紧集上一致收敛, 于是可逐次求导, 调和性由 $\Delta_xP=0$ 带出来.<br><br>有界性: $\int_{\mathbb{R}^{n-1}}P\,dy'=1$, 故 $\lvert u\rvert\le\lVert\varphi\rVert_\infty$.<br><br>边界极限不靠一致收敛: 把积分按 $\lvert y'-x_0'\rvert&lt;\delta$ 与 $&gt;\delta$ 切开, 前段用核质量为 $1$ 加 $\varphi$ 的连续性, 后段用 $\int_{\lvert y'-x_0'\rvert&gt;\delta}P\to0$ ($x_n\to0$). 这就是“逼近恒等核”的标准三步."),

("pdeq::hw12",
 r"**week12 · 习题 2.10**<br><br>设 $B_r=\{x\in\mathbb{R}^n:\lvert x\rvert&lt;r\}$, $f\in C^0(\bar B_r)$, $\varphi\in C^0(\partial B_r)$, $u\in C^2(B_r)\cap C^0(\bar B_r)$ 解 $\Delta u=f$ 于 $B_r$, $u=\varphi$ 于 $\partial B_r$. 证明: $n\ge3$ 时 $u(0)=\frac1{\omega_nr^{n-1}}\int_{\partial B_r}\varphi\,dS+\frac1{(n-2)\omega_n}\int_{B_r}(\frac1{r^{n-2}}-\frac1{\lvert x\rvert^{n-2}})f\,dx$; $n=2$ 时 $u(0)=\frac1{2\pi r}\int_{\partial B_r}\varphi\,dS+\frac1{2\pi}\int_{B_r}(\ln\lvert x\rvert-\ln r)f\,dx$.",
 r"思路: 从 Green 表示 $u(0)=\int_{\partial B_r}\varphi\frac{\partial G}{\partial\nu}dS+\int_{B_r}Gf\,dx$ 出发, 球心的特殊之处是 $\partial G/\partial\nu=1/(\omega_nr^{n-1})$ 与方向无关, 这一项纯粹是球面平均; $G(0,y)=\Gamma(\lvert y\rvert)-\Gamma(r)$ 就是体内那一项.<br><br>分析上的意思: 第一条是平均值性质, 第二条是 $f$ 的加权修正; $n\ge3$ 时 $G&gt;0$ 修正恒正, $n=2$ 时 $\ln\lvert x\rvert-\ln r&lt;0$ 修正恒负, 符号反了, 所以两个公式不能统一写.<br><br>顺带看出: $f\ge0$ 时 $u(0)$ 不小于边界平均 ($n\ge3$), 这与极值原理同向."),

("pdeq::hw12",
 r"**week12 · 习题 2.12**<br><br>求 Laplace 方程在单位圆外部区域 $\Omega=\mathbb{R}^2\setminus B_1(0)$ 上的 Green 函数.",
 r"思路: 外部区域的极点 $x$ 满足 $\lvert x\rvert&gt;1$, 镜像点仍取反演 $x^*=x/\lvert x\rvert^2$, 它在圆内; 边界上 $\lvert y\rvert=1$ 时有 $\lvert y-x^*\rvert=\lvert y-x\rvert/\lvert x\rvert$, 于是 $G=\frac1{2\pi}\ln\frac{\lvert y-x\rvert}{\lvert x\rvert\lvert y-x^*\rvert}$ 在圆周上为零, 在 $\lvert y\rvert&gt;1$ 内关于 $y$ 调和, 极点的对数奇性系数正确.<br><br>要点: 二维基本解是 $\ln$, 图像上补的不是常数而是 $\ln\lvert x\rvert$; 无穷远 $G\to-\frac1{2\pi}\ln\lvert x\rvert$, 不再趋于零, 这正是二维外问题要另加“有界”或“$u\to0$”的原因.<br><br>外部区域在圆周上的外法向背离圆心, 与内部区域相反, 用 Green 表示时法向导数的符号要跟着改, 这是外问题最容易错的一处."),

("pdeq::hw12",
 r"**week12 · 习题 2.14**<br><br>设 $\mathbb{R}^2_+=\{(x_1,x_2):x_2&gt;0\}$, 求 Dirichlet 问题 $\Delta u=0$ 于 $\mathbb{R}^2_+$, $u|_{x_2=0}=\frac1{1+x_1^2}$ 的解.",
 r"思路: 直接套上半平面 Poisson 公式 $u=\frac{x_2}{\pi}\int_{-\infty}^{\infty}\frac{\varphi(t)}{(x_1-t)^2+x_2^2}dt$, 取 $\varphi(t)=1/(1+t^2)$.<br><br>这个 $\varphi$ 本身就是核在点 $(0,-1)$ 的像, 卷积不改变形状, 只把参数平移, 得 $u=\frac{x_2+1}{x_1^2+(x_2+1)^2}$.<br><br>收工只需核对三件事: 在 $x_2&gt;0$ 内调和 (它是下半平面点 $(0,-1)$ 的 Poisson 核), $x_2\to0^+$ 时趋于 $1/(1+x_1^2)$, 在 $\mathbb{R}^2_+$ 上有界; 由外问题唯一性即解."),

("pdeq::hw12",
 r"**week12 · 习题 2.19**<br><br>设 $\Omega\subset\mathbb{R}^n$ ($n\ge3$) 有界, $x_0\in\partial\Omega$. 证明: 问题 $\Delta u=0$ 于 $\Omega$, $u=0$ 于 $\partial\Omega\setminus\{x_0\}$ 在 $C^2(\Omega)\cap C^0(\bar\Omega\setminus\{x_0\})$ 中的有界解恒为零.",
 r"思路: 用基本解当屏障. 记 $r=\lvert x-x_0\rvert$, 取 $w=M(\varepsilon/r)^{n-2}$, 它在 $\Omega_\varepsilon=\Omega\cap\{r&gt;\varepsilon\}$ 内调和, 在 $r=\varepsilon$ 上 $w=M\ge\lvert u\rvert$, 在 $\partial\Omega\setminus\{x_0\}$ 上 $w\ge0=u$.<br><br>极值原理给 $\lvert u\rvert\le M(\varepsilon/r)^{n-2}$, 固定 $x$ 令 $\varepsilon\to0$ 得 $u(x)=0$; 用上了 $u$ 有界, 否则 $M$ 不存在.<br><br>要点: 单个孤立点压不住调和函数, 是高维才有的事 — 二维只有 $\ln$, $r\to0$ 时屏障不趋于零, 结论就不成立, 所以条件写 $n\ge3$."),

("pdeq::hw12",
 r"**week12 · 习题 2.20**<br><br>求下列区域上 Laplace 方程 Dirichlet 问题的 Green 函数:<br><br>- 四分之一平面 $\Omega=\{x_1&gt;0,x_2&gt;0\}$<br>- 上半单位圆 $\Omega=\{x_1^2+x_2^2&lt;1,x_2&gt;0\}$",
 r"思路: 两问都是镜像法, 但镜像来自两种对合: 直线反射 $(x_1,x_2)\to(\pm x_1,\pm x_2)$ 与圆周反演 $x\to x/\lvert x\rvert^2$. Green 函数就是在像点上放符号相反的源, 让边界上成对抵消.<br><br>四分之一平面: 先关于 $x_2=0$ 反射, 再关于 $x_1=0$ 反射, 四个点符号 $+$, $-$, $-$, $+$, 两轴上都剩零.<br><br>上半单位圆: 圆弧用反演, 直径用反射, 四个点 (两个在圆弧侧, 两个在直径侧); 关键是反演与反射不可交换, 符号要按“跨过哪条边界一次就变一次”来定, 跨两次回正.<br><br>要点: 能不能镜像, 看区域的边界是不是由反射不变集或圆周组成; 上半单位圆两者都有, 才需要四次."),

("pdeq::hw12",
 r"**week12 · 习题 2.22**<br><br>设 $\Omega$ 是 $\mathbb{R}^2$ 的有界区域且满足内圆条件, $\varphi\in C^0(\partial\Omega)$. 试证外问题 $\Delta u=0$ 于 $\mathbb{R}^2\setminus\bar\Omega$, $u=\varphi$ 于 $\partial\Omega$, $u$ 在 $\mathbb{R}^2\setminus\Omega$ 上有界, 在 $C^2(\mathbb{R}^2\setminus\bar\Omega)\cap C^0(\mathbb{R}^2\setminus\Omega)$ 中存在唯一解.",
 r"思路: 唯一性靠两条边界: 差解在 $\partial\Omega$ 上为零, 在无穷远有界, 二维有界调和在外部区域只有常数, 而边界上为零故该常数为零.<br><br>存在性走 Perron: 上解族非空 (取大常数), 取上包络再磨光, 需证明它在每个边界点连续地取到 $\varphi$; 内圆条件正是给出屏障: 在切点的小圆里构造一根在边界点为零, 其余处严格为正的调和函数, 用它把包络夹住.<br><br>要点: 二维外问题没有三维的 Kelvin 压平, “有界”这一条是替代品; 内圆条件是边界正则性的几何充分条件, 换成单点不可."),

# ---------------- 第 3 章 热传导方程 ----------------
("pdeq::hw12",
 r"**week12 · 习题 3.1**<br><br>设 $\varphi\in C^0(\partial_pQ_T)$, $c&gt;0$ 为常数. 若 $u\in C^{2,1}(Q_T)\cap C^0(\bar Q_T)$ 解 $u_t-\Delta u-cu=0$ 于 $Q_T$, $u=\varphi$ 于 $\partial_pQ_T$, 证明: 在 $\bar Q_T$ 上 $\lvert u\rvert\le e^{cT}\max_{\partial_pQ_T}\lvert\varphi\rvert$.",
 r"思路: 令 $v=e^{-ct}u$, 则 $v_t-\Delta v=e^{-ct}(u_t-\Delta u-cu)=0$, 低阶项被时间因子吃掉, $v$ 满足标准热方程.<br><br>对 $v$ 用弱极值原理: $\lvert v\rvert\le\max_{\partial_pQ_T}\lvert\varphi\rvert$ (抛物边界含侧边与底边, 不含上底, 故 $T$ 只在最后出现); 再乘回 $e^{ct}\le e^{cT}$.<br><br>要点: 反应项只改增长上界, 不改极值原理的可用性; 换成有界的 $c(x,t)$ 也照做, 只是因子变成 $e^{\int c}$."),

("pdeq::hw12",
 r"**week12 · 习题 3.2**<br><br>设 $l$, $T$, $b$, $u_0&gt;0$. 若 $u\in C^{2,1}((0,l)\times(0,T))$, $u_x\in C^0([0,l]\times[0,T])$, 且 $u_t-u_{xx}=0$ ($0&lt;x&lt;l$, $0&lt;t\le T$), $u(x,0)=0$ ($0\le x\le l$), $u_x(0,t)+b(u_0-u(0,t))=0$, $u(l,t)=0$, 证明: 在 $[0,l]\times[0,T]$ 上 $0\le u\le u_0$.",
 r"思路: 上界只看 $x=0$ 端. 若 $u$ 在 $x=0$ 取到大于 $u_0$ 的极大, Hopf 引理给外法向导数 $-u_x(0,t)&gt;0$, 即 $u_x(0,t)&lt;0$, 而 Robin 条件给 $u_x(0,t)=b(u(0,t)-u_0)&gt;0$, 矛盾.<br><br>下界同法: 若 $u$ 在 $x=0$ 取到小于 $0$ 的极小, Hopf 给 $-u_x(0,t)&lt;0$, 即 $u_x(0,t)&gt;0$, 而 $u(0,t)&lt;u_0$ 时 $u_x=b(u-u_0)&lt;0$, 矛盾.<br><br>另外三处不用 Hopf: $x=l$ 上 $u=0$ 掐住, $t=0$ 上 $u=0$ 掐住, 内部由极值原理. 要点是 $b&gt;0$ 决定 $u_x$ 与 $u-u_0$ 同号, 若 $b&lt;0$ 结论就反了 (冷边界加热情形)."),

("pdeq::hw12",
 r"**week12 · 习题 3.5**<br><br>用 Fourier 变换求 $u_t-a^2u_{xx}-bu_x-cu=f$ ($-\infty&lt;x&lt;+\infty$, $t&gt;0$), $u(x,0)=\varphi(x)$ 的形式解, $a$, $b$, $c$ 为常数.",
 r"思路: 对 $x$ 作变换, 方程变成一阶 ODE $\hat u_t+(a^2\xi^2-ib\xi-c)\hat u=\hat f$, 三个因子相乘: $e^{-a^2\xi^2t}$ 是热核 (扩散), $e^{ib\xi t}$ 是平移 (对流), $e^{ct}$ 是反应放大.<br><br>反演按卷积写: 热核与平移合起来把 $\varphi$ 化成 $\varphi(x-y+bt)$ 的积分; 非齐次项用 Duhamel: $\int_0^t e^{c(t-\tau)}$ 乘热核再对 $\tau$ 积.<br><br>要点: 三项各管一件事且互不干扰 — 二阶项扩散, 一阶项只搬位置, 零阶项只改幅度; 这也是二阶方程加低阶项后仍能写出显式核的原因."),

("pdeq::hw12",
 r"**week12 · 习题 3.6**<br><br>解 Cauchy 问题 $u_t-u_{xx}=0$, $u(x,0)=\sin x$, $-\infty&lt;x&lt;+\infty$, $t&gt;0$.",
 r"思路: $\sin x$ 是 $-\partial_{xx}$ 在 $\mathbb{R}$ 上的特征函数, 特征值 $1$; 热半群作用上去只乘 $e^{-t}$, 故 $u=e^{-t}\sin x$, 代入即验.<br><br>要点: 这条把求解变成“看初值落在哪个特征方向上” — 频率 $\xi$ 的分量按 $e^{-\xi^2t}$ 衰减, 高频先死, 这就是热解立刻变 $C^\infty$ 的来源, 也是与波动的分水岭: 那边只乘 $e^{\pm i\xi t}$, 幅度不变."),

("pdeq::hw12",
 r"**week12 · 习题 3.8**<br><br>设 $Lu=u_t-\Delta u+\lvert\nabla u\rvert$. 证明对 $L$ 成立比较原理: 若 $u,v\in C^{2,1}(Q_T)\cap C^0(\bar Q_T)$ 满足 $Lu\le Lv$ 于 $Q_T$, $u\le v$ 于 $\partial_pQ_T$, 则在 $\bar Q_T$ 上 $u\le v$.",
 r"思路: 令 $w=u-v$. 在 $\{w&gt;0\}$ 内用 $\lvert\nabla u\rvert-\lvert\nabla v\rvert\ge-\lvert\nabla w\rvert$ (绝对值是 $1$-Lipschitz), 得 $w_t-\Delta w-\lvert\nabla w\rvert\le0$.<br><br>关键一步: 内部的严格正极大处 $\nabla w=0$, 非线性项自动消失, 不等式退化成 $w_t-\Delta w\le0$, 与 $w_t\ge0$, $\Delta w\le0$ 矛盾; 要处理等号就改看 $w-\varepsilon t$, 得 $w\le\varepsilon t$ 再令 $\varepsilon\to0$.<br><br>要点: 一阶非线性项只要满足“耗散型” Lipschitz 估计, 就只添 $-\lvert\nabla w\rvert$ 这一项, 不破坏比较; 改成 $+\lvert\nabla u\rvert$ 的方向就未必."),

("pdeq::hw12",
 r"**week12 · 习题 3.9**<br><br>设 $h&gt;0$, $u(x,t;h)$ 是 $u_t-a^2u_{xx}=0$, $u(x,0)=\frac1h$ ($\lvert x\rvert\le h$), $u(x,0)=0$ ($\lvert x\rvert&gt;h$) 由 Poisson 公式给出的形式解. 证明: $\lim_{h\to0^+}u(x,t;h)=\frac1{a\sqrt{\pi t}}e^{-\frac{x^2}{4a^2t}}$, $t&gt;0$.",
 r"思路: 先看质量, $\int u(x,0;h)dx=2$, 不是 $1$; 故极限是 $2$ 倍热核, 系数 $\frac1{a\sqrt{\pi t}}$ 正是 $2\cdot\frac1{2a\sqrt{\pi t}}$, 这一条对不上就说明系数算错了.<br><br>做法: 代入 Poisson 公式, 对 $y\in[-h,h]$ 用热核关于 $y$ 的连续性, $\frac1{2h}\int_{-h}^{h}K(x-y,t)dy\to K(x,t)$.<br><br>要点: 等价的看法是 $\frac1h\chi_{[-h,h]}\to2\delta_0$ 弱收敛, 热核是有界连续核, 弱收敛即可穿过积分; 这里不需要一致收敛."),

("pdeq::hw12",
 r"**week12 · 习题 3.11**<br><br>求 $f(x)=\cos ax^2$ 的 Fourier 变换 ($a\ne0$ 为常数), 并比较变换前后的图像.",
 r"思路: 先算 $\int e^{i(ax^2-xy)}dx$, 配方成 $a(x-\frac{y}{2a})^2-\frac{y^2}{4a}$, 平移把 $y$ 全部赶到相位里, 再用 Fresnel 积分 $\int e^{iax^2}dx=\sqrt{\pi/\lvert a\rvert}\,e^{i\frac{\pi}{4}\operatorname{sgn}a}$, 取实部得 $\hat f=\sqrt{\pi/\lvert a\rvert}\cos(\frac{y^2}{4a}-\frac{\pi}{4}\operatorname{sgn}a)$.<br><br>图像: 两边都是等幅调频波, 原函数的瞬时频率 $2ax$ 随 $\lvert x\rvert$ 线性增, 变换后变成 $y/(2a)$ — 扫频速度取倒数, 幅度乘 $\sqrt{\pi/\lvert a\rvert}$.<br><br>要点: 线性调频信号在 Fourier 变换下仍是线性调频, 这是时频分析里 chirp 的基本事实; 变换不把振荡抹平, 只是把“频率随时间变”换成“频率随位置变”的另一种排布."),
]