# -*- coding: utf-8 -*-
# 热方程习题集题卡 4/7: 习题 13-16 (圆环, Robin 与扇环, 形式解的正则性, Schrödinger).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 13 (★★★)**<br><br>圆环域 $r_1&lt;r&lt;r_2$ 上的边值问题:<br><br>"
     "(一) $\\Delta u=0$ ($r_1&lt;r&lt;r_2$, $0&lt;\\theta&lt;2\\pi$), $u(r_1,\\theta)=f_1(\\theta)$, $u(r_2,\\theta)=f_2(\\theta)$, $0\\le\\theta\\le2\\pi$, 其中 $f_1,f_2$ 已知; 写出级数形式解并确定全部系数 (注意径向方程的通解中含有 $\\ln r$ 与 $r^{\\pm n}$ 型项);<br><br>"
     "(二) $\\Delta u=-r^2\\sin2\\theta$ ($r_1&lt;r&lt;r_2$, $0&lt;\\theta&lt;2\\pi$), $u_r(r_1,\\theta)=u_r(r_2,\\theta)=0$ (提示: $\\Delta(r^4\\sin2\\theta)=12r^2\\sin2\\theta$, 先取特解把方程齐次化).",

     "- (一) 径向方程 $r^2R''+rR'-n^2R=0$ 的通解是 $r^n$ 与 $r^{-n}$, 而 $n=0$ 那一支是 $1$ 与 $\\ln r$; 圆环没有 $r=0$, 故两支都得留 -- 这是与圆域唯一的差别, 圆域的负幂与 $\\ln r$ 由有界性排除.<br><br>"
     "- (一) 的系数靠两条圆弧的数据定: 每个 $n$ 是一组两个未知数两个方程的线性组, 解出 $(r_1^n,r_1^{-n})$ 与 $(r_2^n,r_2^{-n})$ 的组合系数; 内半径 $r_1$ 不能取零.<br><br>"
     "- (二) 取 $w=-\\frac1{12}r^4\\sin2\\theta$ 使 $\\Delta w=-r^2\\sin2\\theta$, 于是 $v=u-w$ 调和, 边界条件换成 $v_r(r_i,\\theta)=\\frac13r_i^3\\sin2\\theta$; $v$ 只有 $n=2$ 一项, 径向取 $r^{\\pm2}$ 的组合, 两个 Neumann 条件恰好定两个系数 (相容条件自动满足, 因为右端的积分零点)."),

    (TAG,
     H + "习题 14 (★★★)**<br><br>"
     "(一) 设 $h&gt;0$ 为常数, 求解圆域上的 Robin 边值问题 $\\Delta u=0$ ($0&lt;r&lt;R_0$, $0&lt;\\theta&lt;2\\pi$), $u_r(R_0,\\theta)+hu(R_0,\\theta)=f(\\theta)$, $0\\le\\theta\\le2\\pi$, 其中 $f$ 已知; 先证明解至多一个, 再写出级数形式解并确定全部系数;<br><br>"
     "(二) 设 $0&lt;\\alpha\\le2\\pi$, 在扇形 $0&lt;r&lt;a$, $0&lt;\\theta&lt;\\alpha$ 上求解: 直边 $\\theta=0$ 与 $\\theta=\\alpha$ 上 $u_\\theta=0$, 圆弧上 $u(a,\\theta)=\\varphi(\\theta)$, 其中 $\\varphi\\in C^1[0,\\alpha]$ 且 $\\varphi'(0)=\\varphi'(\\alpha)=0$;<br><br>"
     "(三) 在同样的扇形上求解: 直边上 $u=0$, 圆弧上 $\\frac{\\partial u}{\\partial n}(a,\\theta)=\\varphi(\\theta)$, 其中 $\\varphi$ 已知 ($n$ 为外法向);<br><br>"
     "(四) 在扇环 $a&lt;r&lt;b$, $0&lt;\\theta&lt;\\alpha$ 上求解 $\\Delta u=0$, $u(a,\\theta)=\\varphi_1(\\theta)$, $u(b,\\theta)=\\varphi_2(\\theta)$, $u(r,0)=\\psi_1(r)$, $u(r,\\alpha)=\\psi_2(r)$ (提示: 用叠加原理 $u=u_1+u_2$ 把问题分解为直边数据为零与圆弧数据为零的两个问题; 前者对 $\\theta$ 作正弦展开, 后者先作变换 $r=\\mathrm{e}^s$, 用所得特征函数系展开).",

     "- (一) 唯一性先做: 两解之差 $w$ 调和且带齐次 Robin 条件, Green 公式给 $\\int_\\Omega\\vert\\nabla w\\vert^2+h\\oint_{\\partial\\Omega}w^2=0$, 由 $h&gt;0$ 得 $w\\equiv0$; 存在性由级数给出, 故恰有一个.<br><br>"
     "- (一) 的系数: $u=\\sum(\\frac r{R_0})^n(a_n\\cos n\\theta+b_n\\sin n\\theta)$, 代入 $u_r+hu$ 得 $(\\frac n{R_0}+h)$ 乘系数等于 $f$ 的 Fourier 系数, 故系数是 $f_n R_0/(n+hR_0)$; 常数项在 $n=0$ 时系数是 $f_0/h$, 与 $h$ 的大小直接挂钩.<br><br>"
     "- (二) 直边 $u_\\theta=0$ 取余弦系 $\\cos\\frac{n\\pi\\theta}\\alpha$ (含 $n=0$ 常数项), $\\varphi'(0)=\\varphi'(\\alpha)=0$ 正是余弦展开在端点的相容条件, 少了它圆弧数据在角点接不上.<br><br>"
     "- (三) 直边 $u=0$ 取正弦系 $\\sin\\frac{n\\pi\\theta}\\alpha$ ($n\\ge1$); 圆弧给的是法向导数, 对应 $\\frac{n\\pi}{\\alpha}a^{\\frac{n\\pi}\\alpha-1}$ 乘系数, 故系数要除以这个量.<br><br>"
     "- (四) 拆成两块: 直边数据那一块用 (三) 的正弦系; 圆弧数据那一块令 $r=\\mathrm{e}^s$, Euler 方程化为常系数, 特征函数是 $\\sin\\frac{k\\pi s}{\\ln(b/a)}$, 系数由 $\\varphi_i$ 在 $[a,b]$ 上的展开给; 两块在各自边界上为零, 叠加即得."),

    (TAG,
     H + "习题 15 (★★★)**<br><br>设 $\\varphi\\in C^1[0,l]$ 且 $\\varphi(0)=\\varphi(l)=0$, 考虑 $u_t-a^2u_{xx}=0$ ($0&lt;x&lt;l$, $t&gt;0$), $u(0,t)=u(l,t)=0$, $u(x,0)=\\varphi(x)$ 的形式解 $u(x,t)=\\sum_{n=1}^\\infty\\varphi_n\\mathrm{e}^{-a^2\\lambda_nt}\\sin\\frac{n\\pi x}l$, $\\lambda_n=(\\frac{n\\pi}l)^2$, $\\varphi_n=\\frac2l\\int_0^l\\varphi(x)\\sin\\frac{n\\pi x}l\\,\\mathrm{d}x$.<br><br>"
     "(一) 证明 $\\vert\\varphi_n\\vert\\le\\frac2{n\\pi}\\int_0^l\\vert\\varphi'(x)\\vert\\,\\mathrm{d}x$ (分部积分);<br><br>"
     "(二) 利用 (一) 证明: 在 $\\bar Q_T$ 的任一闭子区域 $[0,l]\\times[t_0,T]$ ($t_0&gt;0$) 上, 级数可对 $x$ 逐项微分两次, 对 $t$ 逐项微分一次, 且所得级数一致收敛, 从而 $u\\in C^{2,1}(Q_T)$ 并满足方程与齐次边界条件;<br><br>"
     "(三) 证明 $u\\in C(\\bar Q_T)$ 且 $u(x,0)=\\varphi(x)$ (用到 $\\varphi(0)=\\varphi(l)=0$ 时 Fourier 正弦级数的一致收敛性);<br><br>"
     "(四) 取 $\\varphi\\equiv1$ (不满足角点相容条件), 写出形式解, 并证明它不可能延拓成 $\\bar Q_T$ 上的连续函数, 从而说明相容条件 $\\varphi(0)=\\varphi(l)=0$ 的必要性.",

     "- (一) 分部积分把导数搬到 $\\varphi'$ 上, 边界项因 $\\varphi(0)=\\varphi(l)=0$ 消失, 得 $\\vert\\varphi_n\\vert$ 至少按 $1/n$ 衰减; 这一条是后面所有一致收敛的唯一来源.<br><br>"
     "- (二) 在 $t\\ge t_0&gt;0$ 上, 时间因子 $\\mathrm{e}^{-a^2\\lambda_nt_0}$ 提供指数小量, 求导带出的 $n^2$ 被它压住: 逐项求导后的级数被 $C\\sum n^2\\cdot\\frac1n\\mathrm{e}^{-cn^2t_0}$ 控制, 对每个 $t_0&gt;0$ 都收敛, 故 $C^{2,1}$ 与方程成立.<br><br>"
     "- (三) 到 $t=0$ 这一层没有指数因子可用, 只能靠 $\\varphi$ 自身的正则性: $\\varphi\\in C^1$ 且 $\\varphi(0)=\\varphi(l)=0$ 使正弦级数一致收敛到 $\\varphi$ (端点为零保证延拓后连续), 故 $u$ 在 $\\bar Q_T$ 上连续且取到初值.<br><br>"
     "- (四) $\\varphi\\equiv1$ 的展开只有奇数项, 系数按 $1/n$ 衰减, 在 $0&lt;x&lt;l$ 内 $t\\to0$ 时级数趋于 $1$; 而 $t&gt;0$ 时 $u(0,t)=0$ 恒成立. 端点与 $t\\to0$ 的两个极限不能交换, 故不存在 $\\bar Q_T$ 上的连续延拓; 角点相容条件正是 $C(\\bar Q_T)$ 的必要条件."),

    (TAG,
     H + "习题 16 (★★★)**<br><br>利用 Fourier 变换求解 Schrödinger 方程的初值问题 $u_t-\\mathrm{i}\\Delta u=f$ ($(x,t)\\in\\mathbb{R}^{n+1}_+$), $u(x,0)=\\varphi(x)$, $x\\in\\mathbb{R}^n$.",

     "- 对 $x$ 作 Fourier 变换: $\\hat{u}_t+\\mathrm{i}\\vert\\xi\\vert^2\\hat{u}=\\hat{f}$, 这是一阶线性常微分方程, 解得 $\\hat{u}=\\mathrm{e}^{-\\mathrm{i}\\vert\\xi\\vert^2t}\\hat{\\varphi}+\\int_0^t\\mathrm{e}^{-\\mathrm{i}\\vert\\xi\\vert^2(t-\\tau)}\\hat{f}(\\xi,\\tau)\\,\\mathrm{d}\\tau$.<br><br>"
     "- 与热方程只差一个系数: $a^2$ 换成 $-\\mathrm{i}$, 指数从实变虚; 逆变换不再是 Gaussian 的卷积而是振荡积分, 基本解是 $\\frac{1}{(4\\pi\\mathrm{i}t)^{n/2}}\\mathrm{e}^{\\mathrm{i}\\vert x\\vert^2/(4t)}$.<br><br>"
     "- 由 Plancherel, $\\mathrm{e}^{-\\mathrm{i}\\vert\\xi\\vert^2t}$ 是 $L^2$ 上的等距算子, 故对 $\\varphi\\in L^2$ 解在整个时间轴上存在, 且 $\\Vert u(\\cdot,t)\\Vert_{L^2}$ 守恒 -- 热方程的解在 $L^2$ 上衰减, Schrödinger 的只改相位, 这是两类方程最本质的差别."),
]