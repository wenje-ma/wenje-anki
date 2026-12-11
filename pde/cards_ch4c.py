# -*- coding: utf-8 -*-
# 第 4 章 12-11 版讲义新增内容的卡面: 推迟势, 二维 Poisson 公式, 区域与特征锥,
# Huygens 原理与弥散, 能量估计. 与现有 pde::4 的 12 张同一套口径.
# 三元组 (tag, 正面, 背面); 公式一律单反斜杠.

CARDS = [
    ("pde::4",
     r"- 三维非齐次初值问题为什么写成球面积分的叠加?<br><br>"
     r"- 换元 $r=a(t-\tau)$ 之后 $\frac1{|y-x|}$ 从哪来?<br><br>"
     r"- 为什么叫推迟势?",

     r"- 由 Duhamel 原理, $f(y,\tau)$ 是 $\tau$ 时刻的瞬时初速度, Kirchhoff 的初速度项把每份冲量摊在半径 $a(t-\tau)$ 的球面上, 对 $\tau$ 叠加得 $\int_0^t\frac1{4\pi{}a^2(t-\tau)}\int_{\partial{}B_{a(t-\tau)}(x)}f(y,\tau)\,\mathrm{d}S_y\,\mathrm{d}\tau$.<br><br>"
     r"- 换元 $r=a(t-\tau)$: $\mathrm{d}\tau=-\frac{\mathrm{d}r}a$, 前因子 $\frac1{4\pi{}a^2(t-\tau)}=\frac1{4\pi{}ar}$, 两者相乘正好留下 $\frac1{|y-x|}$, 球面元与 $\mathrm{d}r$ 并成体积元, 于是 $u=\frac1{4\pi{}a^2}\int_{B_{at}(x)}\frac{f(y,t-|y-x|/a)}{|y-x|}\,\mathrm{d}y$.<br><br>"
     r"- 体积分里 $f$ 取的是 $\frac{|y-x|}a$ 之前的源值, 滞后量正是信号走完这段距离的时间, 故称推迟势 (retarded potential); 源的影响沿特征锥面由外向内传, 与前后阵面是同一件事."),

    ("pde::4",
     r"- 二维初值问题为什么能靠三维 Kirchhoff 公式求解?<br><br>"
     r"- 二维 Poisson 公式为什么积到圆盘 $B_{at}(x)$ 上, 权重 $\frac1{\sqrt{(at)^2-|y-x|^2}}$ 从哪来?<br><br>"
     r"- 积分域从球面换成圆盘, 在解的行为上留下什么?",

     r"- 把二维初值抬成与 $x_3$ 无关的三维初值: $\tilde\varphi(\tilde{x})=\varphi(x)$, $\tilde\psi(\tilde{x})=\psi(x)$; 三维解唯一, 与 $x_3$ 无关的那一份在 $x_3=0$ 上的限制就是二维解, 这一手法称降维法.<br><br>"
     r"- 球面 $\partial{}B_{at}(\tilde{x})$ 投影到 $x_1x_2$ 平面是圆盘, 上下两片重合, 面元满足 $\frac{\sqrt{(at)^2-y_1^2-y_2^2}}{at}\,\mathrm{d}\tilde{S}=\mathrm{d}y_1\mathrm{d}y_2$, 故 $\int_{\partial{}B_{at}}\psi\,\mathrm{d}\tilde{S}=2at\int_{B_{at}(x)}\frac{\psi(y)}{\sqrt{(at)^2-|y-x|^2}}\,\mathrm{d}y$; 分母小的地方是球面被斜着切的地方, 一片球面压成一条细带, 权重在边界发散而可积.<br><br>"
     r"- 结果是 $u=\frac1{2\pi{}at}\int_{B_{at}(x)}\frac{\varphi(y)+(y-x)\cdot\nabla\varphi(y)+t\psi(y)}{\sqrt{(at)^2-|y-x|^2}}\,\mathrm{d}y$; 圆盘只增不减, 于是留下尾波, 三维读球面, 掠过即过."),

    ("pde::4",
     r"- 二维与三维的依赖区域各是什么? 决定区域与影响区域怎么读出来?<br><br>"
     r"- 为什么二维的波称柱面波? 三维的特征锥面方程是什么?",

     r"- 二维: $u(x_0,t_0)$ 只读闭圆盘 $B_{at_0}(x_0)$; 三维: 只读球面 $\partial{}B_{at_0}(x_0)$, 球内其余点的数据不参与.<br><br>"
     r"- 后向特征锥 $K=\{(x,t):|x-x_0|\le{}a(t_0-t),\ 0\le{}t\le{}t_0\}$ 是初值圆盘 (球) 的决定区域, 前向特征锥 $\hat{K}=\{(x,t):|x-x_0|\le{}at,\ t\ge{}0\}$ 是 $x_0$ 的影响区域; 边界 $|x-x_0|=a(t_0-t)$ 称特征锥面, 截面锥角满足 $\tan\theta=a$.<br><br>"
     r"- 二维依赖一整块面积, 扰动沿柱面推进, 故称柱面波 (cylindrical wave); 三维依赖一层球面, 故是球面波. 两者的差别只在积分域, 降维法把这个差别算成了具体公式."),

    ("pde::4",
     r"- 初始扰动限于有界 $\Omega$ 时, 三维解在扰动到达之前, 掠过的那一段, 掠过之后各是什么?<br><br>"
     r"- 二维为什么只有前阵面没有后阵面?",

     r"- 三维: 三段依次为零, 受扰, 归零; 前阵面 $t=\frac{d}a$ 与后阵面 $t=\frac{D}a$ 都清晰, 扰动过境即过, 这是 Huygens 原理, 也称无后效.<br><br>"
     r"- 二维: $t<\frac{d}a$ 时为零, 此后一直受扰, 拖尾不散, 只有前阵面; 这一现象称波的弥散 (dispersion), 水面波即此类.<br><br>"
     r"- 根在积分域: 三维读球面, 球面掠过即过; 二维读圆盘, 圆盘只增不减, 一次进门的扰动留在盘内."),

    ("pde::4",
     r"- 能量为什么取 $\int(u_t^2+a^2|\nabla{}u|^2)$ 而不是只取动能?<br><br>"
     r"- 乘 $2u_t$ 之后边界项为什么消失?<br><br>"
     r"- 估计里的 $\mathrm{e}^t$ 从哪来? 为什么说它不是最优的?",

     r"- 乘 $2u_t$ 再分部积分, $2\int{}u_t(-a^2\Delta{}u)$ 给出 $\frac{\mathrm{d}}{\mathrm{d}t}\int{}a^2|\nabla{}u|^2$, 动能与形变能必须一起算才凑得成全导数.<br><br>"
     r"- 边界项含 $u_t\frac{\partial{}u}{\partial\nu}$, 而 $u\vert_{\partial\Omega}=0$ 给 $u_t\vert_{\partial\Omega}=0$; 右端 $2\int{}u_tf\le\int(u_t^2+f^2)\le{}E(t)+\int{}f^2$.<br><br>"
     r"- Gronwall 把 $E'\le{}E+g$ 解成 $E(t)\le{}E(0)\mathrm{e}^t+\int_0^t\int_\Omega\mathrm{e}^{t-s}|f(x,s)|^2\,\mathrm{d}x\,\mathrm{d}s$; $\mathrm{e}^t$ 是对任意 $t$ 都成立的粗界, 而 $f\equiv{}0$ 时实为守恒 $E(t)=E(0)$, 故该估计不是最优, 可以改进."),

    ("pde::4",
     r"- $E_0(t)=\int|u|^2$ 为什么也要估? 它满足什么不等式?<br><br>"
     r"- 由两条能量不等式怎么读出唯一性与稳定性?",

     r"- $E_0'=2\int{}uu_t\le\int(u^2+u_t^2)\le{}E_0+E$, 代 $E(s)$ 并交换积分次序得 $E_0(t)\le(E_0(0)+tE(0))\mathrm{e}^t+\int_0^t\int_\Omega(t-\tau)\mathrm{e}^{t-\tau}|f(x,\tau)|^2\,\mathrm{d}x\,\mathrm{d}\tau$; 两条不等式统称能量不等式 (energy inequality).<br><br>"
     r"- 唯一性: 两个解之差 $w$ 解齐次方程且初值为零, $f\equiv{}0$ 与 $E(0)=0$ 给 $E(t)\equiv{}0$, 故 $w\equiv{}0$.<br><br>"
     r"- 稳定性: 把 $f$ 与初值的 $L^2$ 模代进右端, 得解对这些数据的连续依赖; 存在性之外的用处全在这一条上."),

    ("pde::4",
     r"- Kirchhoff 公式要 $\varphi\in{}C^3$, $\psi\in{}C^2$, 两阶之差从哪来?<br><br>"
     r"- 紧支的初值为什么给出 $|u|\le{}Ct^{-1}$?",

     r"- 公式对 $\varphi$ 求过一次方向导数, 外面再套一次 $\partial_t$, $\varphi$ 共降三阶; $\psi$ 只在球面上积分, 外面只除 $at$, 降两阶.<br><br>"
     r"- 紧支使球面积分 $F(at)=\int_{\partial{}B_{at}(x)}\varphi\,\mathrm{d}S$ 只有 $O(1)$: 半径涨大后球面只掠过支撑的一小段; 公式里除以 $at$, 对 $t$ 求导时 $F'$ 仍是 $O(1)$, 与 $\frac1t$ 相乘后同阶, 故按 $t^{-1}$ 收.<br><br>"
     r"- 与 Huygens 原理合看: 紧支数据使扰动在 $t>\frac{D}a$ 之后完全过去, 这个界管的是掠过的那一段."),
]