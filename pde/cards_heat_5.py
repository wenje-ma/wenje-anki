# -*- coding: utf-8 -*-
# 热方程习题集题卡 5/7: 习题 17-24 (Fourier 变换的定义计算与性质).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 17 (★★)**<br><br>按定义求下列函数的 Fourier 变换:<br><br>"
     "(一) $f(x)=\\frac{\\sin ax}x$ ($a&gt;0$);<br><br>"
     "(二) $f(x)=x^2$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$;<br><br>"
     "(三) $f(x)=\\cos\\xi_0x$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$);<br><br>"
     "(四) $f(x)=\\vert x\\vert$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$;<br><br>"
     "(五) $f(x)=1-\\frac{\\vert x\\vert}a$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$;<br><br>"
     "(六) $f(x)=\\sin\\xi_0x$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$, $\\xi_0&gt;0$;<br><br>"
     "(七) $f(x)=\\mathrm{e}^{-a\\vert x\\vert}$ ($a&gt;0$);<br><br>"
     "(八) $f(x)=\\cos x\\,\\mathrm{e}^{-a\\vert x\\vert}$ ($a&gt;0$).",

     "- (一) 是奇函数的商, 但整体为偶: $\\sin(ax)/x$ 与 $\\cos\\xi x$ 相乘后整个积分化为 $\\int_0^\\infty\\frac{\\sin ax\\cos\\xi x}x\\,\\mathrm{d}x$, 用 Dirichlet 积分得矩形: $\\vert\\xi\\vert&lt;a$ 时为常数, $\\vert\\xi\\vert&gt;a$ 时为零.<br><br>"
     "- (二)(三)(四)(五) 都是截断型偶函数: 只留余弦核, 积分限收到 $[0,a]$, 每次分部积分把 $\\frac1\\xi$ 的幂提高一级; (五) 的三角形是 $\\frac{\\sin^2}{\\xi^2}$ 型 (非负), 与 (二) 的 $\\frac{\\cos}{\\xi^3}$ 型对照.<br><br>"
     "- (六) 是截断型奇函数: 只留正弦核, 结果带 $-\\mathrm{i}$, 且是两个 $\\frac{\\sin a(\\xi\\mp\\xi_0)}{\\xi\\mp\\xi_0}$ 的差; 截断把 $\\delta$ 型的集中换成了 $\\mathrm{sinc}$ 的旁瓣.<br><br>"
     "- (七) 拆 $(0,\\infty)$ 与 $(-\\infty,0)$ 两段, 各自是复指数积分, 得 $\\frac{2a}{a^2+\\xi^2}$; (八) 先把 $\\cos x$ 写成 $\\frac12(\\mathrm{e}^{\\mathrm{i}x}+\\mathrm{e}^{-\\mathrm{i}x})$, 用 (七) 的调制性质, 结果是两条 Lorentz 线相加."),

    (TAG,
     H + "习题 18 (★★)**<br><br>利用已知变换及 Fourier 变换的性质, 求下列函数的 Fourier 变换:<br><br>"
     "(一) $f(x)=x\\mathrm{e}^{-a\\vert x\\vert}$ ($a&gt;0$);<br><br>"
     "(二) $f(x)=x^2\\mathrm{e}^{-a\\vert x\\vert}$ ($a&gt;0$);<br><br>"
     "(三) $f(x)=\\sin\\xi_0x\\,\\mathrm{e}^{-a\\vert x\\vert}$ ($a&gt;0$, $\\xi_0&gt;0$);<br><br>"
     "(四) $f(x)=\\mathrm{e}^{\\mathrm{i}\\mu x}$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$, $\\mu\\in\\mathbb{R}$;<br><br>"
     "(五) $f(x)=\\mathrm{e}^{\\mathrm{i}\\xi_0x}$ ($\\vert x\\vert\\le a$), $f(x)=0$ ($\\vert x\\vert&gt;a$), $a&gt;0$, $\\xi_0\\in\\mathbb{R}$;<br><br>"
     "(六) $f(x)=\\mathrm{e}^{-ax^2+\\mathrm{i}bx+c}$ ($a&gt;0$, $b,c\\in\\mathbb{R}$);<br><br>"
     "(七) $f(x)=\\frac1{a^2+x^2}$ ($a&gt;0$);<br><br>"
     "(八) $f(x)=\\frac x{a^2+x^2}$ ($a&gt;0$);<br><br>"
     "(九) $f(x)=\\frac1{(a^2+x^2)^2}$ ($a&gt;0$).",

     "- 全部靠在习题 17 的结果上加性质, 不再重算积分: 乘 $x$ 变成对 $\\xi$ 求导 ($x\\mapsto\\mathrm{i}\\frac{\\mathrm{d}}{\\mathrm{d}\\xi}$), 乘 $\\mathrm{e}^{\\mathrm{i}\\mu x}$ 变成平移 $\\hat{f}(\\xi-\\mu)$, 二次式先配方.<br><br>"
     "- (一)(二) 由 (17七) 的 $\\frac{2a}{a^2+\\xi^2}$ 求一阶, 二阶导数; 偶函数的变换仍是偶函数, 奇函数的变换是奇函数, 求导后奇偶性要对得上.<br><br>"
     "- (三)(四)(五) 是调制: $\\sin\\xi_0x\\,\\mathrm{e}^{-a\\vert x\\vert}$ 拆成两条平移的 Lorentz 线再取组合; (四) 是矩形乘复指数, 结果是中心平移到 $\\mu$ 的 $\\mathrm{sinc}$.<br><br>"
     "- (六) 配方成 $-a(x-\\frac{\\mathrm{i}b}{2a})^2+c+\\frac{b^2}{4a}$, 用 Gaussian 的变换 $\\sqrt{\\frac\\pi a}\\mathrm{e}^{-\\xi^2/(4a)}$ 再加平移因子.<br><br>"
     "- (七) 用 (17七) 的对偶 (对称性): 变换与逆变换只差符号, 得 $\\frac\\pi a\\mathrm{e}^{-a\\vert\\xi\\vert}$; (八) 是 (七) 乘 $x$, 即对 $\\xi$ 求导; (九) 用 $\\frac1{(a^2+x^2)^2}=-\\frac1{2a}\\frac{\\partial}{\\partial a}\\frac1{a^2+x^2}$ 把幂次变回一阶."),

    (TAG,
     H + "习题 19 (★★)**<br><br>设 $f(x)$ 在 $\\mathbb{R}$ 上分段连续, 绝对可积, 函数 $g(x)=\\int_{-\\infty}^xf(\\xi)\\,\\mathrm{d}\\xi$ 在 $\\mathbb{R}$ 上绝对可积, 证明 $\\mathcal{F}[g](y)=\\frac1{\\mathrm{i}y}\\hat{f}(y)$.",

     "- 分部积分: $\\int g(x)\\mathrm{e}^{-\\mathrm{i}yx}\\,\\mathrm{d}x=[g\\frac{\\mathrm{e}^{-\\mathrm{i}yx}}{-\\mathrm{i}y}]_{-\\infty}^{+\\infty}+\\frac1{\\mathrm{i}y}\\int f\\mathrm{e}^{-\\mathrm{i}yx}\\,\\mathrm{d}x$; $g$ 绝对可积使 $g(\\pm\\infty)$ 存在, 而 $g(+\\infty)$ 与 $g(-\\infty)$ 之差是 $\\int f$, 只有两者都为零边界项才消失.<br><br>"
     "- $g$ 绝对可积这一条正是用来保证 $g(\\pm\\infty)=0$ 的: 绝对可积的单调型极限存在, 由此 $g(+\\infty)=\\int f=0$, 于是 $g(-\\infty)=0$; 缺这一条时边界项留下一个 $\\delta$ 型的常数.<br><br>"
     "- 结论里除以 $\\mathrm{i}y$ 与求导时乘 $\\mathrm{i}y$ 正好互逆: 积分是求导的逆运算, 变换就把 $\\frac1{\\mathrm{i}y}$ 挂上去."),

    (TAG,
     H + "习题 20 (★★)**<br><br>设 $f_1(x)=0$ ($x&lt;0$), $f_1(x)=\\mathrm{e}^{-x}$ ($x\\ge0$); $f_2(x)=\\sin x$ ($0\\le x\\le\\frac\\pi2$), $f_2(x)=0$ ($x&lt;0$ 或 $x\\ge\\frac\\pi2$). 证明 $f_1*f_2(x)=0$ ($x\\le0$), $=\\frac12(\\sin x-\\cos x+\\mathrm{e}^{-x})$ ($0&lt;x\\le\\frac\\pi2$), $=\\frac12\\mathrm{e}^{-x}(1+\\mathrm{e}^{\\frac\\pi2})$ ($x&gt;\\frac\\pi2$).",

     "- 按定义 $f_1*f_2(x)=\\int f_1(x-y)f_2(y)\\,\\mathrm{d}y$, 两个函数都单边支撑, 积分区间是 $[0,\\frac\\pi2]$ 与 $y\\le x$ 的交, 分段点由 $x=0$ 与 $x=\\frac\\pi2$ 给出 -- 卷积的分段永远来自支撑的交.<br><br>"
     "- $0&lt;x\\le\\frac\\pi2$ 时上限是 $x$, 被积式 $\\mathrm{e}^{-(x-y)}\\sin y$, 拆成 $\\mathrm{e}^{-x}(\\sin y\\,\\mathrm{e}^{y})$ 型的初等积分; $x&gt;\\frac\\pi2$ 时上限收到 $\\frac\\pi2$, $x$ 只出现在外面的 $\\mathrm{e}^{-x}$, 故结果按指数衰减.<br><br>"
     "- $x\\le0$ 时区间为空, 直接为零; 三段的接缝处可以验算连续, 这是卷积平滑性的最小例子."),

    (TAG,
     H + "习题 21 (★★★)**<br><br>求下列函数的 Fourier 变换:<br><br>(一) $f(x)=\\cos kx^2$ ($k&gt;0$);<br><br>(二) $f(x)=\\sin kx^2$ ($k&gt;0$).",

     "- 先算 $\\mathrm{e}^{\\mathrm{i}kx^2}$: 配方 $\\mathrm{i}kx^2-\\mathrm{i}\\xi x=\\mathrm{i}k(x-\\frac\\xi{2k})^2-\\frac{\\mathrm{i}\\xi^2}{4k}$, 平移后只剩 Fresnel 积分 $\\int\\mathrm{e}^{\\mathrm{i}ku^2}\\,\\mathrm{d}u$, 其值为 $\\sqrt{\\frac\\pi k}\\mathrm{e}^{\\mathrm{i}\\pi/4}$ (沿 $45^\\circ$ 方向作围道, 或由 $\\int\\mathrm{e}^{-zu^2}=\\sqrt{\\pi/z}$ 解析延拓).<br><br>"
     "- 于是 $\\mathcal{F}[\\mathrm{e}^{\\mathrm{i}kx^2}](\\xi)=\\sqrt{\\frac\\pi k}\\mathrm{e}^{\\mathrm{i}\\pi/4}\\mathrm{e}^{-\\mathrm{i}\\xi^2/(4k)}$; $\\cos$ 与 $\\sin$ 各取实部与虚部, 结果是同频率的 $\\cos(\\frac{\\xi^2}{4k}\\mp\\frac\\pi4)$ 乘同一个常数.<br><br>"
     "- 要点: chirp 的变换还是 chirp, 相位从 $kx^2$ 变成 $-\\frac{\\xi^2}{4k}$ (参数的倒数关系), 幅度与 $k$ 的平方根成反比; 这也是 Fresnel 衍射里焦距与频率互为倒数的来源."),

    (TAG,
     H + "习题 22 (★★★)**<br><br>求函数 $f(x)=\\mathrm{e}^{-\\vert x\\vert}\\cos x$ 的 Fourier 变换, 并由此证明 $\\int_0^\\infty\\frac{2+t^2}{4+t^4}\\cos tx\\,\\mathrm{d}t=\\frac\\pi2\\mathrm{e}^{-\\vert x\\vert}\\cos x$.",

     "- 变换取 (17八) 在 $a=1$ 的值: $\\hat{f}(\\xi)=\\frac1{1+(\\xi-1)^2}+\\frac1{1+(\\xi+1)^2}$, 通分后分子是 $2+\\xi^2$, 分母是 $\\xi^4+4$ -- 习题里的被积式正好是这个分式.<br><br>"
     "- 再用反演公式: $f(x)=\\frac1{2\\pi}\\int\\hat{f}(\\xi)\\mathrm{e}^{\\mathrm{i}\\xi x}\\,\\mathrm{d}\\xi$; $\\hat{f}$ 是偶函数, 虚部为零, 余弦部分写成 $\\int_0^\\infty$ 时补上因子 $2$, 即得所证的等式.<br><br>"
     "- 这条等式是 $\\frac{2+t^2}{4+t^4}$ 的余弦积分的闭形式; 也可反过来看作 $\\mathrm{e}^{-\\vert x\\vert}\\cos x$ 的展开, 两者的常数因子 $\\frac\\pi2$ 来自反演公式里的 $\\frac1{2\\pi}$ 与偶函数折半的 $2$."),

    (TAG,
     H + "习题 23 (★★)**<br><br>设 $\\Phi(\\xi)=\\hat{\\varphi}(\\xi)$, 求下列函数的 Fourier 逆变换:<br><br>"
     "(一) $F(\\xi)=\\Phi(\\xi)\\cos a\\xi t$, 其中 $t&gt;0$ 为参数, $a&gt;0$ 为常数;<br><br>"
     "(二) $F(\\xi)=\\Psi(\\xi)\\frac{\\sin a\\xi t}{a\\xi}$, 其中 $\\Psi(\\xi)=\\hat{\\psi}(\\xi)$, $t&gt;0$ 为参数, $a&gt;0$ 为常数.",

     "- (一) 用 $\\cos a\\xi t=\\frac12(\\mathrm{e}^{\\mathrm{i}a\\xi t}+\\mathrm{e}^{-\\mathrm{i}a\\xi t})$, 乘 $\\Phi$ 就是调制: 逆变换是 $\\frac12[\\varphi(x+at)+\\varphi(x-at)]$ -- 正是 d'Alembert 公式的位移项, 波速 $a$ 就是这里的常数.<br><br>"
     "- (二) $\\frac{\\sin a\\xi t}{a\\xi}$ 是区间 $[-at,at]$ 上高 $\\frac1{2a}$ 的矩形函数的变换, 故逆变换是 $\\psi$ 与这个矩形函数的卷积, 结果是 $\\frac1{2a}\\int_{x-at}^{x+at}\\psi(\\eta)\\,\\mathrm{d}\\eta$ -- d'Alembert 公式的速度项.<br><br>"
     "- 两小题合起来就是 $\\hat{u}(\\xi,t)=\\hat{\\varphi}\\cos a\\xi t+\\hat{\\psi}\\frac{\\sin a\\xi t}{a\\xi}$ 的逆变换, 即一维波动方程初值问题的解; 相因子 $\\cos$ 与 $\\frac{\\sin}{\\xi}$ 各自承担初位移与初速度."),

    (TAG,
     H + "习题 24 (★★★)**<br><br>考虑一维方程 $u_t-u_{xx}+xu=0$.<br><br>"
     "(一) 证明在 Fourier 变换下该方程具有形式 $\\hat{u}_t+\\mathrm{i}\\hat{u}_\\xi+\\xi^2\\hat{u}=0$;<br><br>"
     "(二) 求出该方程的通解 $\\hat{u}(\\xi,t)$;<br><br>"
     "(三) 求出该方程满足初值条件 $u(x,0)=\\varphi(x)$ 的经典解.",

     "- (一) 两个替换: $u_{xx}$ 给 $-\\xi^2\\hat{u}$, 而乘 $x$ 的项给 $\\mathrm{i}\\hat{u}_\\xi$ (因为 $\\mathcal{F}[xu]=\\mathrm{i}\\frac{\\mathrm{d}}{\\mathrm{d}\\xi}\\hat{u}$); 两项一移项就是所给形式, 方程在变换后从偏微分降成一阶.<br><br>"
     "- (二) 沿特征线解: $\\frac{\\mathrm{d}\\xi}{\\mathrm{d}t}=\\mathrm{i}$, 即 $\\xi(t)=\\xi_0+\\mathrm{i}t$; 沿这条线 $\\hat{u}$ 满足 $\\frac{\\mathrm{d}}{\\mathrm{d}t}\\hat{u}=-\\xi^2\\hat{u}$, 积分时 $\\xi$ 随时间走, 得 $\\hat{u}=\\hat{\\varphi}(\\xi-\\mathrm{i}t)\\exp(\\frac{(\\xi-\\mathrm{i}t)^3-\\xi^3}{3\\mathrm{i}})$, 就是在 $\\xi$ 平面沿虚轴平移再乘一个三次相位.<br><br>"
     "- (三) 反演要沿实轴回到 $x$ 变量; 由于 $\\hat{u}$ 带 $\\mathrm{e}^{\\mathrm{i}\\xi^3/3}$ 型的三次相位, 反演只能写成振荡积分, 不能像热方程那样化成卷积; 经典解的存在要求 $\\varphi$ 足够光滑且衰减, 保证积分可微两次."),
]