# -*- coding: utf-8 -*-
# 热方程习题集题卡 2/7: 习题 5-8 (长时间行为, 圆域 Neumann, 扇形 Dirichlet 与非齐次直边).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 5 (★★★)**<br><br>解的长时间行为.<br><br>"
     "(一) 用分离变量法求解下列混合问题, 并求 $t\\to+\\infty$ 时解的极限:<br><br>"
     "(1) $u_t-a^2u_{xx}=0$ ($0&lt;x&lt;l$, $t&gt;0$), $u\\vert_{t=0}=\\varphi(x)$, $[-u_x+h(u-U_1)]\\vert_{x=0}=0$, $[u_x+h(u-U_2)]\\vert_{x=l}=0$;<br><br>"
     "(2) $u_t-a^2u_{xx}+h(u-U_0)=0$ ($0&lt;x&lt;l$, $t&gt;0$), $u\\vert_{t=0}=\\varphi(x)$, $u_x\\vert_{x=0}=u_x\\vert_{x=l}=0$.<br><br>"
     "两小题中 $\\varphi$ 是有界连续函数, $U_0,U_1,U_2,h$ 都是常数且 $h&gt;0$.<br><br>"
     "(二) 求解 $u_t-a^2u_{xx}=0$ ($0&lt;x&lt;l$), $u(x,0)=\\varphi(x)$, $u(0,t)=U_1$, $u(l,t)=U_2$, 其中 $\\varphi(0)=U_1$, $\\varphi(l)=U_2$; 试证 $\\lim_{t\\to+\\infty}u(x,t)=(1-\\frac xl)U_1+\\frac xlU_2$.",

     "- 长时间行为只看两件事: 稳态 $w$ 与最低本征值. 令 $v=u-w$, 边界齐零后 $v$ 按 $\\mathrm{e}^{-a^2\\lambda_1t}$ 衰减, 故极限就是 $w$ 本身, 与初值无关.<br><br>"
     "- (一)(1) 的 $w$ 是满足两条 Robin 条件的一次函数: $-w'\\vert_{x=0}+h(w\\vert_{x=0}-U_1)=0$ 与 $w'\\vert_{x=l}+h(w\\vert_{x=l}-U_2)=0$ 两个方程定两个常数, 解出后 $w$ 随 $x$ 线性上升; 两端 Robin 的本征值全为正, 常数不是本征函数, 故没有零衰减的模式.<br><br>"
     "- (一)(2) 的源里带 $-hU_0$, 稳态解常值 $w\\equiv U_0$ (常数在 Neumann 系里是零本征值那一项), 于是 $v$ 的常数项按 $\\mathrm{e}^{-ht}$ 衰减, $u\\to U_0$.<br><br>"
     "- (二) 的 $w$ 是连接两端值的直线, $w''=0$ 故是稳态; $\\varphi(0)=U_1$, $\\varphi(l)=U_2$ 保证 $\\varphi-w$ 在两端为零, 它的正弦展开逐项衰减, 极限即 $w$."),

    (TAG,
     H + "习题 6 (★★★)**<br><br>用分离变量法求解二维圆域上的 Laplace 方程第二边值问题. 设 $\\Omega=\\{(x,y)\\mid x^2+y^2&lt;r_0^2\\}$ ($r_0&gt;0$), 考虑 $\\Delta u=0$ 于 $\\Omega$, $\\frac{\\partial u}{\\partial n}=f(\\theta)$ 于 $\\partial\\Omega$, 其中 $n$ 是 $\\partial\\Omega$ 的单位外法向量, $f$ 是以 $2\\pi$ 为周期的已知连续函数.<br><br>"
     "(一) 证明: 问题有解的必要条件是 $\\int_0^{2\\pi}f(\\theta)\\,\\mathrm{d}\\theta=0$; 且解若存在, 必在相差一个常数的意义下唯一;<br><br>"
     "(二) 当 $f(\\theta)=\\cos\\theta$ 时求问题的解, 要求答案为非级数形式 (表为 $x,y$ 的函数);<br><br>"
     "(三) 当 $f(\\theta)=\\cos\\theta+2\\sin2\\theta$ 时求问题的解, 同样要求非级数形式;<br><br>"
     "(四) 设 $f$ 满足 (一) 中的条件, 展为 $f(\\theta)=\\frac{a_0}2+\\sum_{n=1}^\\infty(a_n\\cos n\\theta+b_n\\sin n\\theta)$, 证明问题的解可表为 $u(r,\\theta)=C+\\sum_{n=1}^\\infty\\frac{r^n}{nr_0^{n-1}}(a_n\\cos n\\theta+b_n\\sin n\\theta)$, 并求出该级数的和.",

     "- (一) 必要条件来自 Green 公式: $\\int_{\\partial\\Omega}\\frac{\\partial u}{\\partial n}\\,\\mathrm{d}s=\\int_\\Omega\\Delta u=0$, 即 $\\int f\\,\\mathrm{d}\\theta=0$; 唯一性取两解之差 $w$, $\\Delta w=0$ 且 $\\partial_nw=0$, 用 Green 第一公式得 $\\int\\vert\\nabla w\\vert^2=0$, 故 $w$ 为常数.<br><br>"
     "- 圆内调和且有界的解只能是 $r^n\\cos n\\theta$, $r^n\\sin n\\theta$ 与常数 (负幂要排除, 否则 $r\\to0$ 发散); 而 $\\partial_r(r^n\\cos n\\theta)\\vert_{r_0}=nr_0^{n-1}\\cos n\\theta$, 故边界数据直接把系数定成 $a_n/(nr_0^{n-1})$.<br><br>"
     "- (二)(三) 只需逐项匹配: $\\cos\\theta$ 对应 $r\\cos\\theta=x$; $2\\sin2\\theta$ 的系数是 $2$, 除以 $2r_0$ 后配 $r^2\\sin2\\theta$, 即 $\\frac{2xy}{r_0}$; 常数任意, 与 (一) 的相差常数一致.<br><br>"
     "- (四) 求和靠 $\\sum_{n\\ge1}\\frac{\\rho^n}{n}\\cos n\\psi=-\\frac12\\ln(1-2\\rho\\cos\\psi+\\rho^2)$ 与对应的正弦级数 $\\arctan\\frac{\\rho\\sin\\psi}{1-\\rho\\cos\\psi}$, 结果是 Poisson 核的对数: $u$ 差一常数等于 $\\frac{r_0}{2\\pi}\\int_0^{2\\pi}f(\\theta')\\ln\\frac{r_0^2}{r_0^2-2rr_0\\cos(\\theta-\\theta')+r^2}\\,\\mathrm{d}\\theta'$, 对 $r$ 求导正好回到 $f$."),

    (TAG,
     H + "习题 7 (★★)**<br><br>扇形区域上的 Laplace 方程第一边值问题, 极坐标下 $\\Delta u=\\frac{\\partial^2u}{\\partial r^2}+\\frac1r\\frac{\\partial u}{\\partial r}+\\frac1{r^2}\\frac{\\partial^2u}{\\partial\\theta^2}$.<br><br>"
     "(一) 用分离变量法求解四分之一圆上的边值问题 $\\Delta u=0$ ($0&lt;r&lt;r_0$, $0&lt;\\theta&lt;\\frac{\\pi}2$), $u(r,0)=u(r,\\frac{\\pi}2)=0$ ($0&lt;r&lt;r_0$), $u(r_0,\\theta)=f(\\theta)$ ($0\\le\\theta\\le\\frac{\\pi}2$), 其中 $f$ 已知且 $f(0)=f(\\frac{\\pi}2)=0$; 求出特征值与特征函数, 写出级数形式解并确定全部系数;<br><br>"
     "(二) 当 $f(\\theta)=\\sin2\\theta$ 时求出 (一) 中问题的解, 并把答案表为 $x,y$ 的函数;<br><br>"
     "(三) 用分离变量法求解半圆上的边值问题 $\\Delta u=0$ ($0&lt;r&lt;r_0$, $0&lt;\\theta&lt;\\pi$), $u(r,0)=u(r,\\pi)=0$, $u(r_0,\\theta)=f(\\theta)$ ($0\\le\\theta\\le\\pi$), 其中 $f$ 已知且 $f(0)=f(\\pi)=0$; 求出特征值与特征函数, 写出级数形式解并确定全部系数;<br><br>"
     "(四) 当 $f(\\theta)=\\sin\\theta$ 时求出 (三) 中问题的解, 并把答案表为 $x,y$ 的函数.",

     "- 扇形上分离 $u=R\\Theta$: 角度方程 $\\Theta''+\\lambda\\Theta=0$ 由两条直边定本征系, 径向方程是 Euler 方程, 两支是 $r^{\\pm\\sqrt\\lambda}$; 在角点 $r=0$ 有界这条把负幂全部去掉, 只剩 $r^{\\sqrt\\lambda}$, 再用圆弧数据定系数.<br><br>"
     "- (一) 四分之一圆的直边跨 $\\frac{\\pi}2$, 故 $\\sqrt\\lambda=2n$, 特征函数 $\\sin2n\\theta$, 解是 $\\sum c_n(\\frac r{r_0})^{2n}\\sin2n\\theta$, $c_n$ 是 $f$ 的正弦展开系数; 分母的 $r_0^{2n}$ 只是把级数写成无量纲比值.<br><br>"
     "- (二) $f=\\sin2\\theta$ 只有 $n=1$: 解是 $\\frac r{r_0}\\sin2\\theta$, 而 $\\sin2\\theta=\\frac{2xy}{r^2}$, 故 $u=\\frac{2xy}{r_0}$ -- 一次齐次多项式, 与直接验算 $\\Delta(xy)=0$ 相合.<br><br>"
     "- (三)(四) 半圆的直边跨 $\\pi$, 故 $\\sqrt\\lambda=n$, $\\sin n\\theta$, 解 $\\sum c_n(\\frac r{r_0})^n\\sin n\\theta$; $f=\\sin\\theta$ 只剩 $n=1$, 解 $\\frac r{r_0}\\sin\\theta=\\frac y{r_0}$."),

    (TAG,
     H + "习题 8 (★★★)**<br><br>扇形区域上的 Laplace 方程第一边值问题 (续): 直边上为一般 (非齐次) 边界条件. 利用叠加原理把解表成 $u=v+w$: $v$ 承担直边上的非齐次数据, $w$ 在直边上取零值, 在圆弧上补偿数据之差.<br><br>"
     "(一) 对四分之一圆上的边值问题 $\\Delta u=0$ ($0&lt;r&lt;r_0$, $0&lt;\\theta&lt;\\frac{\\pi}2$), $u(r,0)=g_1(r)$, $u(r,\\frac{\\pi}2)=g_2(r)$ ($0&lt;r&lt;r_0$), $u(r_0,\\theta)=f(\\theta)$, 设直边数据可按奇次幂展开 $g_1(r)=\\sum_{n=1}^\\infty A_n^{(1)}r^{2n-1}$, $g_2(r)=\\sum_{n=1}^\\infty A_n^{(2)}r^{2n-1}$, 试证 $v_1=\\sum A_n^{(1)}r^{2n-1}\\cos(2n-1)\\theta$ 与 $v_2=\\sum A_n^{(2)}r^{2n-1}\\sin(2n-1)\\theta$ 都是调和函数, 且 $v_1$ 在 $\\theta=\\frac{\\pi}2$ 上为零, 在 $\\theta=0$ 上取 $g_1$; $v_2$ 在 $\\theta=0$ 上为零, 在 $\\theta=\\frac{\\pi}2$ 上取 $g_2$ (符号可吸收进系数); 令 $v=v_1+v_2$, 记 $h(\\theta)=v(r_0,\\theta)$, 按习题 7 (一) 求出圆弧上取 $f-h$, 直边上为零的 $w$, 即得级数形式解;<br><br>"
     "(二) 对 (一) 中取 $g_1(r)=r$, $g_2(r)=0$, $f(\\theta)=r_0\\cos\\theta$ 的情形, 求出解并表为 $x,y$ 的函数;<br><br>"
     "(三) 对半圆上的边值问题 $\\Delta u=0$ ($0&lt;r&lt;r_0$, $0&lt;\\theta&lt;\\pi$), $u(r,0)=g_1(r)$, $u(r,\\pi)=g_2(r)$, $u(r_0,\\theta)=f(\\theta)$, 设 $g_1(r)=\\sum A_n^{(1)}r^{n-\\frac12}$, $g_2(r)=\\sum A_n^{(2)}r^{n-\\frac12}$ (可行的条件是 $\\frac{g_i(r)}{\\sqrt r}$ 为 $r$ 的解析函数). 模仿 (一) 构造 $v_1,v_2$, 写出 $u=v+w$ 的级数形式解, 并说明为使解连续到边界, 数据应满足的角点相容条件;<br><br>"
     "(四) 对 (三) 中取 $g_1(r)=\\sqrt r$, $g_2(r)=0$, $f(\\theta)=\\sqrt{r_0}\\cos\\frac\\theta2$ 的情形, 求出解; 验证此解在角点 $r=0$ 附近满足 $\\vert\\nabla u\\vert\\sim r^{-1/2}$, 从而解在角点不是 $C^1$ 的.",

     "- (一) 的关键是 $r^{2n-1}\\cos(2n-1)\\theta=\\mathrm{Re}\\,z^{2n-1}$ 与 $r^{2n-1}\\sin(2n-1)\\theta=\\mathrm{Im}\\,z^{2n-1}$ 都调和, 而且 $\\cos(2n-1)\\theta$ 在 $\\theta=\\frac{\\pi}2$ 恰为零, $\\sin(2n-1)\\theta$ 在 $\\theta=0$ 恰为零 -- 奇次幂正好配直边所跨的 $\\frac{\\pi}2$, 一条边各自被一个函数族担住.<br><br>"
     "- (二) $g_1=r$ 给 $v_1=r\\cos\\theta=x$, $g_2=0$ 给 $v_2=0$; 于是 $h=v\\vert_{r_0}=r_0\\cos\\theta$ 与 $f$ 相同, $f-h=0$, $w$ 在圆弧与直边上都是零, 故 $w\\equiv0$, 解就是 $u=x$; 直接验算可见 $\\Delta x=0$, 两条直边与圆弧数据全对.<br><br>"
     "- (三) 直边跨 $\\pi$, 幂次换成半整数 $n-\\frac12$, 角度因子是 $\\cos(n-\\frac12)\\theta$ 与 $\\sin(n-\\frac12)\\theta$; 连续到角点要求 $g_1(0)=g_2(0)=0$ 且 $f$ 在两端分别与 $g_1(r_0)$, $g_2(r_0)$ 接上, 这正是 $\\frac{g_i}{\\sqrt r}$ 解析的意义.<br><br>"
     "- (四) $\\sqrt r\\cos\\frac\\theta2=\\mathrm{Re}\\,\\sqrt z$ 同时满足两条直边与圆弧数据, 故 $v_1$ 本身就是解, $w\\equiv0$; 它的梯度是 $\\frac12r^{-1/2}$ 的量级, 在角点无界 -- 半整数幂的解在角点只到 $C^0$, 这是扇形区域角点数据不为零的代价."),
]