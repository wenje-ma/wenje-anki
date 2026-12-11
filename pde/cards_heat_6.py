# -*- coding: utf-8 -*-
# 热方程习题集题卡 6/7: 习题 25-32 (Fourier 变换解 Cauchy 问题, 不变群, 相似解, 半无界).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 25 (★★)**<br><br>用 Fourier 变换法求解热传导方程的初值问题 $u_t-u_{xx}=0$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=c_1$ ($x&lt;0$), $u(x,0)=c_2$ ($x&gt;0$), 其中 $c_1,c_2$ 是常数.",

     "- 阶梯初值不可积, 变换要在分布意义下做: 常数给 $\\delta$, 符号函数给 $\\mathrm{p.v.}\\frac1{\\mathrm{i}\\xi}$, 各项乘 $\\mathrm{e}^{-\\xi^2t}$ 后仍能反演.<br><br>"
     "- 反演的结果是 $\\frac{c_1+c_2}2+\\frac{c_2-c_1}2\\Phi(\\frac x{2\\sqrt t})$, $\\Phi$ 是误差积分; 也可以理解为两个半空间热核的叠加, 跳变处永远取两端值的平均, 这是热核对称性的直接后果.<br><br>"
     "- 用自相似变量 $\\eta=\\frac x{2\\sqrt t}$ 看更省事: 解只依赖 $\\eta$, 初值给出 $\\eta\\to\\pm\\infty$ 的边值, 中间是 $\\Phi$ 的图形."),

    (TAG,
     H + "习题 26 (★★)**<br><br>求解初值问题 $u_t-u_{xx}-tu=0$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=\\varphi(x)$, $x\\in\\mathbb{R}$.",

     "- 变换后是常微分方程: $\\hat{u}_t+(\\xi^2-t)\\hat{u}=0$, 系数里带 $t$ 只是让指数多一项, 解得 $\\hat{u}=\\hat{\\varphi}(\\xi)\\exp(-\\xi^2t+\\frac{t^2}2)$.<br><br>"
     "- 反演拆成两层: $\\mathrm{e}^{-\\xi^2t}$ 是热核的变换, $\\mathrm{e}^{t^2/2}$ 与 $\\xi$ 无关只是整体放大; 故解是 $\\mathrm{e}^{t^2/2}$ 乘上初值的热核卷积, 空间形状不变, 幅度随时间指数涨.<br><br>"
     "- 与习题 2(二) 的阻尼项对照: 那里的系数是常数, 时间因子整体平移; 这里的系数是 $t$, 指数上是 $t$ 的二次式, 涨得更快."),

    (TAG,
     H + "习题 27 (★★)**<br><br>求解初值问题 $u_t-a^2u_{xx}=Ax$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=\\sin\\theta x$, $x\\in\\mathbb{R}$, 其中 $A,\\theta$ 是常数.",

     "- 源项是 $x$ 的一次式, 先找同样形式的特解: 试 $w=Axt$, 则 $w_t=Ax$ 而 $w_{xx}=0$, 正好把源项吸收掉.<br><br>"
     "- 于是 $v=u-w$ 满足齐次方程与初值 $\\sin\\theta x$ (因 $w(x,0)=0$), 解是 $\\mathrm{e}^{-a^2\\theta^2t}\\sin\\theta x$; 合起来 $u=Axt+\\mathrm{e}^{-a^2\\theta^2t}\\sin\\theta x$.<br><br>"
     "- 要点: 多项式源项对应多项式特解, 不必动用变换; 变换法在分布意义下也能做, 但要处理 $\\delta$ 的导数, 反而绕远."),

    (TAG,
     H + "习题 28 (★★)**<br><br>求解下列初值问题: $u_t=a^2u_{xx}$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=1+x+x^2$, $x\\in\\mathbb{R}$.",

     "- 初值是二次多项式, 热算子把二次多项式仍映成二次多项式: 设 $u$ 为 $x$ 的二次式, $u_{xx}$ 是常数 $2$(取首项系数 $1$), 于是 $u_t=2a^2$ 给出时间方向的一次项.<br><br>"
     "- 结果就是 $1+x+x^2+2a^2t$; 验算: $u_t=2a^2$, $a^2u_{xx}=a^2\\cdot2$, 相等, 初值也对.<br><br>"
     "- 与习题 27 同一路子: 多项式初值不必卷积, 直接配一个多项式解; 热核卷积当然也能算出同一结果, 但要算 $x^2$ 的矩."),

    (TAG,
     H + "习题 29 (★★★)**<br><br>利用 Fourier 变换求解定解问题 $u_t-a^2u_{xx}-bu_x-cu=f(x,t)$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=\\varphi(x)$, $x\\in\\mathbb{R}$, 其中 $a,b,c$ 是常数.",

     "- 变换后是一阶方程 $\\hat{u}_t+(a^2\\xi^2+\\mathrm{i}b\\xi-c)\\hat{u}=\\hat{f}$, 三项各管一件事: $a^2\\xi^2$ 是扩散, $\\mathrm{i}b\\xi$ 是漂移, $-c$ 是整体增长.<br><br>"
     "- 解得 $\\hat{u}=\\mathrm{e}^{-(a^2\\xi^2+\\mathrm{i}b\\xi-c)t}\\hat{\\varphi}+\\int_0^t\\mathrm{e}^{-(a^2\\xi^2+\\mathrm{i}b\\xi-c)(t-\\tau)}\\hat{f}(\\xi,\\tau)\\,\\mathrm{d}\\tau$.<br><br>"
     "- 反演按因子逐个还原: $\\mathrm{e}^{-a^2\\xi^2t}$ 给热核, $\\mathrm{e}^{-\\mathrm{i}b\\xi t}$ 给平移 $x\\to x-bt$, $\\mathrm{e}^{ct}$ 只是放大; 于是解是热核沿 $x-bt$ 卷积初值再乘 $\\mathrm{e}^{ct}$, 源项按 Duhamel 叠加同一核.<br><br>"
     "- 物理上就是「扩散加匀速漂移加线性反应」三者的乘积结构, 三项互不干扰, 这是常系数方程的便利."),

    (TAG,
     H + "习题 30 (★★★)**<br><br>求证: 若 $u(x,t)$ 是热传导方程 $u_t-a^2u_{xx}=0$ 的解, 则函数<br><br>"
     "(一) $u(kx+\\alpha,k^2t+\\beta)$ ($k,\\alpha,\\beta$ 都是常数);<br><br>"
     "(二) $\\frac1{\\sqrt t}\\mathrm{e}^{-\\frac{x^2}{4a^2t}}u(\\frac xt,-\\frac1t)$ ($t&gt;0$)<br><br>也是热传导方程的解.",

     "- 两小题都是直接验算, 用链式法则把导数搬到新变量上: (一) 空间缩放 $k$ 与时间缩放 $k^2$ 必须配套, 否则 $u_{xx}$ 与 $u_t$ 的系数配不平, 这正是热方程的量纲 (空间二次对时间一次).<br><br>"
     "- (二) 是 Appell 变换: $x\\mapsto\\frac xt$, $t\\mapsto-\\frac1t$ 加上 Gaussian 因子与 $t^{-1/2}$, 把解映成解; 它的用途是把 $t\\to\\infty$ 的长时间行为换成 $t\\to0$ 的短时间行为, 两个端点互为镜像.<br><br>"
     "- 合起来说明热方程有一族标度不变性 (也是基本解只依赖 $\\frac{x}{2a\\sqrt t}$ 的原因), 习题 31 正是在这族变换下找不变解."),

    (TAG,
     H + "习题 31 (★★★)**<br><br>求热传导方程 $\\frac{\\partial u}{\\partial t}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ 的所有形如 $u=\\frac1{\\sqrt t}f(\\frac x{2a\\sqrt t})$ ($t&gt;0$) 的解.",

     "- 代进方程是为自相似变量 $\\eta=\\frac x{2a\\sqrt t}$ 找一个常微分方程: 时间导数给出 $-\\frac1{2t}(f+\\eta f')$, 空间二阶导给出 $\\frac1{4a^2t}f''\\cdot a^2$, 两者相消后得 $f''+2\\eta f'+2f=0$.<br><br>"
     "- 这个方程可积一次: $(f'+2\\eta f)'=0$? 更直接地, 注意 $f''+2\\eta f'+2f=(f'+2\\eta f)'+...$, 或用 $(\\mathrm{e}^{\\eta^2}f')'=-2\\mathrm{e}^{\\eta^2}f$; 通解是 $f=C_1\\mathrm{e}^{-\\eta^2}+C_2\\mathrm{e}^{-\\eta^2}\\int_0^\\eta\\mathrm{e}^{s^2}\\,\\mathrm{d}s$.<br><br>"
     "- 有界性挑出 $C_2=0$: 第二个解在 $\\eta\\to\\infty$ 指数增长, 对应 $u$ 不衰减的解; 剩下 $C_1\\mathrm{e}^{-\\eta^2}$ 就是基本解的形状, 全族相似解由一个 Gaussian 张成.<br><br>"
     "- 与习题 30(一) 连起来看: 形如 $t^{-1/2}f$ 的假设已经把标度定死, 剩下的自由度只有常数与时间平移."),

    (TAG,
     H + "习题 32 (★★★)**<br><br>利用 Poisson 公式推导半无界问题 $u_t-u_{xx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x&gt;0$), $u(0,t)=g(t)$ ($t&gt;0$) 的显式解 $u(x,t)=\\frac x{\\sqrt{4\\pi}}\\int_0^t\\frac1{(t-s)^{3/2}}\\mathrm{e}^{-\\frac{x^2}{4(t-s)}}g(s)\\,\\mathrm{d}s$, 其中 $g(0)=0$ (提示: 令 $v(x,t)=u(x,t)-g(t)$, 然后把 $v(x,t)$ 奇延拓到 $x&lt;0$, 再利用 Poisson 公式求解).",

     "- 提示的路子是三步: 先减掉 $g(t)$ 使边界齐零, 再奇延拓到 $x&lt;0$ (奇函数在 $x=0$ 为零, 边界条件自动满足), 最后在整条直线上用 Poisson 公式.<br><br>"
     "- 奇延拓后初始数据为零, 源来自 $-g'(t)$ 这一项, 由 Duhamel 原理叠加热核: 每份 $g'(s)$ 的贡献是一个热核, 对 $s$ 积分后 $g'$ 移到 $g$ 上 (分部积分), $g(0)=0$ 消掉边界项.<br><br>"
     "- 结构的要点: 半无界问题带非齐次边界, 等价于在边界上放一个随时间变化的源; 结果里 $\\mathrm{e}^{-x^2/(4(t-s))}/(t-s)^{3/2}$ 正是热核对 $x$ 求导 (边界通量), 与「边界值由热核的通量驱动」一致."),
]