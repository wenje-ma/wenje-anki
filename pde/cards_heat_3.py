# -*- coding: utf-8 -*-
# 热方程习题集题卡 3/7: 习题 9-12 (Sturm-Liouville, 加权正交, 圆域与半圆, 矩形与半带).

TAG = "pdeq::heat"
H = "**热方程习题集 · "

CARDS = [
    (TAG,
     H + "习题 9 (★★)**<br><br>求解下列 Sturm-Liouville 特征值问题: 求出全部特征值与特征函数; 把方程写成自伴形式 $(p(x)u')'+\\lambda\\rho(x)u=0$, 指出权函数 $\\rho(x)$, 并验证特征函数系在相应权函数下的正交性.<br><br>"
     "(一) $u''+\\lambda u=0$ ($0&lt;x&lt;l$), $u(0)=u(l)$, $u'(0)=u'(l)$ (周期边界条件, 注意每个特征值对应的特征函数个数);<br><br>"
     "(二) $u''+2u'+\\lambda u=0$ ($0&lt;x&lt;1$), $u'(0)=u(1)=0$ (提示: 令 $u=\\mathrm{e}^{-x}v$ 化简方程, 注意排除 $\\lambda\\le1$ 的情形);<br><br>"
     "(三) $x^2u''+3xu'+\\lambda u=0$ ($1&lt;x&lt;e$), $u(1)=u(e)=0$ (提示: Euler 方程, 令 $x=\\mathrm{e}^t$);<br><br>"
     "(四) $x^2u''+xu'+\\lambda u=0$ ($1&lt;x&lt;e$), $u(1)=u(e)=0$.",

     "- 四条的骨架相同: 先化成自伴形式读出 $p$ 与 $\\rho$, 再把 $\\lambda$ 归到角度或对数变量上, 本征值由边界条件给出的超越方程定.<br><br>"
     "- (一) 周期边界: $\\lambda=(2n\\pi/l)^2$ 每个对应两个函数 $\\cos$ 与 $\\sin$ (二重简并), $\\lambda=0$ 只对应常数一个; $p=\\rho=1$.<br><br>"
     "- (二) $u=\\mathrm{e}^{-x}v$ 把一阶项消掉: $v''+(\\lambda-1)v=0$; $\\lambda\\le1$ 时通解不含振荡, 边界只能给零解, 故 $\\lambda&gt;1$; 边界化为 $v'(0)=v(0)$ 与 $v(1)=0$, 本征值由 $\\tan\\mu=-\\mu$ ($\\lambda=1+\\mu^2$) 定, 为超越方程; 自伴形式乘 $\\mathrm{e}^{2x}$ 得 $(\\mathrm{e}^{2x}u')'+\\lambda\\mathrm{e}^{2x}u=0$, 即 $p=\\rho=\\mathrm{e}^{2x}$.<br><br>"
     "- (三) Euler 型, 令 $x=\\mathrm{e}^t$ 或试 $x^\\alpha$: $\\alpha^2+2\\alpha+\\lambda=0$, $\\lambda&lt;1$ 时振荡, $\\lambda=1-n^2\\pi^2$; 自伴形式 $(x^3u')'+\\lambda xu=0$, $p=x^3$, $\\rho=x$.<br><br>"
     "- (四) 同法试 $x^\\alpha$ 得 $\\alpha^2+\\lambda=0$, $u=\\cos(\\sqrt\\lambda\\ln x)$ 型, $\\lambda=n^2\\pi^2$; 自伴形式 $(xu')'+\\frac{\\lambda}{x}u=0$, $p=x$, $\\rho=\\frac1x$ -- 两小题的权函数一个乘 $x$ 一个除 $x$, 正对应 $x^3$ 与 $x$ 的差别."),

    (TAG,
     H + "习题 10 (★★)**<br><br>"
     "(一) 设 $k\\in C^1[0,l]$, $\\rho\\in C[0,l]$, 且 $k(x)\\ge k_0&gt;0$, $\\rho(x)\\ge\\rho_0&gt;0$. 对特征值问题 $(k(x)y')'+\\lambda\\rho(x)y=0$ ($0&lt;x&lt;l$), $y(0)=y(l)=0$, 证明: (1) 其特征值都是正数; (2) 对应于不同特征值的特征函数带权函数 $\\rho(x)$ 正交;<br><br>"
     "(二) 对习题 9 (三)(四) 中求出的特征函数系, 直接验证上述加权正交性, 即计算 $\\int_1^e xu_m(x)u_n(x)\\,\\mathrm{d}x$ 与 $\\int_1^e\\frac1xu_m(x)u_n(x)\\,\\mathrm{d}x$ ($m\\ne n$).",

     "- (一)(1) 方程乘 $y$ 在 $[0,l]$ 上积分并分部积分: $\\lambda\\int\\rho y^2=\\int k y'^2-[k y y']_0^l$, 边界项为零, 右端非负; 若 $\\lambda=0$ 则 $y'\\equiv0$ 与 $y(0)=0$ 矛盾, 故全是正数 -- 正性只用了 $k&gt;0$ 与 Dirichlet 边界.<br><br>"
     "- (一)(2) 两个特征函数各乘对方的方程相减再积分, 得 $(\\lambda_m-\\lambda_n)\\int\\rho y_my_n=[k(y_m'y_n-y_my_n')]_0^l=0$; 边界项消失是自伴形式的用处, 于是不同特征值必带权正交.<br><br>"
     "- (二) 验证是直接算: (三) 的 $u_n=x^{-1}\\sin(n\\pi\\ln x)$, 把 $x$ 或 $\\frac1x$ 乘进去后正好凑成 $\\sin$ 的正交 (变量换成 $t=\\ln x$, 区间 $[0,1]$); (四) 的 $u_n=\\sin(n\\pi\\ln x)$ 同法; 两种权函数对应的正是 $p=x^3$ 与 $p=x$ 各自的自伴写法."),

    (TAG,
     H + "习题 11 (★★)**<br><br>用分离变量法求解下列圆域与半圆上的边值问题, 写出级数形式解并确定全部系数:<br><br>"
     "(一) $\\Delta u=0$ ($x^2+y^2&lt;a^2$), $u\\vert_{x^2+y^2=a^2}=\\theta(\\pi-\\theta)$, $0\\le\\theta&lt;2\\pi$;<br><br>"
     "(二) 半径为 $a$ 的半圆形薄板, 表面绝热, 圆周边界上保持温度 $u(a,\\theta)=T\\theta(\\pi-\\theta)$ ($0\\le\\theta\\le\\pi$), 直径边界上温度为零, 求薄板稳定状态的温度分布 $u(r,\\theta)$;<br><br>"
     "(三) $-\\Delta u=xy$ ($x^2+y^2&lt;a^2$), $u\\vert_{x^2+y^2=a^2}=0$ (提示: 先求形如 $w=\\alpha x^3y+\\beta xy^3$ 的特解把方程齐次化, 再解所得的圆域第一边值问题, 本题解可表为 $x,y$ 的闭形式).",

     "- (一) 圆域全周: 解是 $\\frac{a_0}2+\\sum(\\frac ra)^n(a_n\\cos n\\theta+b_n\\sin n\\theta)$, 系数取 $\\theta(\\pi-\\theta)$ 在 $[0,2\\pi)$ 上的 Fourier 系数; 该函数在 $\\theta=0$ 与 $2\\pi$ 处有跳跃, 边界值按左右极限的平均理解, $b_n$ 不为零是函数不对称的表现.<br><br>"
     "- (二) 直径上为零把角度系换成正弦, 级数是 $\\sum c_n(\\frac ra)^n\\sin n\\theta$, $c_n=\\frac2\\pi\\int_0^\\pi T\\theta(\\pi-\\theta)\\sin n\\theta\\,\\mathrm{d}\\theta$; 半圆的解不需要满足全周的周期性, 故只有 $\\sin$, 且 $\\theta(\\pi-\\theta)$ 关于 $\\frac\\pi2$ 对称, 偶数项为零.<br><br>"
     "- (三) 先凑特解: $\\Delta(x^3y)=\\Delta(xy^3)=6xy$, 故 $\\Delta w=6(\\alpha+\\beta)xy$, 取 $\\alpha+\\beta=-\\frac16$ 使 $\\Delta w=-xy$; 于是 $v=u-w$ 调和, 边界取 $-w\\vert_{\\partial}=-a^4(\\alpha\\cos^3\\theta\\sin\\theta+\\beta\\cos\\theta\\sin^3\\theta)$, 用三倍角化成 $\\sin2\\theta$ 与 $\\sin4\\theta$ 两项, 逐项配 $(\\frac ra)^n\\sin n\\theta$ 即得闭形式."),

    (TAG,
     H + "习题 12 (★★)**<br><br>用分离变量法求解下列矩形与半带状区域上的边值问题:<br><br>"
     "(一) $u_{xx}+u_{yy}=k\\cos x\\cos y$ ($0&lt;x&lt;\\pi$, $0&lt;y&lt;\\pi$), $u_x(0,y)=u_x(\\pi,y)=0$, $u_y(x,0)=u_y(x,\\pi)=0$, 其中 $k$ 是常数, 并说明解是否唯一;<br><br>"
     "(二) $u_{xx}+u_{yy}=0$ ($0&lt;x&lt;a$, $0&lt;y&lt;b$), $u(0,y)=0$, $u(a,y)=\\frac ab y(b-y)$, $u(x,0)=u(x,b)=0$;<br><br>"
     "(三) $u_{xx}+u_{yy}=-2$ ($0&lt;x&lt;1$, $0&lt;y&lt;1$), $u(0,y)=u(1,y)=y(1-y)$, $u(x,0)=u(x,1)=x(1-x)$;<br><br>"
     "(四) $u_{xx}+u_{yy}=0$ ($0&lt;x&lt;\\pi$, $y&gt;0$), $u(0,y)=u(\\pi,y)=0$, $u(x,0)=\\sin2x$, $\\lim_{y\\to+\\infty}u(x,y)=0$.",

     "- (一) 四条边全是 Neumann, 先看相容条件 $\\int\\int k\\cos x\\cos y=0$: 在 $[0,\\pi]$ 上 $\\cos$ 的积分为零, 条件成立, 故解存在且差一任意常数; 展开式里 $\\cos x\\cos y$ 恰是本征函数 $X_1Y_1$ ($\\lambda=2$), 代入即得系数, 其余项为零.<br><br>"
     "- (二) $y=0$ 与 $y=b$ 上为零, 故 $Y=\\sin\\frac{n\\pi y}b$; 径向变成 $X''-(\\frac{n\\pi}b)^2X=0$, 配 $X(0)=0$ 取 $\\sinh\\frac{n\\pi x}b$, 系数由 $\\frac ab y(b-y)$ 的正弦展开定; 注意 $X$ 用双曲正弦而不用正弦, 因为 $y$ 方向已吃掉振荡.<br><br>"
     "- (三) 四条边给的是同一种抛物线型数据, 先取 $w=x(1-x)+y(1-y)$ 把四条边的数据配平, 但 $\\Delta w=-4$, 与 $-2$ 差一个常数; 剩下的 $v=u-w$ 解常源项 $\\Delta v=2$ 的零边界问题, 系数是常数在二重正弦系下的展开, 分母带 $m^2+n^2$.<br><br>"
     "- (四) 半带: $x$ 方向给 $\\sin nx$, $Y$ 满足 $Y''-n^2Y=0$, 由 $y\\to\\infty$ 有界去掉 $\\mathrm{e}^{ny}$, 只留 $\\mathrm{e}^{-ny}$; $u(x,0)=\\sin2x$ 只喂 $n=2$, 解只有一项."),
]