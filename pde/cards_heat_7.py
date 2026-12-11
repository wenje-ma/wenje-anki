# -*- coding: utf-8 -*-
# 热方程习题集题卡 7: 习题 33-40 (半无界延拓, 误差积分, R^n 上的 -Δu+u=f, Cauchy 问题).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 33 (★★★)**<br><br>求解热传导方程的混合问题 $\\frac{\\partial u}{\\partial t}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ ($x&gt;0$, $t&gt;0$), $\\frac{\\partial u}{\\partial x}(0,t)-\\sigma u(0,t)=0$ ($t\\ge0$), $u(x,0)=\\varphi(x)$ ($x\\ge0$), 其中 $\\sigma&gt;0$ 为常数 (提示: 延拓函数 $\\varphi(x)$ 使 $\\varphi'(x)-\\sigma\\varphi(x)$ 成轴上的奇函数, 为此, 当 $x&lt;0$ 时令 $\\varphi(x)=\\varphi(-x)-2\\sigma\\mathrm{e}^{\\sigma x}\\int_0^{-x}\\mathrm{e}^{\\sigma\\eta}\\varphi(\\eta)\\,\\mathrm{d}\\eta$, 代入 Poisson 公式即得所要的解).",

     "- 半无界加 Robin 边界是三种延拓里最难的一种: 边界条件里 $u_x$ 与 $u$ 同时出现, 单纯的奇延拓或偶延拓都只能消掉其中一项.<br><br>"
     "- 提示的做法是让组合 $\\varphi'-\\sigma\\varphi$ 成为奇函数: 这样延拓后的解在 $x=0$ 处 $u_x-\\sigma u$ 自动为零, 边界条件不需再修正, 直接套 Poisson 公式即可.<br><br>"
     "- 该延拓公式的来路: 把奇对称的要求 $\\varphi'(-x)-\\sigma\\varphi(-x)=-(\\varphi'(x)-\\sigma\\varphi(x))$ 当成一阶方程解出来, 积分因子 $\\mathrm{e}^{-\\sigma x}$ 给出提示里那一项; $\\sigma\\to0$ 时退化为偶延拓 (Neumann), 与习题 3 的处理一致."),

    (TAG,
     H + "习题 34 (★★)**<br><br>利用误差积分 $\\Phi(z)=\\frac2{\\sqrt\\pi}\\int_0^z\\mathrm{e}^{-\\xi^2}\\,\\mathrm{d}\\xi$ 给出下列混合问题的解:<br><br>"
     "(一) $\\frac{\\partial^2u}{\\partial t^2}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x\\ge0$), $u(0,t)=A$ ($t\\ge0$);<br><br>"
     "(二) $\\frac{\\partial^2u}{\\partial t^2}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x\\ge0$), $\\frac{\\partial u}{\\partial x}(0,t)=A$ ($t\\ge0$);<br><br>"
     "(三) $\\frac{\\partial^2u}{\\partial t^2}-a^2\\frac{\\partial^2u}{\\partial x^2}+b^2\\mathrm{e}^{-kx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x\\ge0$), $u(0,t)=A$ ($t\\ge0$), 其中 $b,A$ 及 $k&gt;0$ 为常数.",

     "- 先记一处: 方程印成 $u_{tt}-a^2u_{xx}=0$, 但要求用误差积分作答, 而误差积分只出现在热方程里 -- 波动方程的半无界问题答案是 $A\\cdot H(t-x/a)$, 与 $\\Phi$ 无关. 按 $u_t-a^2u_{xx}=0$ 理解才与要求自洽, 也与习题 35 的同类问题接得上.<br><br>"
     "- 按热方程读: (一) 得 $A[1-\\Phi(\\frac x{2a\\sqrt t})]$, 边界值沿热核向内扩散; (二) 的通量边界把边界值换成 $2A\\sqrt{t/\\pi}$ 型的累积量, 解里多一个 $\\sqrt t$ 因子.<br><br>"
     "- (三) 的源项 $b^2\\mathrm{e}^{-kx}$ 与 $x$ 有关, 先找同形状特解 $w=C\\mathrm{e}^{-kx}$ (代入定 $C$, 与 $a,k$ 有关), 剩下齐次问题按 (一) 处理; 源的空间形状决定特解, 时间上仍是阶跃响应."),

    (TAG,
     H + "习题 35 (★★)**<br><br>利用函数 $\\Phi(z)=\\frac2{\\sqrt\\pi}\\int_0^z\\mathrm{e}^{-\\xi^2}\\,\\mathrm{d}\\xi$ 求解以下半无界问题:<br><br>"
     "(一) $u_t-a^2u_{xx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x\\ge0$), $u(0,t)=U_0$ ($t&gt;0$);<br><br>"
     "(二) $u_t-a^2u_{xx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=U_0$ ($0\\le x\\le1$), $u(x,0)=0$ ($x&gt;1$), $\\frac{\\partial u}{\\partial x}(0,t)=0$ ($t&gt;0$);<br><br>"
     "(三) $u_t-a^2u_{xx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=U_0$ ($x\\ge0$), $(-\\frac{\\partial u}{\\partial x}+hu)\\vert_{x=0}=0$ ($t&gt;0$);<br><br>"
     "(四) $u_t-a^2u_{xx}=0$ ($x&gt;0$, $t&gt;0$), $u(x,0)=0$ ($x\\ge0$), $-\\frac{\\partial u}{\\partial x}(0,t)=q$ ($t&gt;0$).<br><br>"
     "各小题中 $U_0,q,h$ 都是常数, 且 $h&gt;0$.",

     "- (一) 最干净的一个: 全直线上的阶跃初值与这里的零初值加常值边界是同一件事, 解为 $U_0[1-\\Phi(\\frac x{2a\\sqrt t})]$, 前沿按 $\\sqrt t$ 向内推进, 没有有限传播速度 -- 与波动方程的第一处硬差别.<br><br>"
     "- (二) 零通量边界用偶延拓: 把 $[0,1]$ 上的方波镜像到 $x&lt;0$, 解是两个阶跃解之差, 系数 $\\frac{U_0}2$; 延拓保住了 $x=0$ 处的对称性.<br><br>"
     "- (三) 初值常数 $U_0$ 不满足 Robin 条件 ($-u_x+hu=hU_0\\ne0$), 解要从 $U_0$ 出发向边界调整; 延拓用奇偶混合型, 结果是一个 $\\Phi$ 与一个指数型修正项的差.<br><br>"
     "- (四) 通量边界: 把 $-u_x(0,t)=q$ 看成边界上恒定注入, 解是 $2q\\sqrt{\\frac{a^2t}{\\pi}}\\mathrm{e}^{-\\frac{x^2}{4a^2t}}-qx[1-\\Phi(\\frac x{2a\\sqrt t})]$, 对 $x$ 求导可验边界与初值."),

    (TAG,
     H + "习题 36 (★★★)**<br><br>设 $n\\ge3$, 利用 Fourier 变换求解偏微分方程 $-\\Delta u+u=f$, $x\\in\\mathbb{R}^n$.",

     "- 变换把微分算子变成乘子: $\\Delta\\mapsto-\\vert\\xi\\vert^2$, 故 $\\hat{u}=\\frac{\\hat{f}}{1+\\vert\\xi\\vert^2}$, 解是 $f$ 与 $G$ 的卷积, $G$ 的变换是 $\\frac1{1+\\vert\\xi\\vert^2}$.<br><br>"
     "- $G$ 是 Yukawa 位势 (筛除的 Poisson 核), $n=3$ 时是 $\\frac{\\mathrm{e}^{-\\vert x\\vert}}{4\\pi\\vert x\\vert}$; 它比 Newton 位势多一个指数衰减, 来自方程里的 $+u$ 项 -- 相当于给场一个质量.<br><br>"
     "- 要求 $n\\ge3$ 是因为低维时 $G$ 在原点附近的对数奇性使卷积在 $L^2$ 上不再处处可定义; 高维时 $G\\in L^1$, 卷积直接可用.<br><br>"
     "- 与热方程的联系: $G$ 也是热半群 $\\mathrm{e}^{t(\\Delta-1)}$ 对 $t$ 的 Laplace 变换, 故 $u$ 可写成 $\\int_0^\\infty\\mathrm{e}^{-t}\\mathrm{e}^{t\\Delta}f\\,\\mathrm{d}t$."),

    (TAG,
     H + "习题 37 (★★)**<br><br>求解热传导方程 $u_t-a^2u_{xx}=0$ 分别满足下列初始条件的 Cauchy 问题的解:<br><br>"
     "(一) $u(x,0)=\\sin x$; (二) $u(x,0)=\\cos x$; (三) $u(x,0)=x^2+1$; (四) $u(x,0)=x+x^2$.",

     "- 四条都不必卷积: 初值要么是单一频率, 要么是多项式, 直接配解更省.<br><br>"
     "- (一)(二) 正弦与余弦是热算子的本征函数 (全直线上没有边界条件), 各乘 $\\mathrm{e}^{-a^2t}$, 频率 $1$ 给出衰减率 $a^2$; 形状不变, 幅度按指数掉.<br><br>"
     "- (三)(四) 多项式在热算子下次数不变: $u_{xx}$ 把二次式降成常数, 时间方向补一次项, 结果仍是二次式加 $2a^2t$ 型时间项, 系数按 $x^2$ 的首项定.<br><br>"
     "- 要点: 这两类初值走热核卷积当然能算, 但要绕到 Gauss 矩上; 能配解就不积."),

    (TAG,
     H + "习题 38 (★★)**<br><br>利用误差积分 $\\Phi(z)=\\frac2{\\sqrt\\pi}\\int_0^z\\mathrm{e}^{-\\xi^2}\\,\\mathrm{d}\\xi$ 求解热传导方程分别满足下列初始条件的 Cauchy 问题的解:<br><br>"
     "(一) $u(x,0)=1$ ($x&gt;0$), $u(x,0)=0$ ($x&lt;0$);<br><br>"
     "(二) $u(x,0)=A$ ($x\\in(-l,l)$), $u(x,0)=0$ ($x\\notin(-l,l)$);<br><br>"
     "(三) $u(x,0)=A\\mathrm{e}^{-\\alpha x}$ ($x&gt;0$), $u(x,0)=0$ ($x&lt;0$), 其中 $A,\\alpha$ 为常数且 $\\alpha&gt;0$.",

     "- (一) 阶跃: 由热核的对称性直接得 $\\frac12[1+\\Phi(\\frac x{2a\\sqrt t})]$, 跳变处恒取两端值的平均.<br><br>"
     "- (二) 方波是两个阶跃之差, 由线性性得 $\\frac A2[\\Phi(\\frac{x+l}{2a\\sqrt t})-\\Phi(\\frac{x-l}{2a\\sqrt t})]$; 两侧前沿各按 $\\sqrt t$ 张开, 时间越长越扁平.<br><br>"
     "- (三) 单侧指数: 积分配方后把 $\\mathrm{e}^{a^2\\alpha^2t-\\alpha x}$ 提到外面, 剩下的是带漂移的误差积分 $\\Phi(\\frac x{2a\\sqrt t}-a\\alpha\\sqrt t)$; 指数因子表示高频分量先衰减完, 长波留下 -- 这是热方程对空间频率的选择性, 也是它唯一真正平滑的地方."),

    (TAG,
     H + "习题 39 (★★★)**<br><br>设 $u(x,t;h)$ 是初值问题 $\\frac{\\partial u}{\\partial t}-a^2\\frac{\\partial^2u}{\\partial x^2}=0$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=\\frac1h$ ($\\vert x\\vert\\le h$), $u(x,0)=0$ ($\\vert x\\vert&gt;h$) 由 Poisson 公式给出的形式解 ($h&gt;0$ 为参数). 证明: 对任意 $x\\in\\mathbb{R}$, $t&gt;0$, 有 $\\lim_{h\\to0^+}u(x,t;h)=\\frac1{a\\sqrt{\\pi t}}\\mathrm{e}^{-\\frac{x^2}{4a^2t}}$.",

     "- 初值是把单位质量摊在 $[-h,h]$ 上, 总面积恒为 $2$ (高 $\\frac1h$); Poisson 公式的积分在这一族初值下趋于热核本身: $h\\to0$ 就是把初始质量集中到一点.<br><br>"
     "- 技术上用积分中值 (或对核作 Taylor 展开): 核在 $[-h,h]$ 上连续, 积分 $\\approx$ 核在 $0$ 处的值乘区间长 $2h$, 再乘外面的 $\\frac1{2a\\sqrt{\\pi t}}$ 与初始高 $\\frac1h$, $h$ 正好消掉, 剩的就是基本解.<br><br>"
     "- 结论即 $\\int\\delta(x)G(x-y,t)\\,\\mathrm{d}y=G(x,t)$: 基本解就是初值为 $\\delta$ 的热核, Poisson 公式与 $\\delta$ 函数的口径在这里接上, 也说明热核是热半群的积分核."),

    (TAG,
     H + "习题 40 (★★)**<br><br>求解初值问题 $\\frac{\\partial u}{\\partial t}=a^2\\frac{\\partial^2u}{\\partial x^2}+2tu+f(x,t)$ ($x\\in\\mathbb{R}$, $t&gt;0$), $u(x,0)=0$ ($x\\in\\mathbb{R}$) (提示: 作变换 $w=\\mathrm{e}^{-t^2}u$).",

     "- 变换把 $2tu$ 吸收掉: $w_t=\\mathrm{e}^{-t^2}(u_t-2tu)=a^2w_{xx}+\\mathrm{e}^{-t^2}f$, 初值仍为零, 于是变成普通的非齐次热方程, 源项多一个 $\\mathrm{e}^{-t^2}$ 的权.<br><br>"
     "- 再用 Duhamel: $w=\\int_0^t\\int\\mathrm{e}^{-s^2}f(y,s)G(x-y,t-s)\\,\\mathrm{d}y\\,\\mathrm{d}s$, $G$ 是热核; 最后乘回 $\\mathrm{e}^{t^2}$ 即得 $u$.<br><br>"
     "- 与习题 26 对照: 那里系数是 $t$ 但方程齐次, 直接解出指数因子; 这里多一个强迫项, 必须先剥掉指数因子才能用 Duhamel -- 次序不能颠倒."),
]