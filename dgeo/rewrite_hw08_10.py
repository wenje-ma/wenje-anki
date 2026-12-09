# -*- coding: utf-8 -*-
# week8, week9, week10 题卡
CARDS = [
(1796611504180,
r"""**week8 · 2.1 (由第一基本形式求 Gauss 曲率)**<br><br>已知曲面的第一基本形式, 求 Gauss 曲率:<br><br>(1) $\mathrm{I}=dudu+u^{2}dvdv$;<br><br>(2) $\mathrm{I}=dudu+\sin^{2}u\,dvdv$;<br><br>(3) $\mathrm{I}=\frac{dudu+dvdv}{(c+u^{2}+v^{2})^{2}}$;<br><br>(4) $\mathrm{I}=dudu+2\cos\theta\,dudv+dvdv$ ($\theta$ 是常数).""",
r"""四个都是正交网, 一律用正交网下的曲率公式<br><br>$K=-\frac{1}{\sqrt{g_{11}g_{22}}}\Big(\partial_2\frac{\partial_2\sqrt{g_{11}}}{\sqrt{g_{22}}}+\partial_1\frac{\partial_1\sqrt{g_{22}}}{\sqrt{g_{11}}}\Big)$,<br><br>它是绝妙定理"$K$ 只由 $I$ 决定"的可计算形态.<br><br>(1) $g_{11}=1$, $g_{22}=u^2$: 第二个括号里是 $\partial_1(1)=0$, 第一个括号也含 $\partial_2$ 常数的项, 故 $K=0$, 这是平面极坐标的度量.<br><br>(2) $g_{11}=1$, $g_{22}=\sin^2u$: $\partial_1\sqrt{g_{22}}=\cos{}u$, 再求一次导得 $-\sin{}u$, 除以 $\sqrt{g_{11}g_{22}}=\sin{}u$ 得 $K=1$, 即单位球面.<br><br>(3) 令 $\lambda=(c+u^2+v^2)^{-1}$, 度量是等温形式 $\lambda^2(du^2+dv^2)$, 用 $K=-\frac{1}{\lambda^2}\Delta\ln\lambda$. 由 $\Delta\ln(c+u^2+v^2)=\frac{4c}{(c+u^2+v^2)^2}$ 得 $K=4c$.<br><br>(4) $g$ 是常矩阵, 六个 Christoffel 符号全为零, 故 $K=0$; 这是圆柱面展开后的度量, 与 (1) 一样平坦."""),

(1796611504182,
r"""**week8 · 2.2 (第一基本形式成比例的两个曲面)**<br><br>设两个曲面 $S$ 和 $\tilde{S}$ 的第一基本形式满足 $\mathrm{I}=\lambda\tilde{\mathrm{I}}$ ($\lambda&gt;0$, 常数), 证明: $K=\frac{1}{\lambda}\tilde{K}$.""",
r"""(1) 看曲率公式的齐次性: 在 $g\mapsto\lambda{}g$ 下, $\sqrt{g_{11}g_{22}}\mapsto\lambda\sqrt{g_{11}g_{22}}$, 而 $\frac{\partial_\alpha\sqrt{g_{\beta\beta}}}{\sqrt{g_{\alpha\alpha}}}$ 中分子分母同乘 $\sqrt\lambda$, 整个比值不变.<br><br>(2) 于是括号内的量与 $\lambda$ 无关, 右端前面的系数变成 $\frac{1}{\lambda}$, 得 $\tilde{K}=\frac{1}{\lambda}K$, 即 $K=\frac{1}{\lambda}\tilde{K}$.<br><br>(3) 几何上的解释: $I=\lambda\tilde{I}$ 意味着把 $\tilde{S}$ 上所有长度乘 $\sqrt\lambda$ 就得到 $S$, 而曲率是长度的 $-2$ 次量, 所以缩放 $\sqrt\lambda$ 倍后曲率除以 $\lambda$."""),

(1796611504193,
r"""**week8 · 3.1 (由 Gauss 绝妙定理判定不等距)**<br><br>利用 Gauss 绝妙定理证明下列正则曲面或其一部分都不等距:<br><br>(1) $S^{2}(1)$; (2) 圆柱面 $C$; (3) $z=x^{2}-y^{2}$.""",
r"""绝妙定理说 $K$ 是内蕴量, 等距变换保持 $K$, 所以只要各算一个 $K$ 看出它们不相等即可.<br><br>(1) 单位球面上取球坐标, $g_{22}=\sin^2u$, 由 week8 第 1 题 (2) 得 $K\equiv1$.<br><br>(2) 圆柱面展开就是平面, $K\equiv0$.<br><br>(3) $z=x^2-y^2$ 是函数图, 用 $K=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}$, 其中 $f_{xx}=2$, $f_{yy}=-2$, $f_{xy}=0$, 得 $K=\frac{-4}{W^4}&lt;0$.<br><br>三者的 $K$ 分别是 $1$, $0$, 负值, 两两不相等, 故互不等距. 关于"或其一部分": $K$ 是逐点内蕴量, 局部等距也必须逐点保持 $K$, 所以只要取到 $K$ 不变号的那一侧区域, 论证逐字照搬."""),

(1796611504190,
r"""**week8 · 2.9 (切向量场沿曲线平行的充要条件)**<br><br>设曲面 $S$ 的参数表示为 $r=r(u^{1},u^{2})$, 证明: 切向量场 $v=\frac{r_1}{\sqrt{E}}$ 沿曲线 $C:(u^{1}(t),u^{2}(t))$ 平行的充要条件是: 沿着 $C$ 有 $\Gamma^{2}_{1\alpha}\frac{du^{\alpha}}{dt}=0$.""",
r"""把 $v$ 写成参数分量 $V^1=\frac{1}{\sqrt{E}}$, $V^2=0$, 代入平行移动方程 $\frac{dV^k}{dt}+\Gamma^k{}_{\alpha\beta}V^\alpha\frac{du^\beta}{dt}=0$, 得到两个式子.<br><br>(1) $k=2$ 的式子: $\frac{d}{dt}0+\Gamma^2{}_{1\alpha}\cdot\frac{1}{\sqrt{E}}\cdot\frac{du^\alpha}{dt}=0$, 约去 $\frac{1}{\sqrt{E}}$ 正是 $\Gamma^2{}_{1\alpha}\frac{du^\alpha}{dt}=0$, 即题给条件.<br><br>(2) $k=1$ 的式子: $\big(\frac{1}{\sqrt{E}}\big)'=-\frac{\dot{E}}{2E^{3/2}}=-\frac{E_\alpha\dot{u}^\alpha}{2E^{3/2}}$, 而正交参数下 $\Gamma^1{}_{1\alpha}=\frac{E_\alpha}{2E}$, 故第二项是 $\frac{E_\alpha\dot{u}^\alpha}{2E^{3/2}}$, 两项恰好相消, 这一式自动成立.<br><br>于是"充要"两半都齐: 条件成立则两个分量方程都为零, $v$ 平行; 反之 $v$ 平行则 $k=2$ 的式子成立. 直观上, 这就是"沿曲线保持与 $u$ 线同向"的条件, 与"沿测地线的切向场平行"是同一类现象."""),

(1796611504200,
r"""**week9 · 1.11 (旋转面上纬线的测地曲率)**<br><br>求旋转曲面上纬线的测地曲率.""",
r"""纬线是 $u=\text{const}$ 的参数线, 它的切向就是 $v$ 方向, 与经线的夹角 $\theta\equiv\frac\pi2$, 所以直接用 Liouville 公式 $\frac{d\theta}{ds}$ 一项为零, 不必从头算.<br><br>(1) 基本量: 对 $r=(f(u)\cos{}v,f(u)\sin{}v,g(u))$, 有 $g_{11}=f'^2+g'^2$, $g_{22}=f^2$, $g_{12}=0$.<br><br>(2) 代入 Liouville 公式, 只剩与 $\partial_1\ln\sqrt{g_{22}}$ 有关的一项, 得 $k_g=\frac{f'}{f\sqrt{f'^2+g'^2}}$.<br><br>(3) 若写成 $r=(u\cos{}v,u\sin{}v,f(u))$, 则 $f(u)=u$, $k_g=\frac{1}{u\sqrt{1+f'^2}}$.<br><br>读法: $f'=0$ 处纬线是赤道型的大圆, $k_g=0$, 与"赤道是测地线"一致; 一般的纬线 $k_g\ne0$, 只是曲率线, 不是测地线."""),

(1796611504203,
r"""**week9 · 1.12 (沿曲线的正交标架与测地挠率)**<br><br>沿曲面 $S$ 上弧长参数曲线 $C:r=r(s)$ 有正交标架 $\{e_1=\frac{dr}{ds},e_2,e_3=n\}$, 设 $\frac{d}{ds}\begin{bmatrix}e_1\\e_2\\e_3\end{bmatrix}=\begin{bmatrix}0&amp;\lambda_1&amp;\lambda_2\\-\lambda_1&amp;0&amp;\lambda_3\\-\lambda_2&amp;-\lambda_3&amp;0\end{bmatrix}\begin{bmatrix}e_1\\e_2\\e_3\end{bmatrix}$, (1) 证明: $\lambda_1=k_g$, $\lambda_2=k_n$; (2) $\tau_g=\lambda_3$ 称为曲线 $C$ 的测地挠率, 证明: $\tau_g=(e_3,\dot{e}_3,e_1)=(n,\dot{n},\dot{r})$.""",
r"""(1) 由第一行运动方程 $\dot{e}_1=\lambda_1e_2+\lambda_2e_3$, 与 $e_2,e_3$ 分别作内积得 $\lambda_1=\lang\dot{e}_1,e_2\rang$, $\lambda_2=\lang\dot{e}_1,e_3\rang$. 而 $\dot{e}_1=\ddot{r}$ 在 $e_2$ (切平面内与 $e_1$ 垂直的方向) 上的分量正是测地曲率 $k_g$, 在 $e_3=n$ 上的分量正是法曲率 $k_n$.<br><br>(2) 由第三行 $\dot{e}_3=-\lambda_2e_1-\lambda_3e_2$, 代入混合积得<br><br>$(e_3,\dot{e}_3,e_1)=(e_3,-\lambda_2e_1-\lambda_3e_2,e_1)=-\lambda_3(e_3,e_2,e_1)=\lambda_3$,<br><br>最后一步用右手系 $(e_3,e_2,e_1)=-1$; 又 $e_3=n$, $e_1=\dot{r}$, 故 $\tau_g=(n,\dot{n},\dot{r})$.<br><br>要点: 测地挠率量的是法向沿曲线绕切向的扭转, 与测地曲率是两个独立的量 —— 球面的纬线上 $k_g\ne0$ 而 $\tau_g=0$, 一般的曲率线上两者都不为零."""),

(1796611504209,
r"""**week9 · 1.14 (旋转面测地线的克莱罗关系)**<br><br>设曲线 $C$ 是旋转曲面 $r(u,v)=(f(u)\cos{}v,f(u)\sin{}v,g(u))$ 上的一条测地线, $\theta$ 是曲线 $C$ 与经线的夹角, 证明: 沿 $C$ 有 $f(u)\sin\theta=$ 常数.""",
r"""(1) 记 $A^2=f'^2+g'^2$, 则 $g_{11}=A^2$, $g_{22}=f^2$. 设 $\theta$ 是曲线与经线 ($u$ 线) 的夹角, 则单位切向的两个分量为<br><br>$\frac{du}{ds}=\frac{\cos\theta}{A}$, $\frac{dv}{ds}=\frac{\sin\theta}{f}$.<br><br>(2) 测地线的条件 $k_g=0$ 代入 Liouville 公式, 得 $\frac{d\theta}{ds}=-\frac{f'}{fA}\sin\theta$.<br><br>(3) 直接对 $f\sin\theta$ 求导:<br><br>$\frac{d}{ds}(f\sin\theta)=f'\dot{u}\sin\theta+f\cos\theta\,\dot\theta=\frac{f'\cos\theta\sin\theta}{A}-\frac{f\cos\theta f'\sin\theta}{fA}=0$,<br><br>两项相消, 故 $f\sin\theta$ 沿 $C$ 为常数.<br><br>(4) 另一条看法: 旋转对称给 Killing 场 $\partial_v$, 沿测地线 $\lang\dot{r},\partial_v\rang=f^2\dot{v}=f\sin\theta$ 守恒, 这就是"绕轴角动量守恒"."""),

(1796611504218,
r"""**week10 · 1.16 (第一基本形式中 $G$ 的二阶展开)**<br><br>设曲面的第一基本形式为 $\mathrm{I}=du^2+G(u,v)dv^2$, 且 $G(0,v)=1$, $G_u(0,v)=0$. 证明: $G(u,v)=1-u^2K(0,v)+o(u^2)$, $(u\to0)$, 其中 $K$ 是曲面的 Gauss 曲率.""",
r"""(1) $g_{11}=1$ 的正交网下, 曲率公式只剩一项: $K=-\frac{1}{\sqrt{G}}\partial_1\frac{\partial_1\sqrt{G}}{1}=-\frac{(\sqrt{G})_{uu}}{\sqrt{G}}$.<br><br>(2) 条件 $G(0,v)=1$ 与 $G_u(0,v)=0$ 给出 $\sqrt{G}(0,v)=1$, $(\sqrt{G})_u(0,v)=\frac{G_u}{2\sqrt{G}}(0,v)=0$, 故按 $u$ 作 Taylor 展开得<br><br>$\sqrt{G}(u,v)=1+\frac12(\sqrt{G})_{uu}(0,v)u^2+o(u^2)$.<br><br>(3) 由 (1) 在 $u=0$ 处取值, $(\sqrt{G})_{uu}(0,v)=-K(0,v)$; 代回并平方 (平方时 $u^2$ 项的系数加倍, 恰好抵消 $\frac12$ 的平方效应), 得 $G(u,v)=1-K(0,v)u^2+o(u^2)$.<br><br>读法: 这就是"测地圆周长的领头偏差由 $K$ 控制"在度量系数上的表现, 也是常曲率曲面分类时比较度量的出发点."""),

(1796611504221,
r"""**week10 · 1.21 (负曲率曲面上测地线不再相交)**<br><br>设 $r:D\to{}E^3$ 是一张曲面, $D$ 是单连通区域, $r$ 的 Gauss 曲率 $K&lt;0$. 证明: 从 $D$ 内一点出发的两条测地线不会相交于 $D$ 内另一点.""",
r"""(1) 反证: 设两条测地线从 $P$ 出发, 在另一点 $Q$ 再次相交. 由于 $D$ 单连通, 它们围成的区域 $A$ 可以由 $D$ 中的一片曲面给出.<br><br>(2) 在 $A$ 上用 Gauss-Bonnet 的内角形式: $\iint_A K\,dA=\beta_P+\beta_Q-\pi$, 其中 $\beta_P,\beta_Q$ 是 $A$ 在 $P,Q$ 处的内角; 边界积分项为零, 因为两条边界弧都是测地线, $k_g=0$.<br><br>(3) 由 $K&lt;0$ 得左端为负, 故 $\beta_P+\beta_Q&lt;\pi$.<br><br>(4) 但两条从 $P$ 出发又在 $Q$ 相遇的测地线, 在 $P$ 处的张角与在 $Q$ 处的张角是同一对切线的交角, 一个在区域内侧一个在外侧, 二者互补, 故 $\beta_P+\beta_Q=\pi$, 与上一步矛盾.<br><br>所以两条测地线只能相交一次. 对照: 球面上经线在南北极两次相交, 正是 $K&gt;0$ 时允许的现象."""),

(1796611504232,
r"""**week10 · 2.3 (双锥面不是正则曲面)**<br><br>证明: 以原点为顶点的双叶锥面, 即集合 $\{(x,y,z)\in\mathbf{R}^3\mid{}x^2+y^2-z^2=0\}$, 不是正则曲面.""",
r"""(1) 看集合的形状: $x^2+y^2=z^2$ 在原点附近是上锥与下锥两叶, 只在原点相接; 除原点外每一点附近都是光滑的锥面片, 问题只出在顶点.<br><br>(2) 反证: 若它是正则曲面, 则存在原点附近的参数邻域 $U$ 与 $\mathbb{R}^2$ 中开集 $V$ 的同胚, 把原点送到某点 $q\in{}V$.<br><br>(3) 数连通分支: $U\setminus\{\text{原点}\}$ 分成上下两叶, 是两个连通分支; 而 $V\setminus\{q\}$ 是开圆盘挖去一点, 仍然连通.<br><br>(4) 同胚保持连通分支数, 两边不一致, 矛盾. 故双锥面在原点处不是正则曲面.<br><br>要点: 正则性的失效往往在锥顶、交线、切点这些位置, 检验的工具是局部拓扑不变量 (连通分支数), 而不是直接算偏导."""),
]