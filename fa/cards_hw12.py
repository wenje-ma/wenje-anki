# -*- coding: utf-8 -*-
"""第 12 周泛函作业 (3.3 共轭算子) 八张题卡, 2026-12-11 补.

正面 = 题目原文 (顶格加粗题头), 背面 = 路线 + 关键步 + 定理称引.
新增后立即置暂停 (题卡全停口径).
"""

CARDS = [
    (
        r"**week12 · 3.3-2 ($L^2[0,1]$ 上积分算子的共轭)**<br><br>设 $K(s,t)\in{}C([0,1]\times[0,1])$, 作 $L^2[0,1]$ 上有界线性算子<br><br>$$<br>(Kf)(s)=\int_0^1K(s,t)f(t)\,dt,\quad{}f\in{}L^2[0,1].<br>$$<br><br>求出 $K^*$ 的表达式, 并与**例 3.3.4** 比较.",
        r"**路线**: 用 $\lang{}Kf,g\rang=\lang{}f,K^*g\rang$ 交换两次积分序 (Fubini), 再读共轭核.<br><br>$\lang{}Kf,g\rang=\int_0^1\Big(\int_0^1K(s,t)f(t)dt\Big)\overline{g(s)}ds=\int_0^1f(t)\overline{\Big(\int_0^1\overline{K(s,t)}g(s)ds\Big)}dt$, 故<br>$$<br>(K^*g)(t)=\int_0^1\overline{K(s,t)}g(s)\,ds,\quad\text{即}\quad{}K^*(s,t)=\overline{K(t,s)}.<br>$$<br><br>与**例 3.3.4** 只差一个共轭: 书上写 $K^*(s,t)=K(t,s)$, 那里的核按实值处理, 复核必须补 $\overline{\cdot}$. 取常值核 $K=i$ 即见: $\lang{}if,g\rang=-i\lang{}f,g\rang$, 而 $\lang{}f,ig\rang=i\lang{}f,g\rang$, 少了共轭两边不相等.<br><br>**WangK-2024 §3.3, 例 3.3.4 / 定理 3.3.3**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-4 ($L^2[0,1]$ 上乘法算子的共轭)**<br><br>对 $\varphi\in{}L^\infty([0,1])$ 定义 $M_\varphi{}f=\varphi{}f$, $f\in{}L^2([0,1])$, 这里 $L^2([0,1])$ 是复值平方可积空间. 分别在 $L^2([0,1])$ 视为 Banach 空间与 Hilbert 空间的两种情况下, 计算 $M_\varphi^*$.",
        r"**路线**: 两种情形结论相同, 都是 $M_\varphi^*=M_{\bar\varphi}$, 差别只在“对偶怎么认”.<br><br>Hilbert: $\lang{}M_\varphi{}f,g\rang=\int\varphi{}f\bar{}g=\int{}f\overline{\bar\varphi{}g}=\lang{}f,M_{\bar\varphi{}}g\rang$, 直接得 $M_\varphi^*=M_{\bar\varphi}$.<br><br>Banach: 按定义 3.3.1 先算 $(M_\varphi^*F)(f)=F(M_\varphi{}f)$, $F\in(L^2)^*$; 再用 Riesz 表示 $F(h)=\int{}h\bar{}g$ 把 $(L^2)^*$ 认成 $L^2$. 这一步是共轭线性的, 认过去之后动作仍是 $g\mapsto\bar\varphi{}g$. 结论一致, 但 Banach 情形下的“转置”只能读到这层共轭线性识别之后.<br><br>**WangK-2024 §3.3, 定义 3.3.1 / 定理 3.3.3**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-5 ($l^p$ 上移位算子的范数与共轭)**<br><br>设 $T$ 是 $l^p$ ($1\le{}p&lt;\infty$) 上有界线性算子, 且 $Te_n=e_{n+1}$ ($n=1,2,\ldots$). 求出 $\|T\|$ 及 $T^*$.",
        r"**路线**: 对 $x\in{}l^p$ 直接算 $\|Tx\|_p$; 对偶用 $(l^p)^*=l^q$ 逐坐标读 $T^*$, 其中 $1/p+1/q=1$, $p=1$ 时 $q=\infty$.<br><br>$\|Tx\|_p^p=\sum_{n\ge2}|x_{n-1}|^p=\|x\|_p^p$, 故 $T$ 是等距, $\|T\|=1$.<br><br>$\lang{}Tx,y\rang=\sum_{k\ge2}(Tx)_ky_k=\sum_{n\ge1}x_ny_{n+1}=\lang{}x,T^*y\rang$, 得 $(T^*y)_n=y_{n+1}$, 即左移位 (扔掉第一项), 在 $l^q$ 上仍为等距, $\|T^*\|=1$.<br><br>两者都单射, 也都不满: $e_1$ 既不在 $R(T)$ 里也不在 $R(T^*)$ 里, 指标差一, 与 4.5 节移位的 $\mathrm{ind}=\pm1$ 呼应.<br><br>**WangK-2024 §3.3, 定义 3.3.1**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-6 (酉算子的满射与等距刻画)**<br><br>设 $U$ 是 Hilbert 空间 $H$ 上的有界算子. 证明: $U$ 是酉算子当且仅当 $U$ 是一个满射且 $U$ 是等距, 即 $\|Ux\|=\|x\|$ 对一切 $x\in{}H$ 成立.",
        r"**路线**: 满射加等距给双射与保内积, 于是 $U^*U=UU^*=I$.<br><br>等距给 $\lang{}Ux,Uy\rang=\lang{}x,y\rang$: 复空间用极化恒等式 $\lang{}x,y\rang=\frac14\sum_{k=0}^3i^k\|x+i^ky\|^2$ 从范数还原, 即 $U^*U=I$.<br><br>$U^*U=I$ 使 $U$ 单射, 加上满射便得 $U$ 可逆且 $U^{-1}=U^*$, 即 $UU^*=I$. 反向没有内容: 酉算子按定义满足 $U^*U=UU^*=I$, 立刻满射且等距.<br><br>**WangK-2024 §3.3, 定理 3.3.3**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-7 (自伴算子的实值刻画)**<br><br>设 $T$ 是复线性 Hilbert 空间 $H$ 上的有界算子. 证明: $T$ 是自伴算子当且仅当对任意 $x\in{}H$, $\lang{}Tx,x\rang$ 都是实值的.",
        r"**路线**: 用极化恒等式把二次型还原成双线性型, 把“$\lang{}Sx,x\rang$ 恒为零”换成 $S=0$.<br><br>$\lang{}Tx,x\rang$ 实 $\iff\lang{}Tx,x\rang=\overline{\lang{}Tx,x\rang}=\lang{}x,Tx\rang$, 于是对一切 $x$ 有 $\lang{}(T-T^*)x,x\rang=0$.<br><br>复空间里 $\lang{}Sx,x\rang=0$ 对一切 $x$ 蕴含 $S=0$: 分别代 $x+y$ 与 $x+iy$, 两式相减得 $\lang{}Sx,y\rang=0$. 故 $T=T^*$; 反向由 $\lang{}Tx,x\rang=\overline{\lang{}x,Tx\rang}=\overline{\lang{}Tx,x\rang}$ 直接得. 实空间不成立: $\mathbb{R}^2$ 上转 $\frac\pi2$ 的二次型恒为零而非自伴, 这里正是复结构缺不得的地方.<br><br>**WangK-2024 §3.3, 定理 3.3.3**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-8 (正交投影的自伴性)**<br><br>设 $P$ 是 Hilbert 空间 $H$ 到闭线性子空间 $L$ 的投影, 证明 $P$ 是自伴算子.",
        r"**路线**: 按 $H=L\oplus{}L^\bot$ 把 $x=x_1+x_2$, $y=y_1+y_2$ 拆开, 交叉项全部消失.<br><br>$\lang{}Px,y\rang=\lang{}x_1,y_1+y_2\rang=\lang{}x_1,y_1\rang$, $\lang{}x,Py\rang=\lang{}x_1+x_2,y_1\rang=\lang{}x_1,y_1\rang$, 两式相等, 故 $P^*=P$.<br><br>反过来, $P=P^*=P^2$ 刻画的正是正交投影 (4.6 节命题 4.6.1); 只有 $P^2=P$ 的投影未必自伴, 例如 $\mathbb{R}^2$ 上沿 $x$ 轴到直线 $y=x$ 的斜投影.<br><br>**WangK-2024 §3.3 / §4.6, 命题 4.6.1**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-11 (可逆性与共轭算子的可逆性)**<br><br>设 $X$ 和 $Y$ 是 Banach 空间, $T\in{}B(X,Y)$, 则 $T$ 是可逆的当且仅当 $T^*$ 是可逆的.",
        r"**路线**: 正方向直接取共轭; 反方向靠“$T^*$ 单射给 $R(T)$ 稠”加“$R(T)$ 闭”.<br><br>(⇒) 记 $S=T^{-1}$, 则 $T^*S^*=(ST)^*=I$, $S^*T^*=(TS)^*=I$, 故 $T^*$ 可逆且 $(T^*)^{-1}=(T^{-1})^*$.<br><br>(⇐) $T^*$ 可逆给 $T^*$ 单射, 由引理 3.3.1 得 $\overline{R(T)}={}^\bot\ker{}T^*=Y$; 又 $R(T^*)=X^*$ 闭, 引理 3.3.2 给 $T$ 满射. 单射加满射, 逆算子定理收尾.<br><br>**WangK-2024 §3.3, 推论 3.3.1 / 引理 3.3.1 / 引理 3.3.2**",
        "faq::hw12",
    ),
    (
        r"**week12 · 3.3-12 (满射与共轭算子的下有界性)**<br><br>设 $X,Y$ 是 Banach 空间, $T\in{}B(X,Y)$. 证明: $T$ 是满射当且仅当 $T^*$ 是下有界的, 即存在正数 $c$, 使得对任意 $y^*\in{}Y^*$ 有 $\|T^*y^*\|\ge{}c\|y^*\|$.",
        r"**路线**: 正方向用开映射定理把下有界常数算出来, 反方向走“单射给稠密, 下有界给值域闭”.<br><br>(⇒) 开映射定理给 $c_0&gt;0$ 使 $Y$ 的单位球含在 $T$ 的单位球像里. 于是对 $y^*\in{}Y^*$, $\|T^*y^*\|=\sup_{\|x\|\le1}|y^*(Tx)|\ge{}c_0\sup_{\|y\|\le1}|y^*(y)|=c_0\|y^*\|$.<br><br>(⇐) $T^*$ 下有界给 $\ker{}T^*=\{0\}$, 由引理 3.3.1 得 $\overline{R(T)}=Y$; 下有界算子的值域闭, 故 $R(T^*)$ 闭, 由定理 3.3.5 的等价性得 $R(T)$ 闭, 两下合起来 $R(T)=Y$.<br><br>**WangK-2024 §3.3, 定理 3.3.5 / 引理 3.3.1**",
        "faq::hw12",
    ),
]