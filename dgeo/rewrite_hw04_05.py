# -*- coding: utf-8 -*-
# week4, week5 题卡: 背面按小问逐条写, 去掉路线式提纲
CARDS = [
(1796611504106,
r"""**week4 · 1.1 (二次曲面的参数表达式)**<br><br>求下列曲面的参数表达式:<br><br>(1) $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$ (椭球面);<br><br>(2) $\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=1$ (单叶双曲面);<br><br>(4) $z=\frac{x^2}{a^2}+\frac{y^2}{b^2}$ (椭圆抛物面).""",
r"""(1) 椭球面是球坐标各方向伸缩的结果, 取 $r(u,v)=(a\sin{}u\cos{}v,b\sin{}u\sin{}v,c\cos{}u)$, 代入即得 $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=\sin^2u+\cos^2u=1$.<br><br>(2) 单叶双曲面靠 $\cosh^2-\sinh^2=1$ 配符号, 取 $r(u,v)=(a\cosh{}u\cos{}v,b\cosh{}u\sin{}v,c\sinh{}u)$, 代入得 $\cosh^2u-\sinh^2u=1$. 也可用直纹参数化, 但要指明取的是单叶那一支.<br><br>(4) 椭圆抛物面取图形式最省事: $r(u,v)=(u,v,\frac{u^2}{a^2}+\frac{v^2}{b^2})$.<br><br>每一问都要回头验证正则性, 即 $r_u\wedge{}r_v\ne0$ 处处成立; 椭球面在 $\sin{}u=0$ 处退化, 参数域要避开."""),

(1796611504111,
r"""**week4 · 1.8 (第一基本形式的计算)**<br><br>求下列曲面的第一基本形式:<br><br>(1) $r(u,v)=(u\cos{}v,u\sin{}v,bv)$;<br><br>(2) $r(u,v)=(a(u+v),b(u-v),u^2+v^2)$.""",
r"""(1) $r_u=(\cos{}v,\sin{}v,0)$, $r_v=(-u\sin{}v,u\cos{}v,b)$; 分三次内积得 $g_{11}=1$, $g_{12}=0$, $g_{22}=u^2+b^2$, 故 $I=du^2+(u^2+b^2)dv^2$. 这是正螺面, 它的 $I$ 后面反复出现, 极小与可展两处都要用.<br><br>(2) $r_u=(a,b,2u)$, $r_v=(a,-b,2v)$; 同样算得 $g_{11}=a^2+b^2+4u^2$, $g_{12}=a^2-b^2+4uv$, $g_{22}=a^2+b^2+4v^2$. 交叉项不消失, 这一问是非正交网的计算样板, 求逆矩阵时不能只取倒数."""),

(1796611504113,
r"""**week4 · 1.9 (函数图的第一基本形式)**<br><br>求曲面 $z=f(x,y)$ 的第一基本形式.""",
r"""取 $r=(x,y,f(x,y))$, 则 $r_x=(1,0,f_x)$, $r_y=(0,1,f_y)$, 分三次内积得 $g_{11}=1+f_x^2$, $g_{12}=f_xf_y$, $g_{22}=1+f_y^2$, 从而 $\sqrt{g}=\sqrt{1+f_x^2+f_y^2}$.<br><br>记 $W=\sqrt{1+f_x^2+f_y^2}$, 则 $I=dx^2+dy^2+(f_xdx+f_ydy)^2$, 平直部分加全微分平方, 这个写法最好记, 后面 week5 的 $H,K$ 全从这里出发."""),

(1796611504115,
r"""**week4 · 1.11 (参数变换下法向的指向)**<br><br>设 $(x,y)$ 是曲面 $r(u,v)$ 的另一组参数, 问: $r_u\wedge{}r_v$ 与 $r_x\wedge{}r_y$ 的指向是否相同?""",
r"""由链式法则 $r_u=r_xx_u+r_yy_u$, $r_v=r_xx_v+r_yy_v$, 代入并展开得<br><br>$r_u\wedge{}r_v=(x_uy_v-x_vy_u)\,r_x\wedge{}r_y=\frac{\partial(x,y)}{\partial(u,v)}\,r_x\wedge{}r_y$.<br><br>故指向相同当且仅当 Jacobi 行列式大于零, 小于零时相反. 由此 $\tilde{n}=\operatorname{sgn}(\det{}J)n$; 第一基本形式在这种变换下不变, 第二基本形式变号."""),

(1796611504120,
r"""**week4 · 1.15 (函数图的第二基本形式)**<br><br>求曲面 $z=f(x,y)$ 的第二基本形式.""",
r"""取 $n=\frac{1}{W}(-f_x,-f_y,1)$, 其中 $W=\sqrt{1+f_x^2+f_y^2}$; 又 $r_{xx}=(0,0,f_{xx})$, $r_{xy}=(0,0,f_{xy})$, $r_{yy}=(0,0,f_{yy})$, 与 $n$ 作内积得 $b_{11}=\frac{f_{xx}}{W}$, $b_{12}=\frac{f_{xy}}{W}$, $b_{22}=\frac{f_{yy}}{W}$.<br><br>配上 $\sqrt{g}=W$ 就得到 week5 的 $H,K$ 公式, 这是整章图形式计算的发动机."""),

(1796611504123,
r"""**week4 · 2 (单位球面的三种参数化与基本形式)**<br><br>对于曲面 $S^{2}(1)=\{(x,y,z)\mid{}x^{2}+y^{2}+z^{2}=1\}$, 利用三种参数表示, 分别确定其切空间和法线; 计算第一基本形式和第二基本形式.""",
r"""(1) 三种参数表示: 球坐标 $(\sin{}u\cos{}v,\sin{}u\sin{}v,\cos{}u)$; 图形式 $(x,y,\sqrt{1-\rho^2})$; 球极投影 $\frac{1}{1+\rho^2}(2u,2v,\rho^2-1)$.<br><br>(2) 切空间与法线: 由 $|r|=1$ 得 $\lang{}r,r_\alpha\rang=0$, 故 $T_pS^2=\{v:\lang{}v,r\rang=0\}$, 法线是 $\mathbb{R}r$, 单位法向取外法向 $n=r$.<br><br>(3) 基本形式: 因 $\partial_\alpha{}n=\partial_\alpha{}r$, 恒有 $b_{\alpha\beta}=g_{\alpha\beta}$, 即 $II=I$; 三种参数化都由此直接读出 $k_1=k_2=1$, $K=1$, $H=1$. 球极投影那张的 $I=\frac{4}{(1+\rho^2)^2}(du^2+dv^2)$ 是等温参数, week7 的等距计算要用."""),

(1796611504144,
r"""**week5 · 5 (曲面的面积与 Gauss 曲率的面积比)**<br><br>设 $S$ 是参数曲面片 $r:D\to\mathbb{R}^{3}$, $(u,v)\mapsto{}r(u,v)$.<br><br>(1) 定义参数曲面片 $S$ 的面积为 $\mathrm{Area}(S):=\int_{D}\lvert{}r_u\wedge{}r_v\rvert{}du\,dv=\int_{D}\sqrt{g_{11}g_{22}-g_{12}^{2}}\,du\,dv$. 试证明面积的定义与参数选取无关.<br><br>(2) 设 $p_0=r(u_0,v_0)$ 是参数曲面片上的一点, 且 Gauss 曲率 $K(p_0)&gt;0$. 考虑参数区域 $D$ 中 $(u_0,v_0)$ 的球形开邻域 $B_{\delta}(u_0,v_0):=\{(u,v)\mid\sqrt{(u-u_0)^{2}+(v-v_0)^{2}}&lt;\delta\}$. 试证明当 $\delta$ 充分小时, $\tilde{r}=g\circ{}r:B_{\delta}(u_0,v_0)\to\mathbb{R}^{3}$, $(u,v)\mapsto{}n(u,v)$ 是参数曲面片, 即单位球面 $S^{2}(1)$ 在点 $n(u_0,v_0)$ 附近的参数化, 其中 $g$ 和 $n$ 分别是参数曲面片 $S$ 的 Gauss 映射和单位法向量. 进一步证明 $K(p_0)=\lim_{\delta\to0}\frac{\mathrm{Area}(\tilde{r}(B_{\delta}(u_0,v_0)))}{\mathrm{Area}(r(B_{\delta}(u_0,v_0)))}$.""",
r"""(1) 换参数时 $du\,dv\to|\det{}J|\,d\tilde{u}\,d\tilde{v}$, 而 $r_{\tilde{u}}\wedge{}r_{\tilde{v}}=\det{}J\,r_u\wedge{}r_v$, 两个 $|\det{}J|$ 相消, 积分值不变, 故面积与参数选取无关.<br><br>(2) 先证 $n$ 是正则参数化: $K&gt;0$ 给 $\det{}b\ne0$, 于是 $dn=-W$ 可逆, 由反函数定理, $n$ 在 $(u_0,v_0)$ 附近是 $S^2$ 的正则参数化.<br><br>再算面积比: $\frac{\mathrm{Area}(n(B_\delta))}{\mathrm{Area}(r(B_\delta))}=\frac{\int_{B_\delta}|n_u\wedge{}n_v|}{\int_{B_\delta}|r_u\wedge{}r_v|}$, 由积分中值定理令 $\delta\to0$ 得 $\frac{|n_u\wedge{}n_v|}{|r_u\wedge{}r_v|}$; 而 $n_\alpha=-b_\alpha^\beta{}r_\beta$, 故 $|n_u\wedge{}n_v|=|\det{}b|/|r_u\wedge{}r_v|$, 代回得极限为 $|\det{}W|=|K|$.<br><br>这一步的实质是: 面积元之比等于形状算子的行列式, 与 $K=\det{}b/\det{}g$ 是同一件事."""),

(1796611504126,
r"""**week5 · 1 (函数图的 $\mathrm{I},\mathrm{II}$ 与平均, Gauss 曲率)**<br><br>设 $f:D\subset\mathbb{R}^{2}\to\mathbb{R}$ 是光滑函数, 而且正则曲面 $S:=\{(x,y,f(x,y))\mid(x,y)\in{}D\}$ 是 $f$ 的图. 试确定 $S$ 的 $I,II$, 平均曲率 $H$ 以及 Gauss 曲率 $K$.""",
r"""(1) $I$: $g=\begin{pmatrix}1+f_x^2&amp;f_xf_y\\f_xf_y&amp;1+f_y^2\end{pmatrix}$, 记 $W=\sqrt{1+f_x^2+f_y^2}$, 则 $\det{}g=W^2$.<br><br>(2) $II$: $b=\frac{1}{W}\begin{pmatrix}f_{xx}&amp;f_{xy}\\f_{xy}&amp;f_{yy}\end{pmatrix}$.<br><br>(3) 曲率: $K=\frac{f_{xx}f_{yy}-f_{xy}^2}{W^4}$, $H=\frac{(1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy}}{2W^3}$.<br><br>两个式子的结构值得记: $K$ 是 Hessian 的行列式除以 $W^4$, $H$ 是 Hessian 关于余因子矩阵的迹在 $2W^3$ 中. 极小曲面 $H=0$ 就是一个二阶拟线性方程, week5 后面几道都从这里出发."""),

(1796611504132,
r"""**week5 · 2.2 (隐函数型曲面的基本量与曲率)**<br><br>试确定隐函数型曲面 $S:=\{(x,y,z)\mid{}F(x,y,z)=0\}$ 的 $I,II$, 平均曲率 $H$ 以及 Gauss 曲率 $K$.""",
r"""(1) 先化归图形式: 若 $F_z\ne0$, 隐函数定理给出 $z=z(x,y)$, 且 $z_x=-F_x/F_z$, $z_y=-F_y/F_z$; $F_z=0$ 时换一个分量解出, 不要从 $F$ 的二阶导硬推.<br><br>(2) 把 $x,y$ 当参数, 套函数图的公式得 $g_{11}=1+\frac{F_x^2}{F_z^2}$, $g_{12}=\frac{F_xF_y}{F_z^2}$, $g_{22}=1+\frac{F_y^2}{F_z^2}$, 从而 $\sqrt{g}=\frac{|\nabla{}F|}{|F_z|}$.<br><br>(3) $b$ 的分量由 $z$ 的二阶导给出, 即 $F$ 的二阶导除以 $F_z$ 再加修正项. 作统一写法时把 $n=\nabla{}F/|\nabla{}F|$ 摆出来, 分母自然出现 $|\nabla{}F|$, 整理后 $K$ 与 $H$ 的分母分别是 $|\nabla{}F|^4$ 与 $|\nabla{}F|^3$."""),

(1796611504141,
r"""**week5 · 4.36 (直纹极小曲面与正螺面)**<br><br>证明正螺面 $r(u,v)=(u\cos{}v,u\sin{}v,bv)$ 是极小曲面; 并证明直纹极小曲面是平面或正螺面.""",
r"""(1) 正螺面上由直接计算得 $b_{11}=b_{22}=0$, 且 $g_{12}=0$, 故 $2H=b_{11}g^{11}+2b_{12}g^{12}+b_{22}g^{22}=0$, 是极小曲面.<br><br>(2) 反向: 设直纹面 $r=c+ul$, $|l|=1$. 条件 $H=0$ 迫使 $\lang{}c',l\rang=0$ (否则 $u$ 的高次项无法相消), 且 $l'$ 与 $c'$ 垂直, $|l'|$ 与 $u$ 无关; 于是 $l$ 绕定方向匀速转动, $c'$ 与它垂直且长度恒定, 这正是正螺面. 若 $l'\equiv0$, 则母线方向不变, 得到平面.<br><br>要点: 极小性把直纹面逼成"等速旋转加垂直平移", 分类与常曲率情形一样是三分法."""),
]