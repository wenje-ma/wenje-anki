# -*- coding: utf-8 -*-
# 热方程习题集题卡 9: 习题 49-56 (Robin 能量估计, 能量衰减, 梯度估计, 单调性).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 49 (★★)**<br><br>假设 $u\\in C^{1,0}(\\bar Q_T)\\cap C^{2,1}(Q_T)$ 且满足定解问题 $u_t-a^2u_{xx}=f(x,t)$ ($(x,t)\\in Q_T$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$), $[-u_x+\\alpha u]\\vert_{x=0}=[u_x+\\beta u]\\vert_{x=l}=0$ ($0\\le t\\le T$), 其中 $a&gt;0$, $\\alpha\\ge0$, $\\beta\\ge0$ 为常数. 证明 $\\sup_{0\\le t\\le T}\\int_0^l u^2(x,t)\\,\\mathrm{d}x+\\int_0^T\\int_0^l u_x^2(x,t)\\,\\mathrm{d}x\\,\\mathrm{d}t\\le M[\\int_0^l\\varphi^2(x)\\,\\mathrm{d}x+\\int_0^T\\int_0^lf^2(x,t)\\,\\mathrm{d}x\\,\\mathrm{d}t]$, 其中 $M$ 只依赖于 $T$ 和 $a$.",

     "- 乘 $u$ 后积分, 分部积分把 $a^2u_{xx}$ 挪到 $u_x^2$ 上: 边界项由 Robin 条件给出 $-a^2(\\alpha u^2(0,t)+\\beta u^2(l,t))\\le0$, 符号正好帮忙, 不需要额外估计.<br><br>"
     "- 交叉项 $2\\int uf$ 用 $2\\vert uf\\vert\\le u^2+f^2$ 拆开, 于是能量 $E(t)=\\int u^2$ 满足 $E'\\le-a^2\\int u_x^2+E+\\int f^2$; 注意这里并没有真正丢掉 $\\int u_x^2$ 项.<br><br>"
     "- 对 $E'\\le E+\\int f^2$ 用 Gronwall 得 $\\sup E\\le\\mathrm{e}^T(E(0)+\\int\\int f^2)$, 再把 $a^2\\int\\int u_x^2\\le E(0)+\\int E\\,\\mathrm{d}t+\\int\\int f^2$ 积一次, 就得到要的 $M$, 只带 $T$ 与 $a$ 而不带 $l$."),

    (TAG,
     H + "习题 50 (★★★)**<br><br>设有界开集 $\\Omega\\subset\\mathbb{R}^n$, $Q=\\Omega\\times(0,\\infty)$, $\\Gamma=\\partial\\Omega\\times[0,\\infty)$. 给定问题 $u_t-\\Delta u+au=0$ ($(x,t)\\in Q$), $\\alpha\\frac{\\partial u}{\\partial n}+\\sigma u=0$ ($(x,t)\\in\\Gamma$), $u(x,0)=\\varphi(x)$ ($x\\in\\Omega$), 其中 $a=a(x,t)$ 是非负函数, $n$ 是 $\\Gamma$ 上的单位外法向, $\\alpha,\\sigma$ 是不同时为零的非负常数. 记 $E(t)=\\frac12\\int_\\Omega u^2(x,t)\\,\\mathrm{d}x$. (1) 证明 $E'(t)\\le0$, $\\forall t\\ge0$; (2) 证明 $\\Vert u(\\cdot,t)\\Vert_{L^2(\\Omega)}\\le\\Vert\\varphi\\Vert_{L^2(\\Omega)}$, $\\forall t\\ge0$; (3) 证明该初边值问题解的惟一性; (4) 如果 $a=a(x,t)$ 是有界函数 (不要求非负), 试问解的惟一性还成立吗? 若成立请给出证明, 若不成立请举出反例.",

     "- (1) $E'=\\int uu_t=\\int u(\\Delta u-au)=-\\int\\vert\\nabla u\\vert^2-\\int au^2-\\frac\\sigma\\alpha\\int_{\\partial\\Omega}u^2$ (当 $\\alpha=0$ 时 $\\sigma\\ne0$ 迫使 $u\\vert_{\\partial\\Omega}=0$, 边界项直接为零); 每一项都非正, 故 $E$ 单调不增.<br><br>"
     "- (2) 就是 (1) 的积分形式: $E(t)\\le E(0)$, 两边乘 $2$ 开方.<br><br>"
     "- (3) 取两解之差 $w$, 它解齐次方程且零初值, 由 (2) 得 $\\Vert w\\Vert_{L^2}=0$, 故 $w=0$ -- 唯一性只用了 $L^2$ 能量, 不需要极值原理.<br><br>"
     "- (4) 仍成立, 但要有界性: 设 $\\vert a\\vert\\le K$, 则 $E'=-\\int\\vert\\nabla u\\vert^2-\\int au^2+\\text{边界项}\\le K E$, Gronwall 给出 $E(t)\\le\\mathrm{e}^{Kt}E(0)$, 零初值仍是零解. 反例只可能出现在 $a$ 无界的时候 -- 那时短时间内的指数放大可以造出非零解, 能量法失效."),

    (TAG,
     H + "习题 51 (★★)**<br><br>设 $u(x,t)$ 是定解问题 $u_t-u_{xx}+cu=0$ ($0&lt;x&lt;l$, $t&gt;0$), $u(0,t)=0$, $(u_x+\\sigma u)(l,t)=0$ ($t\\ge0$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$) 的解, 其中 $c,\\sigma$ 为常数, $c\\ge0$, $\\sigma\\ge0$. 证明: 当 $t\\to\\infty$ 时 $\\int_0^l u^2(x,t)\\,\\mathrm{d}x\\to0$.",

     "- 乘 $u$ 积分: $\\frac12\\frac{\\mathrm{d}}{\\mathrm{d}t}\\int u^2=-\\int u_x^2-c\\int u^2-\\sigma u^2(l,t)$, 后两项都非正, 故只剩 $\\int u_x^2$ 需要处理.<br><br>"
     "- $u(0,t)=0$ 保证一维 $\\mathrm{Poincar\\acute{e}}$ 型不等式 $\\int_0^l u^2\\le4l^2\\int_0^l u_x^2$ (只一端为零, 常数比两端为零时的 $(\\frac l\\pi)^2$ 大), 于是 $\\frac{\\mathrm{d}}{\\mathrm{d}t}\\int u^2\\le-\\lambda\\int u^2$, $\\lambda&gt;0$.<br><br>"
     "- 解得 $\\int_0^l u^2\\le\\mathrm{e}^{-\\lambda t}\\int_0^l\\varphi^2\\to0$: 衰减是指数的. $c&gt;0$ 只是让衰减更快; $\\sigma&gt;0$ 时 $u(l,t)$ 也被压住, 常数更小."),

    (TAG,
     H + "习题 52 (★★★)**<br><br>解的能量衰减估计.<br><br>"
     "(一) 设 $u\\in C^{2,1}(Q_T)\\cap C(\\bar Q_T)$ 满足 $u_t-a^2u_{xx}=0$ ($0&lt;x&lt;l$, $t&gt;0$), $u(0,t)=u(l,t)=0$, 记 $E(t)=\\int_0^l u^2(x,t)\\,\\mathrm{d}x$, 证明 $E'(t)=-2a^2\\int_0^l u_x^2(x,t)\\,\\mathrm{d}x\\le0$;<br><br>"
     "(二) 利用 $\\int_0^lu^2\\,\\mathrm{d}x\\le(\\frac l\\pi)^2\\int_0^lu_x^2\\,\\mathrm{d}x$ (可由正弦展开推出) 证明 $E(t)\\le\\mathrm{e}^{-2a^2\\lambda_1t}E(0)$, $\\lambda_1=(\\frac\\pi l)^2$, 并说明此估计是最优的 (取 $u(x,0)=\\sin\\frac{\\pi x}l$ 验证等号可以达到);<br><br>"
     "(三) 将 (二) 推广到 Neumann 边界情形. 设 $u_x(0,t)=u_x(l,t)=0$, 记 $\\bar u=\\frac1l\\int_0^lu\\,\\mathrm{d}x$. 证明 $\\bar u$ 与 $t$ 无关, 且 $\\int_0^l(u(x,t)-\\bar u)^2\\mathrm{d}x\\le\\mathrm{e}^{-2a^2\\lambda_1t}\\int_0^l(\\varphi(x)-\\bar\\varphi)^2\\mathrm{d}x$, 其中 $\\varphi$ 为初始数据, $\\bar\\varphi=\\frac1l\\int_0^l\\varphi\\,\\mathrm{d}x$. 由此说明 $u(x,t)\\to\\bar\\varphi$ (当 $t\\to+\\infty$, $L^2$ 意义下).",

     "- (一) 乘 $u$ 分部积分, $u^2(l,t)=u^2(0,t)=0$ 使边界项全消失, 只剩 $-2a^2\\int u_x^2$; 曲线下面积按梯度平方的速度损耗.<br><br>"
     "- (二) 用 $\\mathrm{Poincar\\acute{e}}$ 把 $\\int u^2$ 换成 $\\int u_x^2$: $E'\\le-2a^2\\pi^2l^{-2}E$, 解出指数衰减. 最优性看单频模态 $\\sin(\\pi x/l)$: 它正是 $\\mathrm{Poincar\\acute{e}}$ 的极值函数, 代入两边都是指数且指数相同, 故界的指数不能改进.<br><br>"
     "- (三) Neumann 下常数模态不衰减: 对 $u$ 关于 $x$ 积分并分部积分可知 $\\bar u$ 与 $t$ 无关; 减去 $\\bar u$ 后仍解同样方程且满足 Neumann, 但它现在与常数正交, 于是 $\\mathrm{Poincar\\acute{e}}$ 里的 $\\lambda_1=(\\frac\\pi l)^2$ 重新可用 (Neumann 的第一本征值是 $0$, 去掉常数项后第二本征值就是 $(\\frac\\pi l)^2$).<br><br>"
     "- 极限结论: 解向初值的平均值收敛, 即 Neumann 问题里热量被均摊到整个区间而不流失; Dirichlet 则相反, 全部漏到边界之外."),

    (TAG,
     H + "习题 53 (★★★)**<br><br>假设 $u\\in C^{1,0}(\\bar Q_T)\\cap C^{2,1}(Q_T)$ 且满足定解问题 $u_t-u_{xx}=0$ ($(x,t)\\in Q_T$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$), $u(0,t)=u(l,t)=0$ ($0\\le t\\le T$), 则<br><br>"
     "(一) $\\max_{(0,T]}\\vert u_x(0,t)\\vert\\le C$, $\\max_{(0,T]}\\vert u_x(l,t)\\vert\\le C$, 其中 $C$ 仅依赖于 $\\Vert\\varphi\\Vert_{C^1[0,l]}$;<br><br>"
     "(二) 设 $u_x\\in C^{2,1}(Q_T)$, 则 $\\max_{\\bar Q_T}\\vert u_x(x,t)\\vert\\le\\widetilde C$, 其中常数 $\\widetilde C$ 也仅依赖于 $T$ 和 $\\Vert\\varphi\\Vert_{C^1[0,l]}$.",

     "- (一) 只问边界上的导数. 因 $u(0,t)=0$, 把初值关于 $x=0$ 奇延拓成 $\\varphi\\in C^1(\\mathbb{R})$, 半无界问题变成全直线问题的限制; 由热核卷积 $u_x(0,t)=\\int G(y,t)\\varphi'(y)\\,\\mathrm{d}y$ (分部积分, 核的导数是奇的), 于是 $\\vert u_x(0,t)\\vert\\le\\Vert\\varphi'\\Vert_\\infty$, 常数与 $t$ 和 $l$ 都无关. $x=l$ 端同理作偶延拓.<br><br>"
     "- (二) 内点要另作处理: 短时间内用 (一) 加反射 (把 $x$ 的区间折回边界附近), 长时间后热核已经把初值磨平, 卷积核的一致可积性给出只依赖 $T$ 的界.<br><br>"
     "- 要点: 梯度估计处处不依赖 $t\\to0$ 的奇性, 依赖的只是初值的 $C^1$ 模; 这与热方程「瞬时平滑」的性质一致, 但对初值的正则性要求就到 $C^1$ 为止 (再低一阶, 梯度就会在边界处爆出 $t^{-1/2}$)."),

    (TAG,
     H + "习题 54 (★★★)**<br><br>假设 $u(x,t)\\in C^{1,0}(\\bar Q_T)\\cap C^{2,1}(Q_T)$ 且满足定解问题 $u_t-u_{xx}=f(x,t)$ ($(x,t)\\in Q_T$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$), $[-u_x+\\alpha u]\\vert_{x=0}=g_1(t)$, $[u_x+\\beta u]\\vert_{x=l}=g_2(t)$ ($0\\le t\\le T$), 其中常数 $\\alpha\\ge0$, $\\beta\\ge0$, 且 $u_x(x,t)\\in C(\\bar Q_T)\\cap C^{2,1}(Q_T)$. 试给出 $\\max_{\\bar Q_T}\\vert u_x(x,t)\\vert$ 的估计.",

     "- 分三步化归: 先把边界数据齐次化 (减去一个只在边界非零的辅助函数), 再把右端 $f$ 与初值拆开, 各用一次估计; 每一步只允许引入可控的常数.<br><br>"
     "- 齐次化之后与习题 53 的结构相同, 但 $f\\ne0$ 使方程带右端: 此时对 $u_x$ 不能直接套热核卷积, 要走 Bernstein 型的极值原理 -- 把 (53)(三) 里那条「$a^2\\vert Du\\vert^2+u_t^2$ 是下解」的技巧用在 $u_x$ 上, 或者直接对差解用极值原理加扰动函数.<br><br>"
     "- 最终的界形状是 $\\max\\vert u_x\\vert\\le C(\\Vert\\varphi\\Vert_{C^1}+\\max\\vert f\\vert+\\max\\vert g_1\\vert+\\max\\vert g_2\\vert)$, $C$ 依赖 $T,l$; 关键是所有数据都只以最大值出现, 不出现导数."),

    (TAG,
     H + "习题 55 (★★★)**<br><br>记 $Q_T^l=\\{0&lt;x&lt;l,\\ 0&lt;t\\le T\\}$. 设 $u_l\\in C(\\bar Q_T^l)\\cap C^{2,1}(Q_T^l)$ 是定解问题 $\\frac{\\partial u_l}{\\partial t}-\\frac{\\partial^2u_l}{\\partial x^2}=0$ ($(x,t)\\in Q_T^l$), $u_l(0,t)=0$, $u_l(l,t)=1$ ($0\\le t\\le T$), $u_l(x,0)=0$ ($0\\le x\\le l$) 的解. 证明 $u_l(x,t)$ 关于 $l$ 单调递减, 即对于 $l_1&lt;l_2$, $u_{l_1}(x,t)\\ge u_{l_2}(x,t)$, $(x,t)\\in Q_T^{l_1}$.",

     "- 两条解只差在右端点的位置: 都满足左端 $0$, 右端 $1$, 初值 $0$.<br><br>"
     "- 把 $u_{l_2}$ 限制到较短的区间 $Q_T^{l_1}$ 上, 令 $w=u_{l_2}-u_{l_1}$: 在 $x=0$ 与 $t=0$ 上 $w=0$; 在 $x=l_1$ 上 $w=u_{l_2}(l_1,t)-1\\le0$, 因为 $u_{l_2}\\le1$ (极值原理, 数据都不超过 $1$).<br><br>"
     "- 由极值原理 $w\\le0$ 于 $Q_T^{l_1}$, 即 $u_{l_2}\\le u_{l_1}$; 物理上就是杆越长, 热量从热端 $1$ 传到 $x$ 处越费劲, 温度越低."),

    (TAG,
     H + "习题 56 (★★★)**<br><br>设 $u\\in C(\\bar Q_T)\\cap C^{2,1}(Q_T)$ 且满足定解问题 $u_t-u_{xx}=0$ ($(x,t)\\in Q_T$), $u\\vert_{x=0}=[u_x+h(u-u_0)]\\vert_{x=l}=0$ ($0\\le t\\le T$), $u(x,0)=0$ ($0\\le x\\le l$), 其中 $h,u_0$ 都是正常数. 试证明:<br><br>"
     "(一) $0\\le u(x,t)\\le u_0$, $(x,t)\\in Q_T$;<br><br>"
     "(二) $u=u_h(x,t)$ 关于 $h$ 单调递增, 并给出物理解释.",

     "- (一) 上界: 若 $u$ 在某点超过 $u_0$, 该极大点只能在 $x=l$ 的边界上 (左端为零, 初值为零, 内部极大与方程矛盾); 但在 $x=l$ 处 $u&gt;u_0$ 给出 $u_x=-h(u-u_0)&lt;0$, 而极大点从左侧逼近必有 $u_x\\ge0$, 矛盾. 下界 $u\\ge0$ 对称地做: 若负极小在 $x=l$, 则 $u&lt;u_0$ 时 $u_x=-h(u-u_0)&gt;0$, 与极小点处 $u_x\\le0$ 矛盾.<br><br>"
     "- (二) 令 $w=u_{h_2}-u_{h_1}$, $h_2&gt;h_1$: $w$ 仍解热方程, $w\\vert_{x=0}=0$, 而右端 $(w_x+h_2w)\\vert_{x=l}=(h_1-h_2)(u_{h_1}-u_0)\\ge0$ (由 (一)). 若 $w$ 有负极小, 它只能在 $x=l$, 那里 $w_x\\le0$ 与 $w_x\\ge-h_2w&gt;0$ 冲突, 故 $w\\ge0$.<br><br>"
     "- 物理解释: $h$ 是对流换热系数, 右端按 Newton 冷却律与 $u_0$ 交换热量; $h$ 越大, 外界 $u_0$ 的影响越强, 杆内温度整体越高, 且单调 -- 换热给得越猛, 温度只升不降."),
]