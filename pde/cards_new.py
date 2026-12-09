# -*- coding: utf-8 -*-
# PDE 卡组重做: 86 张知识点按讲义节合并, 删 35 张自造计算卡.
# 每条 (tag, front, back); 换行写 <br>; 不等式用 &lt; &gt;.

CARDS = [
# ---------------- 第 1 章 ----------------
("pde::1",
 r"热传导方程怎么从守恒律导出? “各向同性”与“无内热源”各在哪一步用掉? 定解条件的条数由什么决定?",
 r"取 $[x,x+h]$ 写能量平衡 $\frac{\mathrm d}{\mathrm dt}\int cu=q(x)-q(x+h)+\int f$, 令 $h\to0$ 用积分中值定理得 $cu_t=-q_x+f$, 再代 $q=-ku_x$ 得 $cu_t=ku_{xx}+f$; 三维同法得 $u_t=a^2\Delta u$, $a^2=k/(c\rho)$."
 r"<br><br>$k$ 是标量即用了各向同性; $f\equiv0$ 才是无内热源."
 r"<br><br>条数由方程对该方向的阶数定: 对 $t$ 一阶给一个初值, 二阶给两个; 空间二阶故两侧边界各一条, 与时间方向无关. 于是热传导一初值加一边界, 波动两初值加一边界."),

("pde::1",
 r"集中力 $P\delta(x-x_0)$ 为什么逼出弱解? 光滑性假设省掉之后, 哪一个条件补不上?",
 r"在 $x_0$ 两侧取小区间积分再令 $\varepsilon\to0$: 含 $u_{tt}$ 的项为 $O(\varepsilon)$, 只剩 $-a^2[u_x]_{x_0-}^{x_0+}=P$, 故 $u_x$ 有一个 $P/a^2$ 的跳跃, $u\notin C^1$."
 r"<br><br>模型没错, 是古典解要求 $u\in C^2$ 过强, 属弱解. 同一件事的另一面是 Tikhonov 反例: 热方程初值问题不给增长条件时解不唯一."),

("pde::1",
 r"ODE 初值问题: Peano, Picard–Lindelöf, Cauchy–Kovalevskaya 各要什么条件? 用 $u'=\sqrt{\lvert u\rvert}$, $u(0)=0$ 说明连续为什么不够.",
 r"只连续 (Peano) 有解不唯一: $u\equiv0$ 与 $u=x^2/4$ ($x\ge0$) 都满足. 缺的是对 $u$ 的 Lipschitz 条件, $\sqrt{\lvert u\rvert}$ 在 $0$ 处斜率无界, 迭代映射不压缩."
 r"<br><br>连续加 Lipschitz 即 Picard. 再把右端加强成实解析 (C–K), 则解实解析且系数被逐阶钉死: $a_k=\frac{1}{k!}P_k(f(0,0),\dots,D^{k-1}f(0,0))$, $P_k$ 的系数只含非负整数, 与 $f$ 无关, 故没有自由度; 例 $u'=u^2+1$, $u(0)=0$ 给 $a_1=1$, $a_2=0$, $a_3=1/3$."
 r"<br><br>收敛性用强函数: 取 $F=\frac{M}{(1-x/R)(1-u/R)}$, 按 $1/(1-z)$ 放大可知任何在 $\lvert x\rvert,\lvert u\rvert\le R/2$ 内解析, 界为 $M$ 的 $f$ 都满足 $f\prec F$; $U'=F(x,U)$, $U(0)=0$ 有显式解 $\frac{U}{R}=1-\sqrt{1+2M\ln(1-x/R)}$, 根号内为 $1+O(x)$ 故解析, 由 $u\prec U$ 得原级数绝对收敛."),

("pde::1",
 r"C–K 为什么救不了 $C^\infty$ 的方程? Lewy 反例排除了哪种推广? 为什么它也不适用于初边值问题?",
 r"$L=\partial_x+\mathrm{i}\partial_y-2\mathrm{i}(x+\mathrm{i}y)\partial_t$ 的系数是多项式, 解析性毫无问题, 但存在 $f\in C^\infty(\mathbb R^3)$ 使 $Lu=f$ 在任何非空开集内无局部可积解. 故门槛是解析性本身, 不是技术假设, 不能减弱成 $C^\infty$."
 r"<br><br>另: 定理只给局部解, 且初值与边值是独立给定的, 而解析解由一点各阶导数决定整体, 与边值冲突."),

("pde::1",
 r"一阶拟线性方程: 为什么积分曲面一定是特征曲线的并? Cauchy 数据落在特征线上 ($\Delta\equiv0$) 时, 两种结局怎么分?",
 r"曲面上沿 $(a,b)$ 的切向量是 $(a,b,au_x+bu_y)=(a,b,c)$, 恰为特征向量场, 故特征曲线整条留在曲面内, 曲面是这些曲线的并; 反之由特征曲线并成, 且能写成 $z=u(x,y)$ 的曲面自动满足方程."
 r"<br><br>$\Delta=aY'-bX'=0$ 分两种. 一是 $\Gamma$ 本身是特征线: $u_x+u_y=1$, $u|_{x=y}=x$ 给 $\Delta=1-1=0$, 特征线整条落在 $x=y$ 内, $(\tau,s)$ 反解不出 $(x,y)$, 但 $u=x+g(x-y)$ 对任意 $g$ ($g(0)=0$) 都是解, 无穷多. 二是 $\Gamma$ 与特征方向不平行: $u_x+u_y=u$, $u|_{x=y}=1$ 的特征线投影退化为直线, $s$ 消不掉, 无解."),

("pde::1",
 r"一阶方程的三个典型解: 行波, 隐式解, 半线性爆破. 各自的适用范围由什么定?",
 r"$cu_x+u_y=0$, $u(x,0)=h(x)$: 特征线 $x=s+c\tau$, $y=\tau$, 得 $u=h(x-cy)$, 整条直线平移, 波速 $c$; $h$ 的折点沿特征线传, 不抹平."
 r"<br><br>$uu_x+u_y=1$, $\Gamma:x=s$, $y=s$, $u=0$: $\dot x=z$, $\dot y=1$, $\dot z=1$ 给 $y=s+\tau$, $z=\tau$, $x=s+\tau^2/2$, 消参数得 $z^2-2z-2(x-y)=0$, 取负支 $u=1-\sqrt{1+2(x-y)}$, 只在 $x-y\gt -1/2$ 有定义, 那是 Jacobi 行列式退化处, 也是 $u_y\to\infty$ 处."
 r"<br><br>$u_x+u_y=u^2$, $u(0,y)=e^{-y^2}$: 解得 $u=1/(e^{(y-x)^2}-x)$, 分母为零的曲线即爆破面, 正是特征线开始相交处, 之后解不再单值."),

("pde::1",
 r"二阶方程的特征方程怎么来? 三种类型怎么判? 为什么说双曲与椭圆是开性质而抛物不是? 怎么化标准形?",
 r"沿 $C:(f(s),g(s))$ 对数据求 $s$ 导数, 与方程联立得关于 $u_{xx},u_{xy},u_{yy}$ 的三元方程组; 系数行列式 $a_{11}g'^2-2a_{12}f'g'+a_{22}f'^2=0$ 即特征方程, 它为零时二阶导数不被 Cauchy 数据确定, 数据放特征线上一般无解或不唯一."
 r"<br><br>$\Delta=a_{12}^2-a_{11}a_{22}$: $\Delta\gt0$ 双曲 (两族实特征线), $\Delta\lt0$ 椭圆 (无), $\Delta=0$ 抛物 (一族). $\Delta$ 连续, 严格正负在邻域内保持, 故双曲与椭圆是开条件; $\Delta=0$ 是等号, 一点成立推不到邻域, 必须逐点成立才算抛物."
 r"<br><br>例 $u_{xx}+2u_{xy}-3u_{yy}=0$: 特征方程 $y'^2-2y'-3=0$, $y'=3,-1$, 取 $\xi=y-3x$, $\eta=y+x$ 得 $u_{\xi\eta}=0$, $u=F(y-3x)+G(y+x)$; 两族特征线各取一个不变量作坐标, 一般双曲型都这样消去 $u_{\xi\xi}$ 与 $u_{\eta\eta}$."),

# ---------------- 第 2 章 ----------------
("pde::2",
 r"平均值性质: 陈述球面与球体两种形式, 说明它为什么等价于调和; 逆定理为什么不能直接对 $\Delta u$ 取符号?",
 r"球面平均 $u(x)=\frac{1}{\omega_nr^{n-1}}\int_{\partial B_r(x)}u$; 球体平均由球面平均对半径积分得 $\frac{n}{\omega_nr^n}\int_0^r\rho^{n-1}\int_{\partial B_\rho(x)}u$."
 r"<br><br>正定理: 对球用 Green 公式, $\Delta u=0$ 使通量为零, 平均与 $r$ 无关, 令 $r\to0$ 得 $u(x)$."
 r"<br><br>逆定理: 要证的正是 $\Delta u$ 的符号, 直接取号是循环. 先扰动 $u+\varepsilon\lvert x\rvert^2$, 其 $\Delta=\Delta u+2n\varepsilon\gt0$, 该点成为严格下调和点, 与平均值性质矛盾, 令 $\varepsilon\to0$ 得 $\Delta u\ge0$; 对 $-u$ 再来一次得 $\Delta u=0$. 关键是“严格”二字, 极值原理与平均值性质都只能先处理严格不等式."),

("pde::2",
 r"弱极值原理: 证明为什么要把 $u$ 换成 $u-\varepsilon t$ (椭圆情形加 $\varepsilon\lvert x\rvert^2$)? 它一次给出哪两件事?",
 r"不换时内部极大点只有 $\Delta u\le0$ 与 $u_t\ge0$, 两式相加可能恰为零, 得不出矛盾. 减去 $\varepsilon t$ 后 $u_t-a^2\Delta u\le-\varepsilon\lt0$, 内部极大点立即矛盾, 故最大值落在抛物边界; 再令 $\varepsilon\to0$ 丢掉 $\varepsilon T$. 椭圆情形同理, 加 $\varepsilon\lvert x\rvert^2$ 把 $\Delta\le0$ 变成严格负."
 r"<br><br>两件事: 唯一性 (两解之差调和且边界为零, 故恒零) 与最大模稳定性 $\max\lvert u_1-u_2\rvert\le\max\lvert\varphi_1-\varphi_2\rvert$, 常数就是 $1$. 这是无穷范数意义, 与能量法的 $L^2$ 稳定性并列."),

("pde::2",
 r"内部导数估计与 Liouville: 导数为什么被 $u$ 自身控制? 单侧有界的调和函数为什么也是常数?",
 r"把差商写成两个球面平均之差, 用平均值性质换成 $u$ 的积分, 差的绝对值压成 $\max\lvert u\rvert$ 乘距离: $\max_{B_{r/2}}\lvert\nabla u\rvert\le\frac{C}{r}\max_{B_r}\lvert u\rvert$. 尺度越大容许的导数越小, 系数里的 $r$ 就是这个尺度; 迭代得各阶估计, 故调和函数解析."
 r"<br><br>有界时 $\lvert\nabla u\rvert\le C\lVert u\rVert_\infty/R$, 令 $R\to\infty$ 得 $\nabla u=0$. 只假定 $u\ge0$ 时直接用 Harnack, 比较两点后让半径趋于无穷, 得 $u(x)=u(y)$."),

("pde::2",
 r"Harnack 不等式与 Harnack 收敛定理: 单调列的内闭极限为什么调和, 只逐点收敛为什么不行?",
 r"Harnack: 对 $0\lt r\lt R$, $\max_{B_r}u\le(\frac{R}{R-r})^n\min_{B_r}u$, 即非负调和函数在一侧有界就控住另一侧; 一维退化为 $u=ax+b$ 非负迫使 $a=0$."
 r"<br><br>单调列 $u_m-u_k\ge0$ 用 Harnack 把大范围的正压成局部振荡, 得等度连续与一致有界; Arzelà–Ascoli 给收敛子列, 单调性使整列收敛, 极限满足平均值性质故调和. 只逐点收敛可能收敛到不连续函数, 单调性必需."),

("pde::2",
 r"基本解: 为什么三维是 $\frac{1}{4\pi\lvert x\rvert}$, 二维多一个对数? 常数靠什么定? $-\Delta\Gamma=\delta_0$ 的源强从哪一项冒出来?",
 r"径向方程 $v''+\frac{n-1}{r}v'=0$ 给 $v'=Cr^{1-n}$: $n=3$ 时 $v'=Cr^{-2}$ 积分得 $-C/r$; $n=2$ 时 $v'=C/r$ 积分得对数, 维数不同只差增长率. 常数由通量归一 $-\int_{\partial B_r}D_r\Gamma\,\mathrm dS=1$ 定."
 r"<br><br>$\Gamma$ 在原点不可微, 经典意义下 $\Delta\Gamma$ 不存在: 挖去 $B_r$ 后在外壳用 Green 第二恒等式, 外边界项消失, 内球面项里 $\Gamma D_\nu\varphi\to0$, 而 $-\int\varphi D_\nu\Gamma\to-\varphi(0)$ (因 $D_\nu\Gamma=-\frac{1}{\omega_nr^{n-1}}$ 在球面上为常数)."),

("pde::2",
 r"Newton 位势为什么自动是 $C^1$, 而 $C^2$ 要单独立论? 解的有界性又排除了什么?",
 r"一阶导的核 $\lvert\nabla\Gamma\rvert\sim\lvert x-y\rvert^{1-n}$, 乘体积元 $r^{n-1}$ 得 $O(1)$, 可积, 故能在积分号下求导."
 r"<br><br>二阶导的核 $\lvert D^2\Gamma\rvert\sim\lvert x-y\rvert^{-n}$, 乘 $r^{n-1}$ 只剩 $r^{-1}$, 在原点对数发散, 必须借 $f$ 的连续性把奇性抵消出来. 这就是弱奇异核与强奇异核的分界."
 r"<br><br>配合 Liouville: $-\Delta u=f$, $u$ 有界时两解之差调和有界故为常数, 解在相差常数意义下唯一; 有界性排除的正是 $1/\lvert x\rvert$ 与 $\log\lvert x\rvert$ 型调和附加项."),

("pde::2",
 r"Green 表示公式两项各是什么角色? $G$ 怎么造? 为什么 $G(x,y)=G(y,x)$?",
 r"第一项 $\int_\Omega Gf$ 把源卷起来, 第二项 $-\int_{\partial\Omega}\varphi\,\partial_\nu G\,\mathrm dS$ 把边界值当边界上的源卷起来, $\partial_\nu G$ 就是 Poisson 核, 正性由 Hopf 引理给."
 r"<br><br>$G=\Gamma(x-y)-\phi^x$, 校正函数取成在 $\Omega$ 内调和, 在边界上等于 $\Gamma(x-y)$, 于是 $G=0$ 于 $\partial\Omega$."
 r"<br><br>对称性: 在 $x,y$ 各挖一个小球, 对两个源写 Green 第二恒等式, 令半径趋于零, 边界项因 $G|_{\partial\Omega}=0$ 只剩 $-G(x,y)+G(y,x)=0$. 本质是 Laplace 算子自伴, 与 $\Gamma(x-y)=\Gamma(y-x)$ 一致."),

("pde::2",
 r"镜像法: 半空间为什么取 $y^*=(y',-y_n)$? 球上为什么必须用反演点而不是镜像?",
 r"半空间取 $G=\Gamma(x-y)-\Gamma(x-y^*)$: $y_n=0$ 时 $\lvert x-y\rvert=\lvert x-y^*\rvert$, 故 $G=0$ 于边界; 由此得 Poisson 积分 $u(x)=\frac{2x_n}{\omega_n}\int_{\partial\mathbb R^n_+}\frac{\varphi(y)}{\lvert x-y\rvert^n}\,\mathrm dy$, 二维即 $\frac{1}{\pi}\int\frac{x_2}{(x_1-y_1)^2+x_2^2}\varphi\,\mathrm dy_1$."
 r"<br><br>球面不是平面, 普通镜像给不出 $\lvert x-y\rvert=\lvert x-\tilde y\rvert$; 反演点 $\tilde y=\frac{R^2}{\lvert y\rvert^2}y$ 满足 $\frac{\lvert x-\tilde y\rvert}{\lvert x-y\rvert}=\frac{R}{\lvert y\rvert}$ 于 $\lvert y\rvert=R$, 故取 $G=\Gamma(x-y)-(\frac{R}{\lvert y\rvert})^{n-2}\Gamma(x-\tilde y)$, 系数正是为对齐边界而设 (二维取 $1$). 球上 Poisson 公式 $u(x)=\frac{R^2-\lvert x\rvert^2}{\omega_nR}\int_{\lvert y\rvert=R}\frac{\varphi(y)}{\lvert x-y\rvert^n}\,\mathrm dS_y$."),

("pde::2",
 r"多次镜像与角域: 第一象限为什么要把 $\varphi$ 按四次反射延拓? 角域的指数为什么恰是 $\pi/\alpha$?",
 r"反射一条轴只消掉一条边上的边值, 另一条马上出非零值, 故两条轴各反射一次, 得四个象限的分片 $\pm\varphi$, 符号按反射次数奇偶定; 上半球同理, 先对平面反射再对球面反演."
 r"<br><br>角域 $\lbrace0\lt\theta\lt\alpha\rbrace$: 令 $u=r^\beta\Theta(\theta)$, $\Delta u=0$ 给 $\Theta''+\beta^2\Theta=0$, 边值 $\Theta(0)=\Theta(\alpha)=0$ 故 $\Theta=\sin(\beta\theta)$ 且 $\sin(\beta\alpha)=0$, 即 $\beta=\pi/\alpha$."
 r"<br><br>$\alpha\gt\pi$ 时 $\beta\lt1$, 梯度 $\sim r^{\beta-1}$ 在顶点发散: 导数不有界, 函数值仍连续."),

("pde::2",
 r"可去奇点与 Hopf 引理: 有界调和函数在孤立点为什么可去? Hopf 为什么非要内切球?",
 r"在去心邻域写 Green 表示, 只多一个球面项 $\int_{\partial B_r}(\Gamma D_\nu u-uD_\nu\Gamma)$; 有界时第一项为 $O(r\lvert\log r\rvert)$ 或 $O(r)$, 第二项由 $D_\nu\Gamma\sim r^{1-n}$ 压成 $O(r)$, 随 $r\to0$ 消失, 剩下的仍是 $x$ 处的调和函数, 故可延拓. 若有 $1/\lvert x\rvert^{n-2}$ 型增长则不可去, 这正是基本解存在的理由."
 r"<br><br>Hopf: 取 $w=\mathrm e^{-\lambda\lvert x\rvert^2}-\mathrm e^{-\lambda R^2}$, 球内为正且 $\lambda$ 大时 $\Delta w\gt0$; 对 $u+\varepsilon w$ 用弱极值原理得边界法向导数的正下界. $w$ 的形状依赖落在 $\Omega$ 内的球, 故必须有内切球; 内凹角点可能仍正则, 但那要另找障碍函数."),

("pde::2",
 r"外问题唯一性: 为什么二维要假定 $u$ 在无穷远有界, 三维只要 $u\to0$?",
 r"二维基本解是 $\log\lvert x\rvert$ 型, 无穷远只缓慢增长, 不额外限制就允许再加 $a\log\lvert x\rvert$, 解不唯一; 必须把无穷远当一个边界点, 用有界性钉住."
 r"<br><br>三维是 $1/\lvert x\rvert$, 在无穷远衰减, 差值调和且趋于零, 在外区域上用极值原理挤成零."),

("pde::2",
 r"强极值原理与 Perron 方法: 为什么内部取到最大值就恒为常数? 上确界为什么自动调和? 边界值还差什么?",
 r"弱原理只说最大值在边界达到; 强原理说内部某点取到最大值则整个连通区域恒等于该值. 证明取最大值点集 $E$: 用 Harnack 证 $E$ 开, 由连续性证 $E$ 闭, 连通性给 $E=\Omega$."
 r"<br><br>Perron: $\mathcal S=\lbrace v$ 下调和且 $\limsup_{x\to\zeta}v\le g(\zeta)\rbrace$, $u=\sup_{\mathcal S}v$; 上界由常数, 下界由 $-$常数控制, 故上确界有限; 局部调和提升仍在类内, 于是 $u$ 满足平均值性质, 加半连续性即内部调和. 边界值要另加正则边界点."),

("pde::2",
 r"孤立边界点为什么不正则? 正则是拓扑性质还是容量性质?",
 r"在 $\Omega=B_1\setminus\lbrace0\rbrace$ 上取 $g(0)=1$, 其余为零, Perron 解在原点趋近 $0$ 而非 $1$: 每个下函数在原点附近都被“内部零边值”压制, 正障碍函数存活不了, 孤立点容量为零."
 r"<br><br>故正则是容量性质, 不是拓扑性质. 相应地外球条件只是充分条件: 内凹顶点仍正则, 只要换障碍函数 (第 5 章)."),

("pde::2",
 r"Neumann 与混合边值: 相容条件是什么? 为什么解只到相差常数? 混合边值为什么不能直接用 Dirichlet 的 Green 函数?",
 r"对 $\Delta u=0$ 积分并用散度定理得 $\int_{\partial\Omega}g\,\mathrm dS=0$: 净通量必须为零. 常数调和且法向导数为零, 故解差一个常数, 通常再钉 $\int_\Omega u=0$."
 r"<br><br>混合边值时 Dirichlet 的 $G$ 在全边界为零, 表示公式里 Neumann 段的 $\int u\,\partial_\nu G$ 不消失而 $u$ 未知; 要另造在 Dirichlet 段为零, Neumann 段法向导数为零的 $G$, 一般解不出, 只能走变分或 Perron 类方法."),

("pde::2",
 r"离散与粘性解: 五点格式为什么保持极值原理? 粘性解为什么用“检验函数触碰”下定义, 比较原理为什么不能白拿?",
 r"五点格式即 $u_{ij}=\frac14(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1})$, 每点等于四邻平均, 于是极值原理, 最大值原理, Perron 式论证逐字搬得动; 连续与离散在“平均加极值”这一层同构, 离散 Green 函数对称正定, 差分矩阵是 M 矩阵."
 r"<br><br>$F(D^2u)=0$ 在 $u$ 不可微处无意义, 粘性解改定义成: 任一光滑 $\phi$ 从上方触碰 $u$ 于 $x_0$, 则 $F(D^2\phi)\le0$. 比较原理要用 $u-v-\varepsilon\lvert x\rvert^2$ 造严格极大点再代入, 需 $F$ 的单调性与椭圆性, 不是定义的直接推论."),

# ---------------- 第 3 章 ----------------
("pde::3",
 r"抛物边界为什么不含上底? 若把它算进去会怎样? Tikhonov 反例说明唯一性缺的是什么?",
 r"热方程只沿 $t$ 增方向演化, $t=T$ 上没有给任何数据, 极值原理本就不保证最大值落在那里; 若算作边界, 估计变成“解被自己的终值控制”, 终值本身待求, 是循环. 故抛物边界只取初始面加侧面."
 r"<br><br>Tikhonov: 取 $\psi=\mathrm e^{-1/t^2}$, 各阶导数在 $0$ 处为零, 令 $u=\sum_n\psi^{(n)}(t)\frac{x^{2n}}{(2n)!}$, 逐项求导得 $u_{xx}=\sum_n\psi^{(n+1)}\frac{x^{2n}}{(2n)!}=u_t$, 而 $u\to0$ ($t\to0^+$): 零初值有非零解. 该解在 $\lvert x\rvert\to\infty$ 极快增长, 故唯一性必须在增长类 (如 $\lvert u\rvert\le M\mathrm e^{Ax^2}$) 中谈."),

("pde::3",
 r"分离变量为什么就是“在特征基下展开”? 热与波在时间方向上为什么分岔?",
 r"ODE 里 $u=\sum c_i(t)v_i$, 用与 $v_i$ 作内积把耦合方程拆成 $c_i'=\lambda_ic_i$, 系数由初值在 $v_i$ 上的正交投影给出; 分离变量把 $v_i$ 换成 $X_n$, 内积换成 $\int_\Omega$, $\lambda_i$ 换成 $-\Delta$ 的特征值, 其余一字不改, 谱定理是它的抽象版本."
 r"<br><br>时间方向只照抄原方程对 $t$ 的阶: 一阶给 $\mathrm e^{-a^2\lambda_nt}$ 指数衰减, 二阶给 $\cos,\sin(a\sqrt{\lambda_n}t)$ 振荡. 于是热把初值抹平, 波把初值沿特征来回搬运而不衰减."),

("pde::3",
 r"特征值问题: 为什么 $\beta_1+\beta_2\gt0$ 时所有特征值严格正? 不同特征值为什么正交? 第三类边界的 $\mu_n$ 为什么唯一?",
 r"乘 $X$ 积分并分部积分得 Rayleigh 商 $\lambda\int_0^LX^2=\int_0^L\lvert X'\rvert^2+\frac{\alpha_1\lvert X'(0)\rvert^2+\beta_1\lvert X(0)\rvert^2}{\alpha_1+\beta_1}+\frac{\alpha_2\lvert X'(L)\rvert^2+\beta_2\lvert X(L)\rvert^2}{\alpha_2+\beta_2}\ge0$; 右端为零需 $X'\equiv0$ 且 $\beta_1\lvert X(0)\rvert^2=\beta_2\lvert X(L)\rvert^2=0$, 任一 $\beta_i\gt0$ 即矛盾. 两端都是第二类时 $\lambda=0$, $X\equiv1$: 绝热杆的极限是常温度."
 r"<br><br>正交: 两方程互乘相减, 左端是 $(X_\lambda X_\mu'-X_\mu X_\lambda')'$, 积分得 $(\lambda-\mu)\int X_\lambda X_\mu=W(L)-W(0)$; 边界条件使两个 Wronski 行列式为零 (两行成比例), 故正交."
 r"<br><br>第三类: $\tan(\mu L)=-\frac{1}{\sigma_2\mu}$, 左端在每个区间端点从 $-\infty$ 跳到 $+\infty$, 右端单调且取有限值, 故 $(n-\frac12)\frac{\pi}{L}\lt\mu_n\lt(n+\frac12)\frac{\pi}{L}$ 内恰有一个交点."),

("pde::3",
 r"非齐次方程与非齐次边界: 卷积项 $\int_0^t\mathrm e^{-a^2\lambda_n(t-\tau)}f_n\,\mathrm d\tau$ 是什么? 为什么必须先齐次化边界?",
 r"展开后 $T_n'+a^2\lambda_nT_n=f_n$, 积分因子解得齐次解加特解, 特解即“每个时刻的源按 $\mathrm e^{-a^2\lambda_n(t-\tau)}$ 衰减到当前”, 是源的记忆核; 波方程对应项换成 $\frac{\sin(a\sqrt{\lambda_n}(t-\tau))}{a\sqrt{\lambda_n}}$, 不衰减而是振荡."
 r"<br><br>先取 $w$ 满足边界数据, 令 $u=v+w$, 代价是方程右端多出 $-w_t+a^2w_{xx}$; 若先解齐次边界的 $v$, 它与本题边界数据无关, 再加 $w$ 时 $w$ 又不满足原方程, 两者对不上. 次序是先边界后方程."
 r"<br><br>两端第二类时线性 $w$ 解不出 (要求 $a=g_1=g_2$), 改取二次 $w=\frac{g_2-g_1}{2L}x^2+g_1x$, 导数线性才能在两端取到不同值."),

("pde::3",
 r"$u_t-a^2u_{xx}+b^2u=0$ 怎么化成标准热方程? $b^2$ 最后去了哪里?",
 r"令 $u=\mathrm e^{-b^2t}v$, 则 $u_t=-b^2u+\mathrm e^{-b^2t}v_t$, $u_{xx}=\mathrm e^{-b^2t}v_{xx}$, 代入相消得 $v_t-a^2v_{xx}=0$."
 r"<br><br>$b^2$ 没有消失, 它变成衰减率: 每个模式是 $\mathrm e^{-(a^2\lambda_n+b^2)t}$. 等价地在特征基下投影, $T_n$ 的方程多一项 $b^2T_n$, 结论相同: 低阶项只改时间增长率."),

("pde::3",
 r"热核为什么在 $t\to0^+$ 收敛到 $\delta_0$? 为什么热传导的传播速度是无限的?",
 r"$K$ 是中心在 $0$, 方差 $2a^2t$ 的 Gauss 密度: 总质量 $1$, 宽度 $\sim\sqrt t\to0$; 对连续有界 $\varphi$, $\int K(x-z,t)\varphi(z)\,\mathrm dz\to\varphi(x)$, 即弱收敛到 $\delta$."
 r"<br><br>$K\gt0$ 处处, 故 $\varphi\ge0$ 且不恒零时 $u(x,t)\gt0$ 对一切 $x$ 与 $t\gt0$ 成立: 扰动瞬间到达任意远. 波动方程的依赖区间是特征锥 $\lvert x-x_0\rvert\le at$, 锥外严格为零. 这不是模型缺陷, 抛物型的“速度”没有上界."),

("pde::3",
 r"初值增长到 $\lvert\varphi\rvert\le M\mathrm e^{Ax^2}$ 时解只存在到 $t\lt\frac{1}{4a^2A}$, 这个界从哪来?",
 r"代入 Poisson 积分, 被积函数是 $\mathrm e^{Az^2-\frac{(x-z)^2}{4a^2t}}$; 配方后 $z^2$ 的系数为 $A-\frac{1}{4a^2t}$, 系数为正时积分在无穷远发散, 故需 $A\lt\frac{1}{4a^2t}$, 即 $t\lt\frac{1}{4a^2A}$."
 r"<br><br>界是紧的: 到临界时刻解在无穷远爆掉, 与 Tikhonov 反例是同一现象的两侧."),

("pde::3",
 r"半平面问题: 为什么 $\hat u(\xi,y)=C(\xi)\mathrm e^{-y\lvert\xi\rvert}$ 而不是 $\mathrm e^{\xi y}$? 第一边值为什么用奇延拓?",
 r"通解 $A\mathrm e^{\xi y}+B\mathrm e^{-\xi y}$ 要 $y\to\infty$ 有界: $\xi\gt0$ 留 $\mathrm e^{-\xi y}$, $\xi\lt0$ 留 $\mathrm e^{\xi y}$, 合并即 $\mathrm e^{-y\lvert\xi\rvert}$; 指数上必须带绝对值, 否则一半频率上解指数发散. 再由 $\hat u(\xi,0)=\hat\varphi$ 定 $C$, 逆变换得 Poisson 核 $\frac{y}{\pi(y^2+x^2)}$."
 r"<br><br>第一边值: 把 $\varphi$ 奇延拓到 $x\lt0$, 全直线的解保持奇性故 $u(0,t)=0$; 代入后两半合并成 $\int_0^\infty[K(x-z,t)-K(x+z,t)]\varphi(z)\,\mathrm dz$, 正是镜像法. 第二边值同理由偶延拓处理."),

("pde::3",
 r"最大模估计为什么带因子 $T$? 初值问题没有边界时辅助函数怎么造? 能量估计为什么必须带 $\int\lvert\nabla u\rvert^2$?",
 r"造 $w_\pm=Ft+\Phi\pm u$, 则 $w_{\pm,t}-a^2\Delta w_\pm=F\pm f\ge0$, 抛物边界上 $w_\pm\ge0$, 由弱极值原理 $w_\pm\ge0$ 得 $\lvert u\rvert\le Ft+\Phi$; 常数 $F$ 乘的是 $t$, 因为源项在时间上累积, 而初值系数是 $1$: 初值信息被抹掉, 源信息被累积."
 r"<br><br>初值问题: 在 $B_R$ 上做, 人工边界取 $\frac{M}{R^2}\lvert x\rvert^2$ 使球面上等于 $M$ 压住 $\lvert u\rvert\le M$; 加 $2na^2t$ 是为了抵消 $\Delta\frac{\lvert x\rvert^2}{R^2}=2n$ 产生的常数, 使 $w_t-a^2\Delta w\ge0$; 最后令 $R\to\infty$."
 r"<br><br>能量: 乘 $u$ 再积分, $uu_t=\frac12(u^2)_t$, $-\int u\Delta u=\int\lvert\nabla u\rvert^2$ (边界项因 $u=0$ 消失), 得 $E'\le E+\int f^2$. 只留 $\int u^2$ 时耗散项无处安放, 故必须把 $\int\lvert\nabla u\rvert^2$ 累进 $E$; 积分因子 $\mathrm e^{-t}$ 给 Gronwall 型 $L^2$ 稳定性. 极值原理逐点, $t$ 上线性; 能量是积分意义, $t$ 上指数, 但允许 $f\in L^2$ 与无界区域."),

# ---------------- 第 4 章 ----------------
("pde::4",
 r"波动方程为什么两个初值? 三类边界在弦上各是什么装置?",
 r"条数由方程对该方向的阶数定: 对 $t$ 二阶给 $u(x,0)$ 与 $u_t(x,0)$; 空间也是二阶, 故两侧各一条边界条件."
 r"<br><br>$u_x=g$: $u_x$ 是斜率, 乘张力就是横向力, 故表示端点受给定外力, $g=0$ 为自由端; Robin $u_x+\alpha u=g$ 表示端点挂在弹簧上, 位移越大回复力越大. 三类边界在此都是力学的, 与热传导的温度, 热流, 换热一一对应."),

("pde::4",
 r"级数解为什么一般只到 $C^2$ 而热解是 $C^\infty$? 相容性条件为什么逐条对应延拓后的连续性?",
 r"热解每项带 $\mathrm e^{-a^2\lambda_nt}$, 求 $k$ 阶导带出 $\lambda_n^k$ 仍被指数压住, 任意阶一致收敛; 波解只有 $\cos,\sin(a\sqrt{\lambda_n}t)$, 模不超过 $1$, 求 $k$ 阶带出 $\lambda_n^{k/2}\sim n^k$, 全靠系数衰减去抵. 光滑性完全由初值的光滑性与相容性决定."
 r"<br><br>$\varphi_n$ 分部积分三次得 $n^{-3}$ 量级, 条件 $\varphi'''\in L^2$; $\psi_n$ 只需两次, 因为它自带 $\frac{1}{a\sqrt{\lambda_n}}\sim\frac1n$, 条件 $\psi''\in L^2$."
 r"<br><br>相容性: 奇延拓后要 $\varphi$ 与 $\varphi''$ 都连续, 一次导数的跳跃由 $\varphi(0)=0$ 消掉, 二次的由 $\varphi''(0)=0$ 消掉; 少一条则分部积分的边界项不为零, 衰减掉一档, 级数不再一致收敛."),

("pde::4",
 r"驻波为什么恰有 $n+1$ 个节点? 基音, 泛音与弦长怎么定音高与音色?",
 r"$u_n=C_n\sin(\omega_nt+\delta_n)\sin\frac{n\pi x}{L}$, 空间因子在 $x=\frac{mL}{n}$ ($m=0,\dots,n$) 为零, 共 $n+1$ 个; 时间因子是纯相位, 各点同频, 只是振幅不同, “驻”即波形不动."
 r"<br><br>$C_1^2\gg C_n^2$: 基音定音调, 各泛音的相对强度定音色. $\omega_1=\frac{\pi}{L}\sqrt{T/\rho}$ 与 $L$ 成反比, $L\to L/2$ 频率加倍即八度; 张力加倍只提高 $\sqrt2$ 倍."),

("pde::4",
 r"共振为什么给出 $t\cos\omega_kt$? 二维矩形的本征频率为什么不再等间距, 由此出现什么新现象?",
 r"$\omega=\omega_k$ 时卷积 $\int_0^t\sin(\omega\tau)\sin(\omega(t-\tau))\,\mathrm d\tau$ 积化和差后剩 $\frac t2\cos(\omega t)$: 外力与响应同相, 每周期同向加能, 与 $y''+\omega^2y=\sin\omega t$ 同类; 偏微分方程只是把这一 ODE 现象按 $\omega_k$ 复制到每个模态."
 r"<br><br>二维 $\lambda_{km}=\pi^2(\frac{k^2}{L^2}+\frac{m^2}{H^2})$ 依赖平方和而非单个整数, 倍频结构被破坏; 不同模态可能同频 (简并), 叠加后形成不移动的节线图案 (Chladni 图)."),

("pde::4",
 r"波动方程为什么抹不平初值的尖角? 与热传导相比, 正则性是哪个方向?",
 r"解沿特征线搬运初值: $u(x,t)$ 只读 $[x-at,x+at]$ 上的数据, 折点沿两条特征线传播, 折点仍是折点; 热核 $K\gt0$ 使每一点都是全域初值的加权平均, 尖角被平均掉."
 r"<br><br>故正则性在两类方程里方向相反: 热提升, 波保持."),

("pde::4",
 r"<br><br>- 全直线上的 $u_{tt}-a^2u_{xx}=0$ 怎么求通解?"
 r"<br><br>- 特征线为什么是 $x\\pm at=C$?"
 r"<br><br>- 通解 $u=F(x+at)+G(x-at)$ 里两项各往哪边走?"
 r"<br><br>- 再加初始条件, 自由度是怎么被钉死的?",
 r"- 方程是二阶双曲型, 特征方程给两族实特征线 $x+at=C_1$ 与 $x-at=C_2$; 取 $y=x+at$, $s=x-at$ 后 $U_{ys}=0$, 故 $U=F(y)+G(s)$."
 r"<br><br>- $F(x+at)$ 沿 $\\frac{dx}{dt}=-a$ 取定值, 是左行波; $G(x-at)$ 沿 $\\frac{dx}{dt}=a$ 取定值, 是右行波. 波形只平移, 不变形."
 r"<br><br>- 初始条件给 $F+G=\\varphi$ 与 $aF'-aG'=\\psi$, 两式恰定住 $F'$ 与 $G'$; 积分后各带一个常数, 相加时消掉, 故通解差一个常数不影响定解问题."),

("pde::4",
 r"<br><br>- d'Alembert 公式里 $\\frac12$ 与 $\\frac1{2a}$ 各从哪来?"
 r"<br><br>- 为什么 $\\varphi(x+at)$ 与 $\\varphi(x-at)$ 各占一半?"
 r"<br><br>- 初始速度的贡献为什么写成积分?",
 r"- 由 $F'=\\frac1{2a}(a\\varphi'+\\psi)$ 与 $G'=\\frac1{2a}(a\\varphi'-\\psi)$, $\\frac12$ 来自 $F+G=\\varphi$ 的均分, $\\frac1{2a}$ 里那个 $\\frac1a$ 来自 $aF'-aG'=\\psi$ 的波速: 波速越大, 同样的速度初值对应的位移越小."
 r"<br><br>- 位移初值的两项是特征线上回推的两点 $x\\pm at$, 各取一半, 因为左行波只带 $x+at$ 处的值, 右行波只带 $x-at$ 处的值."
 r"<br><br>- 速度初值要在特征区间 $[x-at,x+at]$ 上累积, 故为积分; 区间外的初值对此点无影响, 这就是有限传播速度."),

("pde::4",
 r"<br><br>- 依赖区域, 影响区域, 决定区域三者的方向为什么不同?"
 r"<br><br>- 决定区域为什么是 $x_1+at\\le x\\le x_2-at$?"
 r"<br><br>- 有限传播速度排除了什么?",
 r"- 依赖区域与特征三角形往回看, 是解读初值的方向; 影响区域往前看, 是初值能到哪; 决定区域是影响区域的反向陈述, 特征三角形整块落在 $[x_1,x_2]$ 上方时解被这段初值锁死."
 r"<br><br>- 两条斜边就是斜率 $\\pm\\frac1a$ 的特征线 $x=x_1+at$ 与 $x=x_2-at$; 随 $t$ 增大区域收窄, 到 $t=\\frac{x_2-x_1}{2a}$ 缩成一点, 再往后不存在."
 r"<br><br>- 排除的是无限传播速度: 初值在一处改动, 影响只及光锥内. 热方程没有这条, 一处改动立刻影响全空间."),

("pde::4",
 r"<br><br>- 两条特征线上给数据 (Darboux 问题) 怎么定解?"
 r"<br><br>- 为什么改设 $u=F(t+\\frac xa)+G(t-\\frac xa)$?"
 r"<br><br>- 相容性条件 $\\varphi(0)=\\psi(0)$ 少了会怎样?",
 r"- 边界 $x=0$ 与 $x=at$ 本身就是特征线; 换到 $t\\pm\\frac xa$ 坐标, 两条边界分别化为 $F(t)+G(t)=\\varphi(t)$ 与 $F(2t)+G(0)=\\psi(t)$, 每个方程只含一个未知函数."
 r"<br><br>- 解得 $F(t)=\\psi(\\frac t2)-G(0)$, $G(t)=\\varphi(t)-\\psi(\\frac t2)+G(0)$, 相加得 $u=\\varphi(t-\\frac xa)+\\psi(\\frac12(t+\\frac xa))-\\psi(\\frac12(t-\\frac xa))$; $G(0)$ 在相加时消掉, 与通解差常数的自由度一致."
 r"<br><br>- 少这条, 两条边界在角点 $(0,0)$ 给出的值不同, 解在角点断裂, 只在区域内部是古典解."),

("pde::4",
 r"<br><br>- Duhamel 原理为什么把非齐次项搬到初速度上?"
 r"<br><br>- $u=\\int_0^tw\\,\\mathrm d\\tau$ 上限求导为什么不多出一项?"
 r"<br><br>- 与常微分方程的常数变易法是什么关系?",
 r"- 记 $w(x,t;\\tau)$ 是齐次方程以 $f(x,\\tau)$ 为瞬时初速度的解: $w(x,\\tau;\\tau)=0$, $w_t(x,\\tau;\\tau)=f(x,\\tau)$. 一个冲量的效果按齐次方程演化, $t$ 时刻的结果是全部冲量的叠加."
 r"<br><br>- 上限求导带出的项是 $w(x,t;t)$, 而 $w(x,\\tau;\\tau)=0$ 使这一项为零; 若初位移不为零, 这里就多出非零项, 公式要加一项."
 r"<br><br>- $w_t(x,t;t)=f(x,t)$ 使 $u_{tt}$ 里多出的那一项正好补上源项. 这与 $y''+\\omega^2y=f$ 的 $\\int_0^t\\sin\\omega(t-\\tau)f(\\tau)\\,\\mathrm d\\tau$ 同源, 只是把标量响应换成算子 $\\mathrm e^{(t-\\tau)a^2\\Delta}$."),

("pde::4",
 r"<br><br>- 半无界问题为什么奇延拓 (Neumann 边界为什么改用偶延拓)?"
 r"<br><br>- $x\\ge at$ 与 $x&lt;at$ 两段的公式为什么不同?"
 r"<br><br>- 角点要几条相容性条件?",
 r"- 奇延拓使延拓后的初值在 $x=0$ 处给出的解恒为零, 偶延拓使 $u_x(0,t)\\equiv0$; 边界条件被翻译成初值关于 $x=0$ 的对称性. 非齐次方程还要把 $f$ 关于 $x$ 一并奇延拓."
 r"<br><br>- $x\\ge at$ 时特征三角形不过 $x=0$, 公式与全直线相同; $x&lt;at$ 时 $x-at&lt;0$, 要用延拓值, 于是出现 $-\\varphi(at-x)$ 与 $[at-x,at+x]$ 上的积分, 那是反射波, 奇延拓使它变号."
 r"<br><br>- 三条: $\\varphi(0)=g(0)$, $\\psi(0)=g'(0)$, $g''(0)-a^2\\varphi''(0)=f(0,0)$, 分别是 $C$, $C^1$, $C^2$ 在角点的连续性要求; 非齐次边界先令 $v=u-g(t)$ 化回齐次."),

("pde::4",
 r"<br><br>- 三维球对称的情形为什么能靠 $v=rw$ 压成一维波动方程?"
 r"<br><br>- 球面平均 $U(r,t)$ 满足什么方程, 哪一步用散度定理?"
 r"<br><br>- 最后为什么令 $r\\to0$ 再取极限?",
 r"- $v_{rr}=2w_r+rw_{rr}=r(w_{rr}+\\frac2rw_r)=r\\Delta w$, 径向 Laplace 算子里那个 $\\frac2r$ 被 $r$ 正好乘掉, 故 $w_{tt}=a^2\\Delta w$ 等价于 $v_{tt}=a^2v_{rr}$."
 r"<br><br>- $U_r$ 先把球面平均对内半径求导, 用 $\\frac{y-x}{r}$ 作外法向写成通量, 再用散度定理换成 $\\Delta u$ 的体积分, 代 $\\Delta u=\\frac{u_{tt}}{a^2}$ 后得 $(rU)_{tt}=a^2(rU)_{rr}$, 即 $\\bar U=rU$ 满足一维波动方程."
 r"<br><br>- $\\bar U(0,t)=0$ 且 $\\bar U(r,0)=0$, 于是半无界问题的解在 $0&lt;r\\le at$ 上是 $\\frac1{2a}\\int_{at-r}^{at+r}\\Psi$, 而 $u=\\lim_{r\\to0}\\frac{\\bar U}r$ 由 $\\bar U$ 在原点附近线性于 $r$ 得到, 结果为 $\\frac1{4\\pi a^2t}\\int_{\\partial B_{at}(x)}\\psi\\,\\mathrm dS$."),

("pde::4",
 r"<br><br>- Kirchhoff 公式为什么只积在球面 $\\partial B_{at}(x)$ 上?"
 r"<br><br>- $(y-x)\\cdot\\nabla\\varphi$ 这一项从哪来?"
 r"<br><br>- 三维与二维在扰动过后有什么差别?",
 r"- 初始速度项由球面平均直接给出 $\\frac1{4\\pi a^2t}\\int\\psi\\,\\mathrm dS$; 初始位移项按 $u=w_t^{\\varphi}$ 处理, 球面半径 $at$ 随时间胀大, 对 $t$ 求导必分两项."
 r"<br><br>- 一项是球面上的 $\\varphi$, 另一项来自 $\\partial_t(at)=a$ 与 $z\\cdot\\nabla\\varphi$ 的乘积, 换回 $y$ 即 $(y-x)\\cdot\\nabla\\varphi$; 这就是球面扩张带来的方向导数项."
 r"<br><br>- 只读球面说明扰动过后不留尾: 球面扫过的点解归零. 二维的相应公式要积到球体 $B_{at}(x)$ 上, 留下尾波, 本讲未涉及."),

# ---------------- 第 5 章 ----------------
("pde::5",
 r"多边形内凹顶点为什么满足不了外球条件却仍正则? 首个模式 $r^\beta\sin(\beta\theta)$ 为什么不能直接当障碍函数?",
 r"内角 $\alpha\gt\pi$ 时区域在顶点张开成反角, 与区域外切的圆盘放不进去: 盘的外侧会落进 $\Omega$. 外球条件只是充分条件, 不是必要条件, 顶点保留的是扇形几何."
 r"<br><br>$w_0=r^\beta\sin(\beta\theta)$, $\beta=\pi/\alpha$, 在扇形内调和, 两条直边上为零, 但圆弧端点 $\theta=0,\alpha$ 处也为零, 取不到与 $r$ 无关的正下界. 故要换到稍大的扇形上取函数, 让圆弧端点落在内部."),

("pde::5",
 r"障碍函数为什么取在放大 $2\delta$ 的扇形上? 为什么 $r^\gamma\sin(\gamma(\theta+\delta))$ 一定调和?",
 r"放大后 $w$ 在 $[-\delta,\alpha+\delta]$ 上为正, 原扇形 $[0,\alpha]$ 落在其内部, 于是 $\gamma(\theta+\delta)\in[\gamma\delta,\pi-\gamma\delta]$, 有正下界 $\sin(\gamma\delta)$, 圆弧上得 $m_\rho=\rho^\gamma\sin(\gamma\delta)$."
 r"<br><br>调和: 径向部分 $\gamma(\gamma-1)r^{\gamma-2}+\frac1r\gamma r^{\gamma-1}=\gamma^2r^{\gamma-2}$, 角向部分求两次导得 $-\gamma^2$ 乘自己再除 $r^2$, 即 $-\gamma^2r^{\gamma-2}$, 两项相消, 与 $\gamma$ 取什么无关."),

("pde::5",
 r"Perron 比较为什么对 $s-C_\rho w-\varepsilon$ 用最大值原理而不对 $u$ 用? 循环论证在哪里被避开? $C_\rho$ 依赖 $\rho$ 为什么无害?",
 r"$u$ 只是上确界, 在顶点附近的行为尚未知, 不能直接比较; $s$ 是具体的下调和函数, 有 $\limsup_{x\to\zeta}s\le g(\zeta)$. $s-C_\rho w-\varepsilon$ 在直边上 $\le g-\varepsilon\le0$, 圆弧上 $\le M-C_\rho m_\rho-\varepsilon\le0$, 两边都非正故整体 $\le0$, 再对 $s$ 取上确界得 $u$ 的界."
 r"<br><br>顶点条件是对每个 $s$ 逐条施加的 ($\limsup_{x\to0}s\le g(0)=0$), 属于类 $\mathcal S$ 的定义, $u$ 在顶点的极限恰是待证结论, 整个论证从不使用它."
 r"<br><br>$C_\rho=M/m_\rho$: 论证次序是“给定 $\varepsilon$ 选出 $\rho$, 再让 $x\to0$”, 故 $C_\rho$ 依赖已固定的 $\rho$ 完全无害; 颠倒次序才要求 $m_\rho$ 与 $\rho$ 无关, 而 $m_\rho\to0$. 另: 连续性只涉及函数值, $\lvert\nabla w_0\rvert=\beta r^{\beta-1}\to\infty$ 只说明 $u\notin C^1$ 到边界, 二者尺度不同, 互不牵制."),
]
