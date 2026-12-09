# -*- coding: utf-8 -*-
# 第 5-6 章知识点卡: 正反面都按小问编号
CARDS = [
(1796736848304,
r"""(1) 全脐曲面只有哪两种?<br><br>(2) 全脐即 $b_{\alpha\beta}=kg_{\alpha\beta}$, 怎样由此走到"$k$ 为常数"?<br><br>(3) 最后一步怎么得出平面与球面?""",
r"""(1) 只有平面的一部分或球面的一部分.<br><br>(2) 全脐即 $b_{\alpha\beta}=kg_{\alpha\beta}$, 由 Weingarten 式得 $\partial_\beta{}n=-b_{\alpha\beta}g^{\alpha\gamma}r_\gamma=-kr_\beta$. 代入 Codazzi 方程得 $(\partial_\gamma{}k)g_{\alpha\beta}=(\partial_\beta{}k)g_{\alpha\gamma}$; 取正交参数 $g_{12}=0$, 令 $(\alpha,\beta,\gamma)=(1,1,2)$ 得 $\partial_2k=0$, 同理 $\partial_1k=0$, 故 $k$ 为常数.<br><br>(3) 由 $\partial_\beta{}n=-kr_\beta$ 得 $\partial_\beta(n+kr)=0$, 故 $n+kr=c$ 为常向量; $k=0$ 时 $n$ 常, 得平面; $k\ne0$ 时 $|r-c/k|=1/|k|$, 得球面.<br><br>要点: 全脐的定义只用 $b=kg$, 结论却是纯几何的平面与球面, 中间全靠 Codazzi 把 $k$ 变成常数."""),

(1796736848307,
r"""(1) 旋转面 $r(t,\theta)=(x^2(t)\cos\theta,x^2(t)\sin\theta,x^3(t))$ 的 $g$ 怎么算?<br><br>(2) 单位法向与 $b_{\alpha\beta}$ 怎么算?<br><br>(3) 为什么 $t,\theta$ 方向就是主方向, 两个主曲率各是多少?""",
r"""(1) $g_{11}=A=(x^{2'})^2+(x^{3'})^2$, $g_{12}=0$, $g_{22}=(x^2)^2$.<br><br>(2) 归一法向为 $n=\dfrac{(-x^{3'}\cos\theta,-x^{3'}\sin\theta,x^{2'})}{\sqrt{A}}$; 求二阶导并取内积得 $b_{11}=\dfrac{x^{2'}x^{3''}-x^{2''}x^{3'}}{\sqrt{A}}$, $b_{12}=0$, $b_{22}=\dfrac{x^2x^{3'}}{\sqrt{A}}$.<br><br>(3) $b_{12}=0$ 与 $g_{12}=0$ 同时成立, $g,b$ 同时对角, 故坐标方向即主方向, 主曲率按 $k_\alpha=\frac{b_{\alpha\alpha}}{g_{\alpha\alpha}}$ 取: $k_1=\dfrac{x^{2'}x^{3''}-x^{2''}x^{3'}}{A^{3/2}}$, $k_2=\dfrac{x^{3'}}{x^2\sqrt{A}}$.<br><br>要点: 旋转面的一切计算都从"$g,b$ 同时对角"起步, 主方向先验已知, 不必解特征方程."""),

(1796736848310,
r"""(1) 常 Gauss 曲率的旋转面, 母线满足什么方程?<br><br>(2) 怎么化成可积形式?<br><br>(3) $K=0,1,-1$ 时各是什么曲面, 母线是什么曲线?<br><br>(4) 伪球面的面积与体积是多少?""",
r"""(1) 记 $t$ 为半径, $\varphi$ 为轴向, 由 $K=k_1k_2$ 得母线方程 $\varphi'\varphi''=Kt(1+\varphi'^2)^2$.<br><br>(2) 令 $w=\frac1{1+\varphi'^2}$, 则 $w'=-\frac{2\varphi'\varphi''}{(1+\varphi'^2)^2}$, 两端乘 $\frac{2}{(1+\varphi'^2)^2}$ 得 $w'=-2Kt$, 积分得 $\dfrac1{1+\varphi'^2}=c-Kt^2$; 这是常曲率旋转面的唯一约束, 解族按常数 $c$ 分类.<br><br>(3) $K=0$ 时 $\varphi'\varphi''=0$, 母线为直线, 得锥面 (含柱面与平面). $K=1$ 时取 $c=1$, $\varphi'^2=\frac{t^2}{1-t^2}$, 积得 $\varphi=\sqrt{1-t^2}$, 母线是半径 $1$ 的圆弧, 得球面. $K=-1$ 时取 $c=0$, $\varphi'=-\frac{\sqrt{1-t^2}}{t}$, 积得 $\varphi=\ln\frac{1+\sqrt{1-t^2}}{t}-\sqrt{1-t^2}$, 母线是曳物线, 得伪球面.<br><br>(4) 伪球面上 $1+\varphi'^2=\frac1{t^2}$, 面积元 $dA=t\sqrt{1+\varphi'^2}dtd\theta=dtd\theta$, 故 $\mathrm{Area}=2\pi\cdot1=2\pi$; 体积用柱壳 $V=2\pi\int_0^1t\varphi\,dt$, 其中 $\int_0^1t\ln\frac{1+\sqrt{1-t^2}}{t}dt=\frac12$, $\int_0^1t\sqrt{1-t^2}dt=\frac13$, 得 $V=\pi\big(1-\frac23\big)=\frac\pi3$.<br><br>数字: $K=-1$ 的旋转面面积恰为 $2\pi$, 与单位球面面积相同."""),

(1796736848313,
r"""(1) 直纹面 $r=c(t)+ul(t)$ 的柱面, 锥面, 切线面怎么用 $c,l$ 区分?<br><br>(2) 可展曲面有哪三个等价说法?<br><br>(3) "沿直母线法向不变"化成哪个混合积条件?<br><br>(4) 为什么可展直纹面恰好是这三类?""",
r"""(1) $l\equiv$ 常向量为柱面; $c\equiv$ 常向量为锥面; $l=c'/|c'|$ 为切线面.<br><br>(2) 可展的三个等价说法: 能实现为平面族的包络; 沿每条直母线法向不变 (切平面沿母线不变); 能无拉伸地展成平面的一部分 (保持 $I$).<br><br>(3) $r_t\wedge{}r_u=c'\wedge{}l+u\,l'\wedge{}l$ 都落在 $l^\perp$ 内, 方向与 $u$ 无关当且仅当两者共线, 即 $(c',l,l')=0$.<br><br>(4) 若 $l'\wedge{}l=0$, 由 $|l|=1$ 得 $l'\equiv0$, 是柱面. 若 $l'\wedge{}l\ne0$, 则 $\{l,l',l'\wedge{}l\}$ 成基, 混合积为零给 $c'=\lambda{}l+\mu{}l'$; 令 $\tilde{c}=c-\mu{}l$, 则 $\tilde{c}'=(\lambda-\mu')l$. $\tilde{c}'\equiv0$ 为锥面, $\tilde{c}'\not\equiv0$ 时 $l\parallel\tilde{c}'$, 为切线面.<br><br>还可证可展等价于 $K\equiv0$: 可展时沿母线 $\partial_\lambda{}n=0$, 给 $b_{t\lambda}=b_{\lambda\lambda}=0$, 故 $\det{}b=0$; 反之 $K\equiv0$ 时非全脐段有一个主曲率恒零, 沿其渐近方向法向不变, 该曲率线为直线, 曲面由这族直线扫出."""),

(1796736848316,
r"""(1) 平均曲率为零的旋转面, 母线是什么曲线?<br><br>(2) 方程怎么解?""",
r"""(1) 母线是悬链线, 曲面为悬链面, 是极小曲面.<br><br>(2) 方程 $t\varphi''+\varphi'(1+\varphi'^2)=0$. 令 $p=\varphi'$ 降阶, 分离变量得 $\frac{dp}{p(1+p^2)}=-\frac{dt}{t}$; 用 $\frac1{p(1+p^2)}=\frac1p-\frac{p}{1+p^2}$ 积分得 $\frac{1+p^2}{p^2}=ct^2$; 取 $c=1$ 的正支 $p=\frac1{\sqrt{t^2-1}}$, 积得 $\varphi=\operatorname{arcosh}t$.<br><br>要点: $H=0$ 给的是 $\varphi$ 的二阶非线性方程, 靠"$p=\varphi'$ 降阶加部分分式"两步解决; 同一手法也用于 $K$ 为常数的情形, 那里降阶后是一次方程."""),

(1796736848319,
r"""(1) 曲面族的包络满足什么方程组?<br><br>(2) 证明的关键一步是哪两个条件的合流?<br><br>(3) 什么是特征线, 包络与它什么关系?<br><br>(4) 单参数平面族的包络方程怎么写?""",
r"""(1) $F(x,\lambda)=0$ 与 $\dfrac{\partial{}F}{\partial\lambda}(x,\lambda)=0$ 联立.<br><br>(2) 相切即法向平行, 即 $\nabla{}F\cdot{}v=0$ 对一切 $v\in{}T_xS$; 又沿 $S$ 有 $F(x,\lambda(x))\equiv0$, 求导得 $\nabla{}F\cdot{}v+\partial_\lambda{}F(\nabla\lambda\cdot{}v)=0$. 第一项为零, 而 $\nabla\lambda\cdot{}v$ 不全为零 (否则 $\lambda$ 局部为常数, 退化成单张曲面), 故 $\partial_\lambda{}F=0$.<br><br>(3) 特征线是固定 $\lambda$ 时 $F=0$ 与 $\partial_\lambda{}F=0$ 在 $S_\lambda$ 上截出的曲线; 包络就是随 $\lambda$ 变动的特征线扫出的曲面, 且沿整条特征线与 $S_\lambda$ 相切, 而不只切于一点.<br><br>(4) 单参数平面族 $\lang{}p(\lambda),x\rang+q(\lambda)=0$ 的包络, 再联立 $\lang{}p'(\lambda),x\rang+q'(\lambda)=0$."""),

(1796736848323,
r"""(1) 曲面上曲线的曲率怎么分解?<br><br>(2) 为什么 $\kappa^2=k_g^2+k_n^2$?<br><br>(3) 两个分量的几何分工是什么?""",
r"""(1) $\ddot{c}=(\ddot{u}^\alpha+\Gamma^\alpha{}_{\varepsilon\tau}\dot{u}^\varepsilon\dot{u}^\tau)r_\alpha+b_{\varepsilon\tau}\dot{u}^\varepsilon\dot{u}^\tau{}n$, 即曲率向量分解为切向的测地曲率向量 $k_gt_g$ 与法向的法曲率向量 $k_nn$, 其中 $k_n=b_{\alpha\beta}\dot{u}^\alpha\dot{u}^\beta$.<br><br>(2) $t_g\perp{}n$, 两部分天然正交, 故 $|\ddot{c}|^2=k_g^2+k_n^2$, 即 $\kappa^2=k_g^2+k_n^2$.<br><br>(3) $k_n$ 是曲面自身弯曲的贡献, 只与切方向有关, 由 $II$ 定; $k_g$ 是曲线"留在曲面内"的那部分转弯, 只由 $I$ 定."""),

(1796736848325,
r"""(1) 默写测地线方程, 一般形式与正交参数网形式各是什么?<br><br>(2) 为什么它是内蕴对象?<br><br>(3) 默写 Liouville 公式, 推导中"切向转角"与"标架转动"是怎么分开的?""",
r"""(1) 一般形式是 $\ddot{u}^\alpha+\Gamma^\alpha{}_{\varepsilon\tau}(u)\dot{u}^\varepsilon\dot{u}^\tau=0$, $\alpha=1,2$. 正交网 $I=g_{11}(du^1)^2+g_{22}(du^2)^2$ 下它等价于 $k_g=0$, 即 $\theta'=\dfrac{\partial_2g_{11}}{2g_{11}\sqrt{g_{22}}}\cos\theta-\dfrac{\partial_1g_{22}}{2g_{22}\sqrt{g_{11}}}\sin\theta$, 其中 $\theta$ 是切向与 $u^1$ 线的夹角.<br><br>(2) 两种写法都只含 $g$ 及其一阶偏导, 不含 $b$, 故测地线由 $I$ 决定, 是等距不变的.<br><br>(3) Liouville 公式为 $k_g=\dot\theta+\frac12\Big(\dfrac{\partial_1\ln{}g_{22}}{\sqrt{g_{11}}}\sin\theta-\dfrac{\partial_2\ln{}g_{11}}{\sqrt{g_{22}}}\cos\theta\Big)$. 推导时写 $k_g=\lang\dot{t},n\wedge{}t\rang$, 把 $t=\cos\theta{}e_1+\sin\theta{}e_2$ 求导后与 $n\wedge{}t=-\sin\theta{}e_1+\cos\theta{}e_2$ 作内积: $\dot\theta$ 那一份是切向自身的转角, $\lang\dot{e}_\alpha,e_\beta\rang$ 那一份是标架自身的转动, 合并后恰成 $\lang\dot{e}_1,e_2\rang$, 即 $k_g=\dot\theta+\lang\dot{e}_1,e_2\rang$, 再用 $\Gamma^2{}_{1\beta}$ 算出具体表达式."""),

(1796736848329,
r"""(1) 陈述局部 Gauss-Bonnet 公式, 三项各是什么?<br><br>(2) 证明骨架怎么走?<br><br>(3) 用它算单位球面上二面角为 $\theta$ 的二角形面积.<br><br>(4) 算内角为 $\beta_1,\dots,\beta_s$ 的球面多边形面积, 说明角超这个名字的来由.""",
r"""(1) $\displaystyle\int_DK\,dA+\int_{\partial{}D}k_g\,ds+\sum_i\alpha_i=2\pi$, 其中 $D$ 单连通, 边界取正向 (区域在左), $\alpha_i$ 为第 $i$ 个顶点的外角.<br><br>(2) 由 Liouville 公式把 $k_gds$ 写成 $d\alpha+\beta$, $\beta$ 为某两个一阶形式; 用 Green 公式算出 $\int_{\partial{}D}\beta=-\int_DKdA$; 又切向绕边界一周共转 $2\pi$, 得 $\int{}d\alpha=2\pi-\sum\alpha_i$; 两式相减即得.<br><br>(3) 大圆是测地线, $k_g\equiv0$; $K\equiv1$; 两个顶点内角都是 $\theta$, 故外角 $\alpha_i=\pi-\theta$. 代入得 $\mathrm{Area}+2(\pi-\theta)=2\pi$, 即 $\mathrm{Area}=2\theta$; 占全球面的比例 $\frac{2\theta}{4\pi}=\frac{\theta}{2\pi}$, 与二面角占整周的比例一致.<br><br>(4) 外角 $\alpha_i=\pi-\beta_i$, 代入得 $\mathrm{Area}=\sum_{i=1}^s\beta_i-(s-2)\pi$; $s=3$ 时为 $\beta_1+\beta_2+\beta_3-\pi$, 即内角和超出 $\pi$ 的那部分, 故叫角超.<br><br>要点: 球面几何里面积由角决定, 这是 $K\equiv1$ 的直接后果."""),

(1796736848331,
r"""(1) 渐近线有哪几个等价刻画?<br><br>(2) 为什么 $k_n\equiv0$ 与 $\lang\frac{dn}{ds},t\rang\equiv0$ 等价?<br><br>(3) 两曲面沿交线正交时, 测地性与渐近性如何互换?""",
r"""(1) $C$ 是渐近线, 等价于 $II(t,t)\equiv0$, 等价于 $k_n\equiv0$, 等价于 $\lang\frac{dn}{ds},t\rang\equiv0$.<br><br>(2) 由 $\lang{}n,t\rang\equiv0$ 求导得 $\lang\frac{dn}{ds},t\rang+\lang{}n,\dot{t}\rang=0$; 而 $\dot{t}=k_gt_g+k_nn$, 故 $\lang{}n,\dot{t}\rang=k_n$, 即 $\lang\frac{dn}{ds},t\rang=-k_n$, 两个条件同号相反, 故同为零.<br><br>(3) 取 $n_2=t\wedge{}n_1$, 则 $\{t,n_1,n_2\}$ 正交, 且 $n_1\wedge{}t=-n_2$, $n_2\wedge{}t=n_1$; 代入 $k_g=\lang\dot{t},n\wedge{}t\rang$ 与 $k_n=\lang\ddot{c},n\rang$ 得 $k_{n,2}=-k_{g,1}$, $k_{g,2}=k_{n,1}$.<br><br>于是 $S_1$ 上的测地线在 $S_2$ 上是渐近线, $S_1$ 上的渐近线在 $S_2$ 上是测地线. 另: 上两式也说明 $K&lt;0$ 处恰有两个渐近方向, 因 $b_{\alpha\beta}v^\alpha{}v^\beta=0$ 此时是不定二次方程."""),

(1796736848334,
r"""(1) 旋转面为什么经纬线网就是曲率线网?<br><br>(2) 为什么经线是测地线?<br><br>(3) 半顶角 $\pi/6$ 的正圆锥上, 过每点有几条闭测地线, 理由是什么?""",
r"""(1) $g_{t\theta}=b_{t\theta}=0$, 即 $g,b$ 同时对角, 由曲率线网判据知经纬线都是曲率线.<br><br>(2) 经线上 $\theta\equiv0$ 故 $\dot\theta=0$; 又旋转对称使 $g_{tt},g_{\theta\theta}$ 不依赖 $\theta$, Liouville 公式里 $\partial_\theta\ln{}g_{tt}=0$, 于是 $k_g\equiv0$.<br><br>(3) 圆锥上 $I=d\rho^2+\frac{\rho^2}{4}d\varphi^2$, 令 $\tilde\varphi=\varphi/2$ 得 $d\rho^2+\rho^2d\tilde\varphi^2$, 即平面极坐标形式; 锥面展平为张角 $\Phi=2\pi\sin\psi=\pi$ 的扇形 ($\psi=\pi/6$).<br><br>展开图中测地线是直线段, 闭测地线对应连到该点的旋转像点: 张角为 $\pi$ 时, 旋转 $\pi$ 的像与原点分居扇形两边, 连线粘合后闭合; 旋转 $2\pi$ 已还原为原点自身, $|k|\ge2$ 不产生新线段. 故过每点恰有一条闭测地线."""),
]