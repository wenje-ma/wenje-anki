# -*- coding: utf-8 -*-
# 第 10 章知识点卡, 2026-12-08 按库里现状回写
CARDS = [
("dgeo::10",
r"""(1) 光滑曲面 (整体) 的定义有哪两个条件, 为什么"曲面片"不够用?<br><br>- 圆柱面为什么必须用两片参数化, 拼接映射是什么?<br><br>- 球面用两片球极投影参数化时拼接映射是什么, 为什么它光滑?""",
r"""(1) $\Sigma=\bigcup_\alpha\Sigma_\alpha$, 要求:<br><br>- 每片 $\Sigma_\alpha$ 是正则曲面片, 即一一参数化且 $r_u\wedge{}r_v\ne0$;<br><br>- 任意 $\Sigma_\alpha\cap\Sigma_\beta$ 仍是曲面片, 且拼接映射 $r_\beta^{-1}\circ{}r_\alpha$ 可微.<br><br>曲面片是单参数区域之像, 描述不了球面, 圆柱面这类闭合对象: 单张参数化必有一处退化或漏点 (如球面的极点), 故必须多片拼接.<br><br>- $(\theta,u)\mapsto(\cos\theta,\sin\theta,u)$ 在 $\theta$ 上以 $2\pi$ 为周期, 一张参数域不能既覆盖整圈又不重复. 取 $D_1=\{0&lt;\theta&lt;2\pi\}$, $D_2=\{-\pi&lt;\varphi&lt;\pi\}$, 重叠处 $(\varphi,v)=r_2^{-1}\circ{}r_1(\theta,u)=\begin{cases}(\theta,u),&amp;\theta\in(0,\pi)\\(\theta-2\pi,u),&amp;\theta\in(\pi,2\pi)\end{cases}$, 只在 $\theta$ 上差一个周期, 故 $C^\infty$.<br><br>- 取 $S^2_+$ ($z&gt;-1$, 北极投影) 与 $S^2_-$ ($z&lt;1$, 南极投影), 重叠部分 $z\ne\pm1$, 拼接为 $u_2=\dfrac{u_1}{u_1^2+v_1^2}$, $v_2=\dfrac{v_1}{u_1^2+v_1^2}$; 这是平面上过原点的反演, 除原点外是分母非零的有理函数, 故光滑."""),
("dgeo::10",
r"""(1) 可定向曲面的定义要求什么?<br><br>- 为什么 Möbius 带不可定向?<br><br>- 默写圆柱面两片参数化的单位法向, 说明它们为什么拼得上.""",
r"""(1) 存在坐标系 $\{\Sigma_\alpha\}$ 与每片的定向 $n_\alpha$, 使<br><br>- 诸片覆盖 $\Sigma$;<br><br>- $\Sigma_\alpha\cap\Sigma_\beta\ne\emptyset$ 时 $n_\alpha=n_\beta$.<br><br>于是 $n(P)=n_\alpha(P)$ 是整体光滑的单位法向量场.<br><br>- 沿中线绕行一周回到同一点, 参数化给出的法向恰好反向, 即 $n_\alpha\to-n_\alpha$, 上述第二条无法满足.<br><br>- $n_1=(\cos\theta,\sin\theta,0)$, $n_2=(\cos\varphi,\sin\varphi,0)$; 重叠处 $\varphi=\theta$ 或 $\theta-2\pi$, 由 $\cos,\sin$ 以 $2\pi$ 为周期得 $n_1=n_2$, 故拼成整体法向场 $n=(\cos\theta,\sin\theta,0)$."""),
("dgeo::10",
r"""(1) 紧致曲面上为什么必有一点使 $K&gt;0$?<br><br>- 用 $f=|r|^2$ 取最大值那一步得出什么?<br><br>- 由此怎样得到 $K&gt;0$?""",
r"""(1) 紧性保证 $f$ 取到最大值, 而下面的估计在最大值点给出各方向法曲率同号且模有正下界, 于是该点是椭圆点, $K&gt;0$.<br><br>- 设 $f(P)=|r(P)|^2$ 在 $P_0$ 取最大, 则 $df(P_0)=0$, 即 $r(P_0)$ 沿法向: $r(P_0)=\lambda{}n(P_0)$, $\lambda\ne0$. 对过 $P_0$ 的任一弧长曲线, $f$ 也在 $0$ 取最大, 故 $\frac12f''(0)=\lang\ddot{r},r\rang+1\le0$, 即 $\lambda{}k_n+1\le0$, 得 $|k_n|\ge\frac1{|\lambda|}$.<br><br>- $k_n$ 随方向变化而此界不变, 说明各方向法曲率同号且模不小于 $\frac1{|\lambda|}$, 于是 $K=k_1k_2\ge\frac1{\lambda^2}&gt;0$. 紧致曲面既然处处是椭圆点, 就有 $\int{}KdA&gt;0$, 与整体 Gauss-Bonnet 给出的 $\chi&gt;0$ 相容."""),
("dgeo::10",
r"""(1) 三角剖分的三条要求是什么?<br><br>- Euler 示性数怎么定义, 为什么强调"与剖分无关"?<br><br>- 默写整体 Gauss-Bonnet 定理, 证明中三项各怎么处理?<br><br>- $\chi$ 与亏格是什么关系, 球面, 环面, 双环面各是多少?""",
r"""(1) 三角形指三条光滑曲线围成的单连通区域, 且落在某一片 $\Sigma_\alpha$ 内 (这样才能用局部 Gauss-Bonnet). 剖分要求:<br><br>- 每点在某个三角形上, 内部点属唯一三角形;<br><br>- 边上的非顶点恰属两个三角形, 且该点在两者内部的并中;<br><br>- 顶点处只有有限个三角形, 任两三角形至多有一条公共边.<br><br>- $\chi=f-e+v$. 强调与剖分无关, 是因为整体 Gauss-Bonnet 的推导对任意剖分都给出同一个 $\chi$, 这正是 $\chi$ 为拓扑不变量的体现.<br><br>- 定理为 $\displaystyle\int_DK\,dA+\int_{\partial{}D}k_g\,ds+\sum_i\alpha_i=2\pi\chi(D)$. 证明走三角剖分, 逐片用局部 Gauss-Bonnet 再求和: $\int_DK$ 直接相加; $\int_{\partial{}T_i}k_g$ 在内部边上出现两次而方向相反, 相消, 只剩 $\int_{\partial{}D}$; 角项 $\sum(3\pi-\sum\beta)=3\pi{}f-2\pi{}v_I-\pi{}v_O+\sum\alpha$, 再用 $3f=2e_I+e_O$ 与 $e_O=v_O$ 归到 $f-e+v$.<br><br>- 紧致可定向曲面 $\chi=2(1-g)$. 球面 $g=0$: $\chi=2$, $\int{}KdA=4\pi$ (正八面体剖分 $f=8,e=12,v=6$, $8-12+6=2$); 环面 $g=1$: $\chi=0$, $\int{}KdA=0$ ($f=14,e=21,v=7$, $3f=2e$); 双环面 $g=2$: $\chi=-2$, $\int{}KdA=-4\pi$."""),
]
