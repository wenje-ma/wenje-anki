# -*- coding: utf-8 -*-
# 第 9-10 章知识点卡: 正反面都按小问编号
CARDS = [
(1796736848362,
r"""(1) 默写测地线方程, 说明为什么它等价于"切向量沿自身平行".<br><br>(2) 为什么要额外补一句关于 $|c'|$ 的说明?<br><br>(3) 证明单位球面的测地线恰为大圆, 两步各靠什么?""",
r"""(1) 方程是 $(u^\beta)''+\Gamma^\beta{}_{\alpha\varepsilon}(u)(u^\alpha)'(u^\varepsilon)'=0$, 二阶拟线性, 最高阶系数为 $1$, 由 ODE 存在唯一性得局部解并可延拓. 等价性: $|c'|=1$ 时 $\lang{}D_{c'}c',c'\rang=\frac12\frac{d}{ds}|c'|^2=0$, 切平面二维故 $D_{c'}c'$ 只能沿 $n$, 于是 $k_g=0$ 等价于 $D_{c'}c'=0$.<br><br>(2) ODE 只给解, 不给弧长参数; 须另由 $\frac{d}{ds}\lang{}c',c'\rang=0$ 说明 $|c'|$ 由初值定为 $1$, 否则结论里会混进参数化的自由度.<br><br>(3) 设大圆在平面 $\Pi=\{\lang{}x,a\rang=0\}$ 内. 第一步由 $|c|=1$ 得 $\lang{}c',c\rang=0$, 由 $|c'|=1$ 得 $\lang{}c'',c'\rang=0$, 于是 $c''$ 落在 $\Pi$ 内且垂直于 $c'$, 故 $c''\parallel{}c$; 再由 $\lang{}c'',c\rang=-1$ 得 $c''=-c$, 主法向与球面法向 $n=c$ 平行, 故 $k_g=0$. 第二步反过来: 过 $P$ 的单位向量 $v$ 与 $P$ 张成过原点的平面, 取该大圆以同初值参数化, 由测地线唯一性二者相同, 故没有别的测地线."""),

(1796736848366,
r"""(1) Poincaré 圆盘 $I=\dfrac{du^2+dv^2}{(1-\rho^2)^2}$ 上, 判断"正交网下 $u^2$ 为常数是测地线"的判据是什么?<br><br>(2) 直径为什么是测地线?<br><br>(3) 与 $\partial{}D$ 正交的圆为什么也是测地线? 关键恒等式是什么?""",
r"""(1) 判据: $g_{12}=0$ 时, 坐标曲线 $u^2\equiv$ 常数为测地线, 等价于 $\partial_2g_{11}=0$. 代入测地线方程, 两式分别化为 $\Gamma^2{}_{11}=-\frac{\partial_2g_{11}}{2g_{22}}=0$ 与 $\Gamma^1{}_{11}$ 自动满足.<br><br>(2) 极坐标下 $I=\Lambda^2(d\rho^2+\rho^2d\theta^2)$, $g_{\rho\rho}=\Lambda^2$ 与 $\theta$ 无关, 由 (1) 的判据, $\theta\equiv$ 常数的曲线即直径为测地线.<br><br>(3) 取圆心为极点, 圆写作 $(u,v)=(a,0)+r(\cos\varphi,\sin\varphi)$, 正交条件给 $a^2=R^2+1$; 待验证的是 $\partial_r(\Lambda^2r^2)=2\Lambda{}r(r\partial_r\Lambda+\Lambda)=0$ 在 $r=R$ 成立. 关键恒等式来自 $r=R$ 上 $1-\rho^2=-2R(R+a\cos\varphi)$, 故 $\Lambda=\dfrac{-1}{2R(R+a\cos\varphi)}$, 代入即得 $R\partial_r\Lambda+\Lambda=0$."""),

(1796736848369,
r"""(1) 测地平行坐标系的第一基本形式是什么, $F\equiv0$ 的两步证明各用什么?<br><br>(2) 指数映射怎么定义, 为什么 $D\exp_P|_0=\mathrm{Id}$?<br><br>(3) 法坐标系下为什么 $\Gamma^\alpha{}_{\beta\gamma}(P)=0$, 又为什么推出 $\partial_\gamma{}g_{\alpha\beta}(P)=0$?""",
r"""(1) $I=ds^2+G(s,t)dt^2$, 且 $G(0,t)=1$ ($s$ 是测地线 $c_t$ 的弧长, 故 $E=1$). 证 $F=0$: 先算 $\partial_sF=\lang{}r_{ss},r_t\rang+\lang{}r_s,r_{st}\rang$, 第一项因 $s$ 线是测地线而有 $r_{ss}\parallel{}n$, 而 $r_t\perp{}n$; 第二项由 $\partial_t\lang{}r_s,r_s\rang=0$ 为零; 故 $F$ 与 $s$ 无关, 等于 $F(0,t)=0$.<br><br>(2) $\exp_P(w)=\gamma\big(\frac{w}{|w|},|w|\big)$, $\exp_P(0)=P$: 方向映成从 $P$ 出发的测地线, 模长映成弧长. 又 $\exp_P(\varepsilon{}w)=\gamma\big(\frac{w}{|w|},\varepsilon|w|\big)$, 对 $\varepsilon$ 求导并用测地射线在 $s=0$ 的切向是初始方向, 得 $|w|\cdot\frac{w}{|w|}=w$, 故 $D\exp_P|_0=\mathrm{Id}$, 由反函数定理得到法坐标.<br><br>(3) 法坐标下过 $P$ 的测地线就是过原点的直线, 二阶导为零; 代入测地线方程并对 $\rho\to0$ 取极限得 $\Gamma^\alpha{}_{\beta\gamma}(P)v^\beta{}v^\gamma=0$ 对一切单位 $v$ 成立; 二次型在单位圆上恒零, 系数全零, 结合 $\Gamma$ 的对称性得 $\Gamma(P)=0$. 再由 $\Gamma$ 的公式, $\Gamma(P)=0$ 且 $g^{\alpha\varepsilon}(P)$ 可逆, 得 $\partial_\beta{}g_{\gamma\varepsilon}+\partial_\gamma{}g_{\beta\varepsilon}-\partial_\varepsilon{}g_{\beta\gamma}=0$; 指标轮换后三式相消, 得 $2\partial_\beta{}g_{\gamma\varepsilon}=0$."""),

(1796736848373,
r"""(1) 测地极坐标下度量有哪三条性质, 怎么用它们定出 $G$?<br><br>(2) $K$ 与 $G$ 的关系是什么?<br><br>(3) 常曲率曲面的度量有哪三种?""",
r"""(1) 三条性质: $I=d\rho^2+G\,d\theta^2$; $\displaystyle\lim_{\rho\to0}\sqrt{G}=0$; $\displaystyle\lim_{\rho\to0}(\sqrt{G})_\rho=1$. 求法: $\rho$ 线是测地线, 故 $E=1$ 且 $\Gamma^2{}_{11}=\frac{\partial_\rho{}F}{EG-F^2}=0$, 于是 $F$ 与 $\rho$ 无关; 再由 $\rho\to0$ 时 $r_\theta\to0$ 得 $F\equiv0$. 后两条来自 $\sqrt{G}=\rho\sqrt{\det(g_{\alpha\beta})}$.<br><br>(2) $K=-\dfrac{(\sqrt{G})_{\rho\rho}}{\sqrt{G}}$.<br><br>(3) $K$ 为常数时解 $(\sqrt{G})_{\rho\rho}+K\sqrt{G}=0$, 两个初值定出常数: $K=0$ 时 $d\rho^2+\rho^2d\theta^2$; $K=\frac1{a^2}$ 时 $d\rho^2+a^2\sin^2\frac\rho{a}\,d\theta^2$; $K=-\frac1{a^2}$ 时 $d\rho^2+a^2\sinh^2\frac\rho{a}\,d\theta^2$. 三者分别是平面, 半径 $a$ 的球面, 半径 $a$ 的伪球面型度量的极坐标形式."""),

(1796736848376,
r"""(1) 测地线局部最短的证明只用一行不等式, 是哪一行?<br><br>(2) 为什么反过来不成立?<br><br>(3) 证明"最短曲线必是测地线"的四步是什么, 关键的变分与分部积分给出什么?""",
r"""(1) 在测地极坐标下 $|\dot{r}|^2=\dot\rho^2+G\dot\theta^2\ge\dot\rho^2$, 故 $l(C)\ge\int\dot\rho\,ds=\rho(Q)$, 径向测地线取到等号.<br><br>(2) 球面上的优弧仍是测地线却比劣弧长; 局部最短还要 $\rho(Q)$ 落在单射半径内, 只有长度不超过 $\pi$ 的大圆弧才可能最短.<br><br>(3) 第一步取沿 $C$ 的正交标架 $e_1=\dot{r}$, $e_3=n$, 造变分 $r^\lambda=r(u+\lambda{}fa)$ 使 $\partial_\lambda{}r^\lambda|_0=fe_2$, 端点固定. 第二步 $C$ 最短给出 $L'(0)=0$. 第三步分部积分, 边界项因 $f$ 在端点为零而消失, 得 $L'(0)=\int\lang\frac{d}{ds}(fe_2),e_1\rang{}ds=-\int{}fk_g\,ds$. 第四步若某点 $k_g\ne0$, 取局部同号支撑的 $f$ 使 $\int{}fk_g\ne0$, 与 $L'(0)=0$ 矛盾, 故 $k_g\equiv0$."""),

(1796736848381,
r"""(1) 光滑曲面 (整体) 的定义有哪两个条件, 为什么"曲面片"不够用?<br><br>(2) 圆柱面为什么必须用两片参数化, 拼接映射是什么?<br><br>(3) 球面用两片球极投影参数化时拼接映射是什么, 为什么它光滑?""",
r"""(1) $\Sigma=\bigcup_\alpha\Sigma_\alpha$, 要求: (1) 每片 $\Sigma_\alpha$ 是正则曲面片, 即一一参数化且 $r_u\wedge{}r_v\ne0$; (2) 任意 $\Sigma_\alpha\cap\Sigma_\beta$ 仍是曲面片, 且拼接映射 $r_\beta^{-1}\circ{}r_\alpha$ 可微. 曲面片是单参数区域之像, 描述不了球面, 圆柱面这类闭合对象: 单张参数化必有一处退化或漏点 (如球面的极点), 故必须多片拼接.<br><br>(2) $(\theta,u)\mapsto(\cos\theta,\sin\theta,u)$ 在 $\theta$ 上以 $2\pi$ 为周期, 一张参数域不能既覆盖整圈又不重复. 取 $D_1=\{0&lt;\theta&lt;2\pi\}$, $D_2=\{-\pi&lt;\varphi&lt;\pi\}$, 重叠处 $(\varphi,v)=r_2^{-1}\circ{}r_1(\theta,u)=\begin{cases}(\theta,u),&amp;\theta\in(0,\pi)\\(\theta-2\pi,u),&amp;\theta\in(\pi,2\pi)\end{cases}$, 只在 $\theta$ 上差一个周期, 故 $C^\infty$.<br><br>(3) 取 $S^2_+$ ($z&gt;-1$, 北极投影) 与 $S^2_-$ ($z&lt;1$, 南极投影), 重叠部分 $z\ne\pm1$, 拼接为 $u_2=\dfrac{u_1}{u_1^2+v_1^2}$, $v_2=\dfrac{v_1}{u_1^2+v_1^2}$; 这是平面上过原点的反演, 除原点外是分母非零的有理函数, 故光滑."""),

(1796736848383,
r"""(1) 可定向曲面的定义要求什么?<br><br>(2) 为什么 Möbius 带不可定向?<br><br>(3) 默写圆柱面两片参数化的单位法向, 说明它们为什么拼得上.""",
r"""(1) 存在坐标系 $\{\Sigma_\alpha\}$ 与每片的定向 $n_\alpha$, 使 (1) 覆盖 $\Sigma$; (2) $\Sigma_\alpha\cap\Sigma_\beta\ne\emptyset$ 时 $n_\alpha=n_\beta$. 于是 $n(P)=n_\alpha(P)$ 是整体光滑的单位法向量场.<br><br>(2) 沿中线绕行一周回到同一点, 参数化给出的法向恰好反向, 即 $n_\alpha\to-n_\alpha$, 条件 (2) 无法满足.<br><br>(3) $n_1=(\cos\theta,\sin\theta,0)$, $n_2=(\cos\varphi,\sin\varphi,0)$; 重叠处 $\varphi=\theta$ 或 $\theta-2\pi$, 由 $\cos,\sin$ 以 $2\pi$ 为周期得 $n_1=n_2$, 故拼成整体法向场 $n=(\cos\theta,\sin\theta,0)$."""),

(1796736848386,
r"""(1) 紧致曲面上为什么必有一点使 $K&gt;0$?<br><br>(2) 用 $f=|r|^2$ 取最大值那一步得出什么?<br><br>(3) 由此怎样得到 $K&gt;0$?""",
r"""(1) 紧性保证 $f$ 取到最大值, 而下面的估计在最大值点给出各方向法曲率同号且模有正下界, 于是该点是椭圆点, $K&gt;0$.<br><br>(2) 设 $f(P)=|r(P)|^2$ 在 $P_0$ 取最大, 则 $df(P_0)=0$, 即 $r(P_0)$ 沿法向: $r(P_0)=\lambda{}n(P_0)$, $\lambda\ne0$. 对过 $P_0$ 的任一弧长曲线, $f$ 也在 $0$ 取最大, 故 $\frac12f''(0)=\lang\ddot{r},r\rang+1\le0$, 即 $\lambda{}k_n+1\le0$, 得 $|k_n|\ge\frac1{|\lambda|}$.<br><br>(3) $k_n$ 随方向变化而此界不变, 说明各方向法曲率同号且模不小于 $\frac1{|\lambda|}$, 于是 $K=k_1k_2\ge\frac1{\lambda^2}&gt;0$. 紧致曲面既然处处是椭圆点, 就有 $\int{}KdA&gt;0$, 与整体 Gauss-Bonnet 给出的 $\chi&gt;0$ 相容."""),

(1796736848389,
r"""(1) 三角剖分的三条要求是什么?<br><br>(2) Euler 示性数怎么定义, 为什么强调"与剖分无关"?<br><br>(3) 默写整体 Gauss-Bonnet 定理, 证明中三项各怎么处理?<br><br>(4) $\chi$ 与亏格是什么关系, 球面, 环面, 双环面各是多少?""",
r"""(1) 三角形指三条光滑曲线围成的单连通区域, 且落在某一片 $\Sigma_\alpha$ 内 (这样才能用局部 Gauss-Bonnet). 剖分要求: (1) 每点在某个三角形上, 内部点属唯一三角形; (2) 边上的非顶点恰属两个三角形, 且该点在两者内部的并中; (3) 顶点处只有有限个三角形, 任两三角形至多有一条公共边.<br><br>(2) $\chi=f-e+v$. 强调与剖分无关, 是因为整体 Gauss-Bonnet 的推导对任意剖分都给出同一个 $\chi$, 这正是 $\chi$ 为拓扑不变量的体现.<br><br>(3) 定理为 $\displaystyle\int_DK\,dA+\int_{\partial{}D}k_g\,ds+\sum_i\alpha_i=2\pi\chi(D)$. 证明走三角剖分, 逐片用局部 Gauss-Bonnet 再求和: $\int_DK$ 直接相加; $\int_{\partial{}T_i}k_g$ 在内部边上出现两次而方向相反, 相消, 只剩 $\int_{\partial{}D}$; 角项 $\sum(3\pi-\sum\beta)=3\pi{}f-2\pi{}v_I-\pi{}v_O+\sum\alpha$, 再用 $3f=2e_I+e_O$ 与 $e_O=v_O$ 归到 $f-e+v$.<br><br>(4) 紧致可定向曲面 $\chi=2(1-g)$. 球面 $g=0$: $\chi=2$, $\int{}KdA=4\pi$ (正八面体剖分 $f=8,e=12,v=6$, $8-12+6=2$); 环面 $g=1$: $\chi=0$, $\int{}KdA=0$ ($f=14,e=21,v=7$, $3f=2e$); 双环面 $g=2$: $\chi=-2$, $\int{}KdA=-4\pi$."""),
]