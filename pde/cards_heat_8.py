# -*- coding: utf-8 -*-
# 热方程习题集题卡 8: 习题 41-48 (极值原理, 比较原理, 下解, 能量估计).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 41 (★★)**<br><br>设 $\\varphi(x)$ 在 $\\mathbb{R}^1$ 上有一有界集外恒等于零, 求证由 Poisson 公式给出的热传导方程 Cauchy 问题 $\\frac{\\partial u}{\\partial t}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=\\varphi(x)$ ($x\\in\\mathbb{R}$) 的解 $u(x,t)$ 满足 $\\vert u(x,t)\\vert\\le\\frac1{2a\\sqrt{\\pi t}}\\int_{-\\infty}^{+\\infty}\\vert\\varphi(\\xi)\\vert\\,\\mathrm{d}\\xi$.",

     "- 只需一步: 热核的最大值在 $y=x$ 处取到, 为 $\\frac1{2a\\sqrt{\\pi t}}$, 故 $\\vert u\\vert\\le\\max G\\cdot\\int\\vert\\varphi\\vert$, 取绝对值进积分即可.<br><br>"
     "- 这个界说明两件事: 初值的 $L^1$ 模控制解的 $L^\\infty$ 模, 且界随 $t^{-1/2}$ 衰减, 与初值的支撑大小无关; 支撑只是保证积分有限.<br><br>"
     "- 与 $L^2$ 情形对照: 由 Plancherel, $L^2$ 模不增不减只衰减, 这里的 $L^1\\to L^\\infty$ 是热核的另一次作用, 两者共同构成热半群的平滑性估计."),

    (TAG,
     H + "习题 42 (★)**<br><br>假设 $u\\in C^{2,1}(Q_T)\\cap C(\\bar Q_T)$ 是热方程 $u_t-u_{xx}=u$ ($(x,t)\\in Q_T$) 的非负解, 且存在正数 $M&gt;0$, 使得 $u\\vert_{\\Gamma_T}\\le M$. 证明 $u(x,t)\\le M\\mathrm{e}^t$, $(x,t)\\in\\bar Q_T$.",

     "- 令 $v=u\\mathrm{e}^{-t}$: 代进去 $v_t-v_{xx}=0$, 即 $v$ 满足纯热方程; 边界与初始数据变成 $u\\mathrm{e}^{-t}\\vert_{\\Gamma_T}\\le M$ (因 $\\mathrm{e}^{-t}\\le1$).<br><br>"
     "- 由极值原理, $v$ 的最大值在抛物边界上取到, 故 $v\\le M$; 乘回 $\\mathrm{e}^{t}$ 得 $u\\le M\\mathrm{e}^t$.<br><br>"
     "- 结构: 只含 $u$ 的零阶项相当于一个指数权, 换元就把它搬到时间方向; 指数增长是指标型的, 与 $t$ 的幂次无关."),

    (TAG,
     H + "习题 43 (★★)**<br><br>弱极值原理与比较原理. 设 $Q_T=(0,l)\\times(0,T]$, $\\partial_pQ_T$ 为抛物边界.<br><br>"
     "(一) 设 $u\\in C^{2,1}(Q_T)\\cap C(\\bar Q_T)$ 满足 $u_t-a^2u_{xx}\\le0$ ($(x,t)\\in Q_T$), 证明 $\\max_{\\bar Q_T}u(x,t)=\\max_{\\partial_pQ_T}u(x,t)$ (提示: 先设严格不等式 $u_t-a^2u_{xx}&lt;0$, 用反证法证明 $u$ 的最大值不能在 $Q_T$ 内取到; 一般情形考虑 $u_\\varepsilon=u+\\varepsilon t$, 再令 $\\varepsilon\\to0^+$);<br><br>"
     "(二) 设 $c(x,t)$ 有界且 $c(x,t)\\ge0$, $u\\in C^{2,1}(Q_T)\\cap C(\\bar Q_T)$ 满足 $u_t-a^2u_{xx}+c(x,t)u\\le0$ ($(x,t)\\in Q_T$), 且 $u\\vert_{\\partial_pQ_T}\\le0$, 证明 $u(x,t)\\le0$ 于 $\\bar Q_T$ (提示: 考虑 $v=u+\\varepsilon\\mathrm{e}^{\\alpha x}$, 取 $\\alpha&gt;0$ 充分大使 $a^2\\alpha^2$ 大于 $c$ 的上界);<br><br>"
     "(三) 利用 (一) 或 (二) 证明: 非齐次热方程第一初边值问题的解是唯一的, 并且在最大模意义下连续依赖于初始数据与边界数据.",

     "- (一) 反证: 若最大值在内部 $(x_0,t_0)$ 取到, 则 $u_t=0$, $u_{xx}\\le0$, 与 $u_t-a^2u_{xx}&lt;0$ 矛盾; 严格不等式下最大值只能在抛物边界. 弱不等式要用 $u_\\varepsilon=u+\\varepsilon t$ 把严格性造出来, 再让 $\\varepsilon\\to0^+$, 界随之回到 $u$ 本身.<br><br>"
     "- 注意抛物边界只含底边与两侧边, 不含顶边 $t=T$: 热方程的信息单向流动, 顶边的值由下面决定, 不是数据.<br><br>"
     "- (二) 的 $\\mathrm{e}^{\\alpha x}$ 是造一个「比 $c$ 更狠」的正项: 取 $a^2\\alpha^2&gt;\\sup c$, 则 $v$ 仍满足严格不等式且边界为正, 反证得 $v&gt;0$, 令 $\\varepsilon\\to0$ 即 $u\\le0$.<br><br>"
     "- (三) 唯一性取两解之差 $w$, 它解齐次方程, 且零边界零初值, 由 (二) 与 $-w$ 各得 $w\\le0$ 与 $w\\ge0$; 稳定性把两个解之差按 $\\sup\\vert w\\vert_{t=0}+\\sup\\vert w\\vert_{\\text{侧边}}$ 控制, 常数是 $1$ (对不含量热项的方程)."),

    (TAG,
     H + "习题 44 (★★★)**<br><br>若 $v\\in C^{2,1}(\\Omega_T)$ 满足 $v_t-a^2\\Delta v\\le0$ ($(x,t)\\in\\Omega_T$), 称 $v$ 在 $\\Omega_T$ 上是热方程 $v_t-a^2\\Delta v=0$ 的下解, 其中 $\\Omega_T=\\Omega\\times(0,T]$, $a&gt;0$ 为常数.<br><br>"
     "(一) 证明 $\\max_{\bar\\Omega_T}v(x,t)=\\max_{\\partial_p\\Omega_T}v(x,t)$;<br><br>"
     "(二) 设 $\\phi:\\mathbb{R}\\to\\mathbb{R}$ 是光滑凸函数且 $u$ 在 $\\Omega_T$ 上满足热方程, 证明 $v=\\phi(u)$ 在 $\\Omega_T$ 上是该热方程的下解;<br><br>"
     "(三) 设 $u$ 在 $\\Omega_T$ 上满足热方程, 证明 $v=a^2\\vert Du\\vert^2+u_t^2$ 在 $\\Omega_T$ 上是该热方程的下解.",

     "- (一) 与习题 43(一) 同一条论证, 只是区域换成 $n$ 维, 梯度换成 $\\Delta$: 内部极大点处 $v_t=0$, $\\Delta v\\le0$, 与 $v_t-a^2\\Delta v&lt;0$ 冲突.<br><br>"
     "- (二) 链式法则: $(\\phi(u))_t-a^2\\Delta\\phi(u)=\\phi'(u)(u_t-a^2\\Delta u)-a^2\\phi''(u)\\vert Du\\vert^2$, 第一项因 $u$ 是解而为零, 第二项因 $\\phi$ 凸而非正, 故 $\\phi(u)$ 是下解.<br><br>"
     "- (三) 是关键计算: 由 $u_{tt}=a^2\\Delta u_t$ 与 $(\\vert Du\\vert^2)_t=2Du\\cdot Du_t$, $\\Delta\\vert Du\\vert^2=2\\vert D^2u\\vert^2+2Du\\cdot D\\Delta u$, 代进去逐项配平方, 得 $(u_t^2+a^2\\vert Du\\vert^2)_t-a^2\\Delta(u_t^2+a^2\\vert Du\\vert^2)=-2a^2(\\vert D^2u\\vert^2+\\ldots)\\le0$; 这一条就是热方程解的梯度内估计的来源."),

    (TAG,
     H + "习题 45 (★★)**<br><br>记 $Q_T=\\{(x,t)\\mid 0&lt;x&lt;l,\\ 0&lt;t\\le T\\}$. 设 $u\\in C^{0,0}(\\bar Q_T)\\cap C^{2,1}(Q_T)$ 是问题 $\\frac{\\partial u}{\\partial t}-a^2\\frac{\\partial^2u}{\\partial x^2}-cu=0$ ($0&lt;x&lt;l$, $0&lt;t\\le T$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$), $u(0,t)=\\mu_1(t)$, $u(l,t)=\\mu_2(t)$ ($0\\le t\\le T$) 的解, 证明 $u(x,t)$ 满足不等式 $\\vert u(x,t)\\vert\\le\\mathrm{e}^{ct}\\max\\{\\max_{[0,l]}\\vert\\varphi(x)\\vert,\\ \\max_{[0,T]}\\vert\\mu_1(t)\\vert,\\ \\max_{[0,T]}\\vert\\mu_2(t)\\vert\\}$, 其中 $c\\ge0$ 是常数.",

     "- 换元 $u=v\\mathrm{e}^{ct}$: 代入后 $c$ 项正好抵消, $v$ 满足纯热方程 $v_t-a^2v_{xx}=0$, 而 $v$ 的初值与边界值都带 $\\mathrm{e}^{-ct}\\le1$, 故不超过原来那三个最大值.<br><br>"
     "- 对 $v$ 用极值原理取上界, 对 $-v$ 取下界, 得 $\\vert v\\vert\\le M$; 乘回 $\\mathrm{e}^{ct}$ 即得所要的不等式.<br><br>"
     "- 结构: $-cu$ 这一项只带来指数型放大 $\\mathrm{e}^{ct}$, 空间上的界由数据决定; 与习题 42 的 $M\\mathrm{e}^{t}$ 是同一个机制, 一维与高维, 常数与函数系数都一样."),

    (TAG,
     H + "习题 46 (★★★)**<br><br>设 $Lu=\\frac{\\partial u}{\\partial t}-\\frac{\\partial^2u}{\\partial x^2}+\\vert\\frac{\\partial u}{\\partial x}\\vert$, $(x,t)\\in Q_T$. 证明对于算子 $L$ 比较原理成立: 若 $u,v\\in C^{2,1}(Q_T)\\cap C(Q_T)$ 满足 $Lu(x,t)\\le Lv(x,t)$ ($(x,t)\\in Q_T$) 与 $u(x,t)\\le v(x,t)$ ($(x,t)\\in\\partial_pQ_T$), 则 $u(x,t)\\le v(x,t)$ 于 $Q_T$.",

     "- 令 $w=u-v$, 则 $w_t-w_{xx}+(\\vert u_x\\vert-\\vert v_x\\vert)\\le0$, 且 $w\\le0$ 于抛物边界; 只需证 $w\\le0$.<br><br>"
     "- 关键是把绝对值之差写成系数乘导数: $\\vert u_x\\vert-\\vert v_x\\vert=c(x,t)w_x$, 其中 $\\vert c\\vert\\le1$ 有界; 于是 $L'w=w_t-w_{xx}+cw_x\\le0$ 是一阶项系数有界的算子.<br><br>"
     "- 对有界系数的抛物算子, 极大值原理照样成立 (一阶项只影响证明里的扰动函数), 故 $w$ 的最大值在抛物边界, 该处 $w\\le0$, 于是 $w\\le0$ 处处.<br><br>"
     "- 要点: $\\vert u_x\\vert$ 这一项在差解上被「吸收」成一阶项, 非线性只是表面; 若系数不有界, 比较原理就会失效."),

    (TAG,
     H + "习题 47 (★★★)**<br><br>设 $u(x,t)$ 是初值问题 $u_t=\\Delta u$ ($x\\in\\mathbb{R}^n$, $t&gt;0$), $u(x,0)=0$ ($x\\in\\mathbb{R}^n$) 的古典解, 记 $M_l=\\sup_{|x|\\le l,\\ 0\\le t\\le T}\\vert u(x,t)\\vert$. 如果 $\\lim_{l\\to\\infty}\\frac{M_l}{l^2}=0$, 试证 $u$ 在区域 $\\{x\\in\\mathbb{R}^n,0\\le t\\le T\\}$ 中恒为零.",

     "- 这是唯一性定理的推广: 初值为零, 但不假定解在无穷远有界, 只假定增长慢于 $\\vert x\\vert^2$; 慢于二次的增长被抛物尺度吃掉.<br><br>"
     "- 做法是在球 $\\vert x\\vert&lt;l$ 内用极值原理, 取障碍函数 $\\Phi=\\frac{M_l}{l^2}(\\vert x\\vert^2+2nt)$: 它在 $t=0$ 与 $\\vert x\\vert=l$ 上控制住 $\\pm u$, 而 $\\Phi_t-\\Delta\\Phi=\\frac{M_l}{l^2}(2n-2n)=0$ 是热方程的解, 故 $\\vert u\\vert\\le\\Phi$ 在球内成立.<br><br>"
     "- 固定 $(x,t)$, 让 $l\\to\\infty$: 右端含 $\\frac{M_l}{l^2}\\to0$ 而 $\\vert x\\vert^2+2nt$ 固定, 故 $u(x,t)=0$.<br><br>"
     "- 二次增长是临界情形: 换成 $M_l/l^2\\not\\to0$ 时, 障碍函数挡不住 $\\vert x\\vert^2-2nt$ 型的解, 无界解就可能出现."),

    (TAG,
     H + "习题 48 (★★)**<br><br>设 $u\\in C^{2,1}(\\bar Q_T)$ 满足定解问题 $u_t-u_{xx}=f(x,t)$ ($(x,t)\\in Q_T$), $u(0,t)=a$, $u(l,t)=b$ ($0\\le t\\le T$), $u(x,0)=\\varphi(x)$ ($0\\le x\\le l$), 其中 $a,b$ 是常数, $Q_T=(0,l)\\times(0,T]$. 证明 $u$ 满足估计式 $\\sup_{0\\le t\\le T}\\int_0^l(u_x)^2\\,\\mathrm{d}x+\\int_0^T\\int_0^l(u_t)^2\\,\\mathrm{d}x\\,\\mathrm{d}t\\le M(\\int_0^l(\\varphi'(x))^2\\,\\mathrm{d}x+\\int_0^T\\int_0^lf^2(x,t)\\,\\mathrm{d}x\\,\\mathrm{d}t)$, 其中常数 $M$ 仅依赖于 $T$ 和 $l$.",

     "- 能量法的标准三步: 乘 $u_t$ 或 $-u_{xx}$ 后积分, 分部积分把空间导数挪到 $u$ 上, 再用 $\\mathrm{Poincar\\acute{e}}$ 或 $\\mathrm{Cauchy}$ 不等式把交叉项收回.<br><br>"
     "- 得到的是 $\\frac{\\mathrm{d}}{\\mathrm{d}t}\\int u_x^2+2\\int u_t^2\\le\\int u_t^2+\\int f^2$ 型的不等式, 一移项就出现 $\\int u_x^2$ 与 $\\int u_t^2$ 的组合; 常数 $a,b$ 只影响常数项, 可以并入 $M$.<br><br>"
     "- $M$ 依赖 $T$ 是因为要对时间积分一次 (Gronwall 或直接 $\\int_0^T$); 边界值为常数时无边界通量项, 估计最干净."),
]