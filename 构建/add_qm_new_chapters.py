# -*- coding: utf-8 -*-
"""Add QM chapters 7.4, 7.5, 8.1-8.3 and 9.2-9.4 to outline_qm.html."""
from pathlib import Path

P = Path(r"F:\物理复习提纲合集\程序\resources\app\renderer\outline_qm.html")
s = P.read_text(encoding="utf-8")

# ---------------------------------------------------------------- title / hero / sidebar / footer
s = s.replace("量子力学 · 复习提纲（第1–5、7章）", "量子力学 · 复习提纲（第1–5、7–9章）", 1)
s = s.replace(
    "第5章 全同粒子 &nbsp;·&nbsp; 第7章 微扰理论</p>",
    "第5章 全同粒子 &nbsp;·&nbsp; 第7章 微扰理论 &nbsp;·&nbsp; 第8章 含时微扰与辐射 &nbsp;·&nbsp; 第9章 散射</p>",
    1,
)
s = s.replace(
    '  <a href="#s72">7.2 简并微扰</a>\n  <div class="side-h">速查 · 考点</div>',
    '  <a href="#s72">7.2 简并微扰</a>\n'
    '  <a href="#s74">7.4 塞曼效应</a>\n'
    '  <a href="#s75">7.5 超精细结构</a>\n'
    '  <div class="side-h">CH.8 含时微扰与辐射</div>\n'
    '  <a href="#s81">8.1 含时微扰与二能级</a>\n'
    '  <a href="#s82">8.2 辐射的发射与吸收</a>\n'
    '  <a href="#s83">8.3 自发辐射</a>\n'
    '  <div class="side-h">CH.9 散射</div>\n'
    '  <a href="#s92">9.2 分波分析</a>\n'
    '  <a href="#s93">9.3 相移</a>\n'
    '  <a href="#s94">9.4 玻恩近似</a>\n'
    '  <div class="side-h">速查 · 考点</div>',
    1,
)
s = s.replace("📚 作业与题解 · 十份", "📚 作业与题解 · 十二份", 2)
s = s.replace(
    "Griffiths《量子力学概论》第二版（中译本）· 课件范围：绪论、概率论与第 1–5、7 章",
    "Griffiths《量子力学概论》第二版（中译本）· 课件范围：绪论、概率论与第 1–5、7–9 章",
    1,
)
s = s.replace("2 节 · 非简并与简并微扰", "4 节 · 非简并、简并、塞曼、超精细", 1)

# ---------------------------------------------------------------- chapter cards
cards = r'''
<article class="card c4" id="s74">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§7.4</span>
    <h3>塞曼效应：弱场、强场与中间场 <span class="tag">课件 7-4</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="193" data-end="196" data-printed="181–184" href="#" title="原书 §6.4，pp.181–184（PDF 第 193–196 页）">原书 §6.4，pp.181–184</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-7-4" data-page="2" data-end="6" data-printed="2–6" href="#" title="课件 7-4（第 2–6 页）">课件 7-4（p02–p06）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>原子在均匀外磁场中，电子的轨道磁矩和自旋磁矩会与外场作用，原来对 \(m\) 简并的能级发生分裂，这就是 Zeeman 效应。外场很弱时，自旋–轨道耦合仍占主导，\(J\) 是“好量子数”；外场很强时，轨道与自旋分别与外场耦合，\(L,S\) 重新成为好量子数。中间场必须直接对角化。</p>
    </div>
    <div class="blk b-key">
      <h4>三类场强与关键公式</h4>
      <div class="concl">
        <p>微扰：</p>
        \[
          H'_Z=-\boldsymbol\mu\cdot\mathbf B
          =\frac{e}{2m}(\mathbf L+2\mathbf S)\cdot\mathbf B_{ext}.
        \]
        <p><b>弱场</b> \(B_{ext}\ll B_{int}\)：好量子数 \(n,l,j,m_j\)；</p>
        \[
          E_Z^1=\mu_B g_J B_{ext}m_j,
          \qquad
          g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}.
        \]
        <p><b>强场</b>（Paschen–Back）\(B_{ext}\gg B_{int}\)：好量子数 \(n,l,m_l,m_s\)；</p>
        \[
          E\approx E_n+\mu_B B_{ext}(m_l+2m_s)+\text{精细结构修正}.
        \]
        <p><b>中间场</b>：把 \(H_0+H_{so}+H_Z\) 在固定 \(n,l\) 子空间内对角化，没有统一的 \(g_J\) 公式。</p>
      </div>
    </div>
    <details class="blk b-deriv" data-hint="先判断 B 与自旋–轨道场谁大">
      <summary>推导脉络：磁矩、投影定理与 Paschen–Back</summary>
      <div class="dbody">
        <ol>
          <li><b>磁矩</b>：\(\mu_l=-\frac{e}{2m}\mathbf L\)，\(\mu_s=-\frac{e}{m}\mathbf S\)，所以微扰含 \(\mathbf L+2\mathbf S\)。</li>
          <li><b>弱场投影定理</b>：在固定 \(J\) 的态中，\(\langle \mathbf L+2\mathbf S\rangle\) 正比于 \(\langle\mathbf J\rangle\)；比例系数就是 \(g_J\)。</li>
          <li><b>Landé 因子</b>：由 \(\mathbf L=\mathbf J-\mathbf S\) 和 \(\mathbf L\cdot\mathbf S=\frac12(J^2-L^2-S^2)\) 得到上式。</li>
          <li><b>强场</b>：忽略自旋–轨道耦合，\(L_z,S_z\) 分别与外场作用，能量移位就是 \(\mu_BB(m_l+2m_s)\)。</li>
          <li><b>中间场</b>：自旋–轨道项与外场项同量级，必须矩阵对角化；能级不再是简单线性的。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-key">
      <h4>例子：氢基态</h4>
      <div class="concl">
        <p>\(1s\)：\(l=0,s=1/2,j=1/2\)，\(g_J=2\)。弱场下 \(m_j=\pm1/2\)，两条能级的间隔为</p>
        \[
          \Delta E=2\mu_BB_{ext}.
        \]
        <p>若外场很强，则回到 Paschen–Back 图像，用 \(m_l=0,m_s=\pm1/2\)。</p>
      </div>
    </div>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>弱场公式不能用于强场</b>：是否“弱”由 \(B_{ext}\) 与自旋–轨道场比较决定，而不是看外场绝对值。</li>
        <li><b>不要把 \(m_l+2m_s\) 用在弱场</b>：弱场的好量子数是 \(m_j\)，不是 \(m_l,m_s\)。</li>
        <li><b>\(g_J\) 的符号</b>：电子磁矩与角动量反向；用公式时统一约定，不要额外再添负号。</li>
        <li><b>中间场没有简单 \(g_J\)</b>：不能把弱场公式硬套；要说明需要数值对角化。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s75">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§7.5</span>
    <h3>超精细结构：质子磁矩与 21 cm 线 <span class="tag">课件 7-5</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="197" data-end="203" data-printed="185–191" href="#" title="原书 §6.5，pp.185–191（PDF 第 197–203 页）">原书 §6.5，pp.185–191</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-7-5" data-page="2" data-end="4" data-printed="2–4" href="#" title="课件 7-5（第 2–4 页）">课件 7-5（p02–p04）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>质子本身也有自旋 \(1/2\) 和磁矩，它和电子自旋之间发生磁偶极–偶极作用；在 \(s\) 态，电子在质子处有非零概率，还会出现接触项。结果是原本的基态再分裂成总自旋 \(S=1\)（三重态）和 \(S=0\)（单态），能级差对应 21 cm 氢线。</p>
    </div>
    <div class="blk b-key">
      <h4>超精细哈密顿量</h4>
      <div class="concl">
        <p>质子磁矩：\(\boldsymbol\mu_p=\frac{g_pe}{2m_p}\mathbf S_p\)，\(g_p\approx5.59\)。</p>
        \[
          H_{hf}\propto
          \frac{3(\mathbf S_p\cdot\hat r)(\mathbf S_e\cdot\hat r)
          -\mathbf S_p\cdot\mathbf S_e}{r^3}
          +\frac{8\pi}{3}\mathbf S_p\cdot\mathbf S_e\,\delta^3(\mathbf r).
        \]
        <p>第二项是 \(s\) 态接触项。对氢基态，接触项主导。</p>
        <p>取总自旋 \(\mathbf S=\mathbf S_e+\mathbf S_p\)：</p>
        \[
          \mathbf S_p\cdot\mathbf S_e
          =\frac12(S^2-S_p^2-S_e^2)
          =\begin{cases}
          \hbar^2/4,&S=1,\\
          -3\hbar^2/4,&S=0.
          \end{cases}
        \]
        <p>因此三重态与单态能级不同；实验分裂：</p>
        \[
          \Delta E\approx5.88\times10^{-6}\,\mathrm{eV},
          \quad
          \nu=\Delta E/h\approx1420\,\mathrm{MHz},
          \quad
          \lambda\approx21\,\mathrm{cm}.
        \]
      </div>
    </div>
    <details class="blk b-deriv" data-hint="与 7.2 的好态、7.4 的磁偶极势对照">
      <summary>推导脉络：从磁偶极势到三重态/单态</summary>
      <div class="dbody">
        <ol>
          <li><b>磁偶极场</b>：质子磁矩在电子处产生偶极场，和电子磁矩作用。</li>
          <li><b>接触项</b>：电子 \(s\) 态在质子处概率非零，\(r=0\) 的接触项必须保留；\(l>0\) 时波函数在原点为零，接触项消失。</li>
          <li><b>好态</b>：氢基态轨道 \(l=0\)，总自旋 \(S=0,1\) 是好量子数；用 \(\mathbf S_e\cdot\mathbf S_p\) 的本征值区分两态。</li>
          <li><b>能级差</b>：代入接触项系数，三重态/单态的能量分别正比于 \(1/4,-3/4\)，差对应 1420 MHz。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>超精细 ≠ 精细</b>：精细结构来自电子自旋–轨道耦合；超精细来自电子与质子磁矩耦合，能级差小约 \(m_e/m_p\)。</li>
        <li><b>接触项不是普通偶极项</b>：对 \(s\) 态，\(r=0\) 处有 \(|\psi(0)|^2\)，接触项主导；不能只写 \(1/r^3\)。</li>
        <li><b>三重态/单态别写反</b>：三重态 \(\mathbf S_e\cdot\mathbf S_p>0\)，单态为负。</li>
        <li><b>21 cm 是频率/波长</b>：\(\nu=1420\) MHz，\(\lambda=c/\nu\approx21\) cm；不是能量单位。</li>
      </ul>
    </div>
  </div>
</article>

<!-- ══════════════ 第8章 含时微扰与辐射 ══════════════ -->
<div class="chap" id="ch8" style="background:linear-gradient(135deg,#f3efff,#fbf9ff);color:#5b4a8a">
  <span class="cn">CH.8</span> 含时微扰与辐射
  <span class="cm">3 节 · 双能级、发射吸收、自发辐射</span>
</div>

<article class="card c4" id="s81">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§8.1</span>
    <h3>含时微扰与二能级系统 <span class="tag">课件 8-1</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="234" data-end="239" data-printed="222–227" href="#" title="原书 §9.1，pp.222–227（PDF 第 234–239 页）">原书 §9.1，pp.222–227</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-8-1" data-page="2" data-end="8" data-printed="2–8" href="#" title="课件 8-1（第 2–8 页）">课件 8-1（p02–p08）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>本节把“含时”放进哈密顿量：\(H=H^0+H'(t)\)。把态按 \(H^0\) 的本征态展开，系数 \(c_n(t)\) 随时间变化；一阶微扰只要求从初态到末态的积分，出现共振时跃迁概率最大。二能级系统是最简单的模型。</p>
    </div>
    <div class="blk b-key">
      <h4>三套公式</h4>
      <div class="concl">
        <p>展开：</p>
        \[
          |\psi(t)\rangle=\sum_n c_n(t)e^{-iE_nt/\hbar}|n\rangle,
          \qquad
          i\hbar\dot c_a=\sum_b c_bH'_{ab}e^{i\omega_{ab}t}.
        \]
        <p>一阶：\(c_a(0)=1,c_b(0)=0\)，</p>
        \[
          c_b^{(1)}(t)=-\frac{i}{\hbar}\int_0^t
          H'_{ba}(t')e^{i\omega_{ba}t'}dt'.
        \]
        <p>正弦微扰 \(H'=V\cos\omega t\)：</p>
        \[
          c_b^{(1)}(t)=-\frac{V_{ba}}{2\hbar}\left[
          \frac{e^{i(\omega_{ba}+\omega)t}-1}{\omega_{ba}+\omega}
          +\frac{e^{i(\omega_{ba}-\omega)t}-1}{\omega_{ba}-\omega}
          \right].
        \]
        <p>近共振 \(\omega\approx\omega_{ba}\)：</p>
        \[
          P_{a\to b}
          =\frac{|V_{ba}|^2}{\hbar^2}
          \frac{\sin^2[(\omega_{ba}-\omega)t/2]}
          {(\omega_{ba}-\omega)^2}.
        \]
      </div>
    </div>
    <details class="blk b-deriv" data-hint="下面把二阶项也写出来">
      <summary>推导脉络：一阶、二阶与共振</summary>
      <div class="dbody">
        <ol>
          <li>把 \(\Psi\) 展开代入 TDSE，投影到 \(|a\rangle\)，得耦合方程。</li>
          <li>一阶：把等式右边 \(c_b\) 用初值代替，只剩初态。</li>
          <li>二阶：把一阶结果代回耦合方程，再积分一次，得到双重积分项。</li>
          <li>正弦微扰：把 \(\cos\omega t=(e^{i\omega t}+e^{-i\omega t})/2\) 代入，分成共振与非共振两项。</li>
          <li>近共振：非共振项可以丢；分子变成 \(\sin^2(\Delta\omega t/2)\)，共振时正比于 \(t^2\)。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>相位不能丢</b>：\(e^{i\omega_{ba}t}\) 是相互作用绘景里的能量差相位；丢了会算错共振位置。</li>
        <li><b>一阶近似要求 \(c_a\approx1\)</b>：强场或长时间时要回到精确 Rabi 解。</li>
        <li><b>共振是 \(\omega\approx\omega_{ba}\)</b>，不是 \(\omega\approx E_a/\hbar\)。</li>
        <li><b>二阶不是把一阶平方</b>：它是两次时间积分的振幅。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s82">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§8.2</span>
    <h3>辐射的发射和吸收 <span class="tag">课件 8-2</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="240" data-end="243" data-printed="228–231" href="#" title="原书 §9.2，pp.228–231（PDF 第 240–243 页）">原书 §9.2，pp.228–231</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-8-2" data-page="2" data-end="5" data-printed="2–5" href="#" title="课件 8-2（第 2–5 页）">课件 8-2（p02–p05）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>电磁波是横波，电场与原子电偶极矩耦合。相干单色场给出 \(P\propto t^2\) 的振荡；真实辐射来自各方向、各偏振的叠加，相位随机，长时间下 \(P\) 线性增长，斜率就是跃迁速率 \(R\)。</p>
    </div>
    <div class="blk b-key">
      <h4>单色波与无规辐射</h4>
      <div class="concl">
        <p>取 \(\mathbf E=E_0\cos\omega t\,\hat z\)：</p>
        \[
          H'=-eE_0z\cos\omega t,
          \qquad
          H'_{ba}=-E_0\langle b|ez|a\rangle\cos\omega t.
        \]
        <p>单色波：</p>
        \[
          P_{a\to b}(t)
          =\left(\frac{|\langle b|ez|a\rangle|E_0}{\hbar}\right)^2
          \frac{\sin^2[(\omega_0-\omega)t/2]}{(\omega_0-\omega)^2}.
        \]
        <p>无规辐射：令能密度 \(u=\frac12\epsilon_0E_0^2\)，\(u\to\rho(\omega)d\omega\)，对角平均后</p>
        \[
          \boxed{
          R_{a\to b}
          =\frac{\pi}{3\epsilon_0\hbar^2}
          |\langle b|e\mathbf r|a\rangle|^2\rho(\omega_0)
          }
        \]
        <p>这是吸收速率；受激发射速率同理，对应 \(|b\rangle\to|a\rangle\)。</p>
      </div>
    </div>
    <details class="blk b-deriv" data-hint="对角平均给出 1/3 因子">
      <summary>推导脉络：从单色场到无规场</summary>
      <div class="dbody">
        <ol>
          <li>电磁波沿 \(\hat k\) 传播，\(\mathbf E\) 与传播方向垂直；对原子偶极矩取向平均。</li>
          <li>单色场的 \(P\) 只依赖 \((\omega_0-\omega)t\)；长时间下主峰在 \(\omega=\omega_0\)。</li>
          <li>把 \(u\to\rho(\omega)d\omega\)，把 \(E_0^2\) 换成能密度；对角平均 \(\langle\cos^2θ\rangle=1/3\)。</li>
          <li>用 \(\int \sin^2((\omega_0-\omega)t/2)/(\omega_0-\omega)^2d\omega=\pi t/2\)，得到正比于 \(t\) 的速率。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>\(E_0\) 和 \(\rho(\omega)\) 不是一回事</b>：前者是单色场振幅，后者是频率谱密度。</li>
        <li><b>\(1/3\) 来自角平均</b>：不要把它当成偶然数字。</li>
        <li><b>相干与无规</b>：单色场是 \(t^2\)，真实无规辐射是线性 \(t\)；不能混用。</li>
        <li><b>受激发射与自发发射</b>：8.2 只处理外场诱导的吸收/受激发射；自发发射在 8.3。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s83">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§8.3</span>
    <h3>自发辐射：A、B 系数与选择定则 <span class="tag">课件 8-3</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="244" data-end="253" data-printed="232–241" href="#" title="原书 §9.3，pp.232–241（PDF 第 244–253 页）">原书 §9.3，pp.232–241</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-8-3" data-page="2" data-end="9" data-printed="2–9" href="#" title="课件 8-3（第 2–9 页）">课件 8-3（p02–p09）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>没有外场时，激发态原子仍会发光，这是自发辐射。Einstein 用 A、B 系数把它与吸收、受激发射联系起来；由热平衡和 Planck 公式定出系数关系，再由电偶极矩阵元计算 A，得到寿命和选择定则。</p>
    </div>
    <div class="blk b-key">
      <h4>Einstein 系数</h4>
      <div class="concl">
        <p>向上吸收 \(B_{ab}\)、向下受激 \(B_{ba}\)、向下自发 \(A\)：</p>
        \[
          \frac{dN_b}{dt}=-A N_b-B_{ba}\rho(\omega)N_b
          +B_{ab}\rho(\omega)N_a.
        \]
        <p>热平衡 \(N_b/N_a=e^{-\hbar\omega/kT}\)，配 Planck 公式：</p>
        \[
          \boxed{B_{ab}=B_{ba},\qquad
          A=\frac{\hbar\omega^3}{\pi^2c^3}B_{ba}}
        \]
        <p>（有简并时改为 \(g_aB_{ab}=g_bB_{ba}\)。）</p>
        <p>电偶极矩阵元：</p>
        \[
          B_{ba}=\frac{\pi}{3\epsilon_0\hbar^2}
          |\langle b|e\mathbf r|a\rangle|^2,
          \qquad
          A=\frac{\omega^3}{3\pi\epsilon_0\hbar c^3}
          |\langle b|e\mathbf r|a\rangle|^2.
        \]
        <p>寿命：\(\tau=1/A\)；多通道时 \(1/\tau=\sum_iA_i\)。</p>
      </div>
    </div>
    <details class="blk b-deriv" data-hint="选择定则来自角动量对易子">
      <summary>推导脉络：系数关系、寿命与选择定则</summary>
      <div class="dbody">
        <ol>
          <li>写出包含吸收、受激、自发的速率方程。</li>
          <li>热平衡时 \(dN_b/dt=0\)，代入 Boltzmann 比值，与 Planck 谱比较最高次 \(\omega^3\) 项。</li>
          <li>得到 \(B_{ab}=B_{ba}\) 和 \(A\propto\omega^3B_{ba}\)。</li>
          <li>用 \(B_{ba}\) 的偶极矩阵元，得到 \(A\propto\omega^3|\mathbf d_{ba}|^2\)；\(\omega^3\) 使高能级寿命短。</li>
          <li>选择定则：考察 \([L_z,z]\)、\([L^2,z]\) 等对易子，只有满足 \(\Delta m=0,\pm1\)、\(\Delta l=\pm1\) 的矩阵元非零。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>自发辐射不是“外场逼出来的”</b>：它是量子电真空涨落的结果；Einstein 半经典论证给关系，不解释机制。</li>
        <li><b>\(A\propto\omega^3\)</b>：不是 \(\omega\) 或 \(\omega^2\)；高能级通常寿命更短。</li>
        <li><b>简并因子</b>：有简并时 \(g_aB_{ab}=g_bB_{ba}\)，不能一律写 \(B_{ab}=B_{ba}\)。</li>
        <li><b>选择定则不是“禁令”的全部</b>：还有宇称、角动量等；\(\Delta l=0\) 的电偶极跃迁禁止。</li>
      </ul>
    </div>
  </div>
</article>

<!-- ══════════════ 第9章 散射 ══════════════ -->
<div class="chap" id="ch9" style="background:linear-gradient(135deg,#eaf7f1,#f7fdfa);color:#2f6f5a">
  <span class="cn">CH.9</span> 散射
  <span class="cm">3 节 · 分波、相移、玻恩近似</span>
</div>

<article class="card c4" id="s92">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§9.2</span>
    <h3>分波分析 <span class="tag">课件 9-2</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="274" data-end="277" data-printed="262–265" href="#" title="原书 §11.2，pp.262–265（PDF 第 274–277 页）">原书 §11.2，pp.262–265</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-9-2" data-page="2" data-end="6" data-printed="2–6" href="#" title="课件 9-2（第 2–6 页）">课件 9-2（p02–p06）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>中心势球对称，角动量 \(l\) 守恒，所以把散射波按分波 \(l=0,1,2,\dots\) 展开。远场只剩入射平面波加出射球面波；每个分波只差一个相移 \(\delta_l\)，散射振幅和截面都由 \(\delta_l\) 决定。</p>
    </div>
    <div class="blk b-key">
      <h4>分波公式</h4>
      <div class="concl">
        \[
          \psi\sim A\left[e^{ikz}+f(\theta)\frac{e^{ikr}}{r}\right],
          \quad
          D(\theta)=|f(\theta)|^2,
          \quad
          \sigma=\int D\,d\Omega.
        \]
        \[
          f(\theta)=\frac1k\sum_{l=0}^\infty(2l+1)e^{i\delta_l}\sin\delta_l P_l(\cos\theta),
        \]
        \[
          \boxed{\sigma=\frac{4\pi}{k^2}
          \sum_{l=0}^\infty(2l+1)\sin^2\delta_l}.
        \]
        <p>硬球势（半径 \(a\)）：低能时 \(ka\ll1\)，只有 \(l=0\) 分波，</p>
        \[
          \sigma\approx4\pi a^2.
        \]
      </div>
    </div>
    <details class="blk b-deriv" data-hint="相位差来自势场，不是振幅">
      <summary>推导脉络：从球对称分离变量到分波展开</summary>
      <div class="dbody">
        <ol>
          <li>球对称势下分离变量：\(\psi=R_l(r)Y_{lm}\)，径向方程含有效势。</li>
          <li>远场 \(r\to\infty\)：解是球贝塞尔/球诺依曼的组合，入射平面波展开为 \(j_l(kr)P_l\)。</li>
          <li>有势场时，每个 \(l\) 的径向解在远场多一个相位 \(\delta_l\)；无势时 \(\delta_l=0\)。</li>
          <li>将远场渐近式与 \(\sum a_lP_l\) 比较，得到 \(f(\theta)\) 的分波表达式。</li>
          <li>用 \(\int P_lP_{l'}d\Omega=4π/(2l+1)\delta_{ll'}\) 求截面，得到 \(\sigma\) 的分波和。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>\(D(\theta)\) 是微分截面</b>，\(\sigma\) 是总截面；不要混。</li>
        <li><b>\(2l+1\) 不能漏</b>：它来自平面波展开的权重。</li>
        <li><b>相移 \(\delta_l\) 不是振幅</b>：它是每个分波相对无势解的相位差。</li>
        <li><b>低能硬球截面积是 \(4πa²\)</b>，不是经典几何截面 \(πa²\)。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s93">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§9.3</span>
    <h3>相移：每个分波只改相位 <span class="tag">课件 9-3</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="278" data-end="279" data-printed="266–267" href="#" title="原书 §11.3，pp.266–267（PDF 第 278–279 页）">原书 §11.3，pp.266–267</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-9-3" data-page="2" data-end="4" data-printed="2–4" href="#" title="课件 9-3（第 2–4 页）">课件 9-3（p02–p04）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>势场只改变每个分波在无穷远处的相位，不改变入射振幅；所有散射信息都压缩在 \(\delta_0,\delta_1,\dots\) 里。相移的符号和大小反映势是吸引还是排斥。</p>
    </div>
    <div class="blk b-key">
      <h4>相移与振幅</h4>
      <div class="concl">
        \[
          S_l=e^{2i\delta_l},\qquad
          a_l=\frac{e^{2i\delta_l}-1}{2ik}
          =\frac{e^{i\delta_l}\sin\delta_l}{k}.
        \]
        \[
          f(\theta)=\frac1k\sum_l(2l+1)e^{i\delta_l}\sin\delta_lP_l(\cos\theta),
          \quad
          \sigma=\frac{4\pi}{k^2}\sum_l(2l+1)\sin^2\delta_l.
        \]
        <p>无势场时 \(\delta_l=0\)，\(a_l=0\)，\(f=0\)。</p>
      </div>
    </div>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>相位因子是 \(e^{2i\delta_l}\)</b>，不是 \(e^{i\delta_l}\)：S 矩阵元的相位是两倍。</li>
        <li><b>\(\delta_l\) 的符号依赖约定</b>：先固定入射/出射波的约定，再判断吸引/排斥。</li>
        <li><b>不是所有分波都重要</b>：低能时 \(ka\ll1\)，高 \(l\) 分波被离心势垒压低。</li>
        <li><b>\(\sigma\) 对 \(\delta_l\) 是周期性的</b>：\(\delta_l\) 加 \(π\) 不改变 \(\sin²\delta_l\)，但不是同一个物理态。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s94">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§9.4</span>
    <h3>玻恩近似：弱势散射的第一阶 <span class="tag">课件 9-4</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="280" data-end="288" data-printed="268–276" href="#" title="原书 §11.4，pp.268–276（PDF 第 280–288 页）">原书 §11.4，pp.268–276</a>
      <span class="dot">·</span>
      <a class="loc" data-doc="deck-9-4" data-page="2" data-end="14" data-printed="2–14" href="#" title="课件 9-4（第 2–14 页）">课件 9-4（p02–p14）</a>
    </div>
    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>把散射写成积分方程：入射波 + 势场各点发出的球面波。Born 近似只保留入射波对势场的一次作用，适合弱势或高能。它把散射振幅写成势的 Fourier 变换，因此 Yukawa、Rutherford 等势可以直接算。</p>
    </div>
    <div class="blk b-key">
      <h4>Born 公式</h4>
      <div class="concl">
        <p>积分方程：</p>
        \[
          \psi(\mathbf r)=e^{ikz}
          -\frac{m}{2\pi\hbar^2}
          \int\frac{e^{ik|\mathbf r-\mathbf r'|}}{|\mathbf r-\mathbf r'|}
          V(\mathbf r')\psi(\mathbf r')\,d^3r'.
        \]
        <p>一阶 Born：</p>
        \[
          f(\theta)=-\frac{m}{2\pi\hbar^2}
          \int e^{-i\mathbf k'\cdot\mathbf r'}V(\mathbf r')
          e^{i\mathbf k\cdot\mathbf r'}\,d^3r',
          \quad
          q=|\mathbf k'-\mathbf k|.
        \]
        <p>球对称势：</p>
        \[
          f(\theta)=-\frac{2m}{\hbar^2}
          \int_0^\infty V(r)\frac{\sin qr}{qr}r^2dr,
          \quad
          q=2k\sin\frac{\theta}{2}.
        \]
        <p>Yukawa 势 \(V=\beta e^{-\mu r}/r\)：</p>
        \[
          f(\theta)=-\frac{2m\beta}{\hbar^2(q^2+\mu^2)}.
        \]
        <p>低能软球 \(V=V_0\)（\(r\lt a\)）：\(f\approx-\frac{2mV_0a^3}{3\hbar^2}\)，\(\sigma\approx4π(\frac{2mV_0a^3}{3\hbar^2})^2\)。</p>
      </div>
    </div>
    <details class="blk b-deriv" data-hint="Born 只保留势场的一次作用">
      <summary>推导脉络：积分方程 → 一阶迭代 → Fourier 变换</summary>
      <div class="dbody">
        <ol>
          <li>把定态方程写成 \((∇²+k²)\psi=Q\psi\)，\(Q=2mV/\hbar²\)。</li>
          <li>用出射球面波 Green 函数写出积分方程（Lippmann–Schwinger）。</li>
          <li>把 \(\psi\) 用入射平面波代替（一阶 Born），得到 \(f\propto\int e^{-i\mathbf k'\cdot r}V e^{i\mathbf k\cdot r}\)。</li>
          <li>球对称势下角向积分给出 \(\sin(qr)/(qr)\)，径向积分即上式。</li>
          <li>Yukawa 的 Fourier 变换是 \(1/(q²+\mu²)\)；\(\mu\to0\) 回到 Coulomb/Rutherford 型。</li>
        </ol>
      </div>
    </details>
    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>Born 近似不是精确解</b>：要求势足够弱或能量足够高；强 Coulomb 的低能散射失效。</li>
        <li><b>\(q\) 是动量转移</b>：\(q=2k\sin(\theta/2)\)，不是 \(k\)。</li>
        <li><b>球对称公式只适用于球对称 \(V\)</b>：非球对称要用三维 Fourier 变换。</li>
        <li><b>Yukawa → Rutherford 要取 \(\mu\to0\)</b>：不能直接把 \(\mu\) 丢掉再算。</li>
      </ul>
    </div>
  </div>
</article>
'''

marker = "</article>\n\n<!-- ══════════════ 公式速查 ══════════════ -->"
assert marker in s
s = s.replace(marker, "</article>\n" + cards + "\n<!-- ══════════════ 公式速查 ══════════════ -->", 1)

# ---------------------------------------------------------------- formula table additions
rows74 = r'''
      <tr class="frow" data-ch="7"><td class="fname">Zeeman 微扰</td><td class="fml">H′<sub>Z</sub>=(e/2m)(L+2S)·B<sub>ext</sub></td><td class="fnote">§6.4，p.181；弱场看 J，强场看 L,S</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">弱场 Zeeman</td><td class="fml">E<sub>Z</sub>¹=μ<sub>B</sub>g<sub>J</sub>B<sub>ext</sub>m<sub>j</sub>，g<sub>J</sub>=1+[J(J+1)+S(S+1)−L(L+1)]/[2J(J+1)]</td><td class="fnote">§6.4，p.182；Landé 因子</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">强场 Paschen–Back</td><td class="fml">E≈E<sub>n</sub>+μ<sub>B</sub>B<sub>ext</sub>(m<sub>l</sub>+2m<sub>s</sub>)+精细结构修正</td><td class="fnote">§6.4，p.183；L<sub>z</sub>,S<sub>z</sub> 好量子数</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">超精细结构</td><td class="fml">H<sub>hf</sub>∝[3(S<sub>p</sub>·r̂)(S<sub>e</sub>·r̂)−S<sub>p</sub>·S<sub>e</sub>]/r³+(8π/3)S<sub>p</sub>·S<sub>e</sub>δ³(r)</td><td class="fnote">§6.5，p.185；s 态接触项主导</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">氢基态 21 cm 线</td><td class="fml">ΔE≈5.88×10⁻⁶ eV，ν≈1420 MHz，λ≈21 cm</td><td class="fnote">§6.5，p.188；三重态与单态</td></tr>
'''
row_marker = '      <tr class="frow" data-ch="7"><td class="fname">立方势例子</td><td class="fml">W=(V<sub>0</sub>/4)[[1,0,0],[0,1,κ],[0,κ,1]]，κ=(8/3π)²≈0.7205</td><td class="fnote">§6.2，p.172；三重简并部分解除</td></tr>'
assert row_marker in s
s = s.replace(row_marker, row_marker + rows74, 1)

formula89 = r'''
<div class="fsheet">
  <h4 class="fgroup-h c4">第8章 含时微扰与辐射（教材 Ch.9，pp.222–241）</h4>
  <table class="tab">
    <thead><tr><th style="width:18%">名称</th><th style="width:52%">公式</th><th>要点 / 定位</th></tr></thead>
    <tbody>
      <tr class="frow" data-ch="8"><td class="fname">一阶跃迁振幅</td><td class="fml">c<sub>b</sub>¹(t)=−(i/ħ)∫₀ᵗ H′<sub>ba</sub>(t′)e<sup>iω<sub>ba</sub>t′</sup>dt′</td><td class="fnote">§9.1，p.222；初态 c<sub>a</sub>≈1</td></tr>
      <tr class="frow" data-ch="8"><td class="fname">正弦微扰共振</td><td class="fml">P<sub>a→b</sub>=(|V<sub>ba</sub>|²/ħ²)sin²[(ω<sub>ba</sub>−ω)t/2]/(ω<sub>ba</sub>−ω)²</td><td class="fnote">§9.1，p.225；ω≈ω<sub>ba</sub></td></tr>
      <tr class="frow" data-ch="8"><td class="fname">电偶极吸收/受激</td><td class="fml">R<sub>a→b</sub>=(π/3ε₀ħ²)|⟨b|e r|a⟩|²ρ(ω₀)</td><td class="fnote">§9.2，p.229；无规辐射</td></tr>
      <tr class="frow" data-ch="8"><td class="fname">Einstein 系数</td><td class="fml">B<sub>ab</sub>=B<sub>ba</sub>，A=(ħω³/π²c³)B<sub>ba</sub></td><td class="fnote">§9.3，p.232；有简并加 g 因子</td></tr>
      <tr class="frow" data-ch="8"><td class="fname">自发辐射率</td><td class="fml">A=(ω³/3πε₀ħc³)|⟨b|e r|a⟩|²，τ=1/A</td><td class="fnote">§9.3，p.234；A∝ω³</td></tr>
      <tr class="frow" data-ch="8"><td class="fname">电偶极选择定则</td><td class="fml">Δm=0,±1，Δl=±1；0→0 禁止</td><td class="fnote">§9.3，p.236；角动量对易子</td></tr>
    </tbody>
  </table>
</div>

<div class="fsheet">
  <h4 class="fgroup-h c4">第9章 散射（教材 Ch.11，pp.259–276）</h4>
  <table class="tab">
    <thead><tr><th style="width:18%">名称</th><th style="width:52%">公式</th><th>要点 / 定位</th></tr></thead>
    <tbody>
      <tr class="frow" data-ch="9"><td class="fname">散射振幅与截面</td><td class="fml">ψ∼A[e<sup>ikz</sup>+f(θ)e<sup>ikr</sup>/r]，D(θ)=|f(θ)|²，σ=∫D dΩ</td><td class="fnote">§11.2，p.259；远场定义</td></tr>
      <tr class="frow" data-ch="9"><td class="fname">分波展开</td><td class="fml">f(θ)=(1/k)Σ(2l+1)e<sup>iδ<sub>l</sub></sup>sinδ<sub>l</sub>P<sub>l</sub>(cosθ)</td><td class="fnote">§11.2，p.262；球对称势</td></tr>
      <tr class="frow" data-ch="9"><td class="fname">总截面</td><td class="fml">σ=(4π/k²)Σ(2l+1)sin²δ<sub>l</sub></td><td class="fnote">§11.2，p.264；低能只看 s 波</td></tr>
      <tr class="frow" data-ch="9"><td class="fname">相移振幅</td><td class="fml">S<sub>l</sub>=e<sup>2iδ<sub>l</sub></sup>，a<sub>l</sub>=(e<sup>2iδ<sub>l</sub></sup>−1)/(2ik)</td><td class="fnote">§11.3，p.266；无势 δ<sub>l</sub>=0</td></tr>
      <tr class="frow" data-ch="9"><td class="fname">一阶 Born</td><td class="fml">f(θ)=−(m/2πħ²)∫e<sup>−ik′·r</sup>V(r)e<sup>ik·r</sup>d³r</td><td class="fnote">§11.4，p.268；弱势/高能</td></tr>
      <tr class="frow" data-ch="9"><td class="fname">球对称 Born</td><td class="fml">f(θ)=−(2m/ħ²)∫V(r)sin(qr)/(qr)r²dr，q=2k sin(θ/2)</td><td class="fnote">§11.4，p.270；Yukawa/Rutherford</td></tr>
    </tbody>
  </table>
</div>
'''
exam_marker = "<!-- ══════════════ 考点 · 习题 ══════════════ -->"
assert exam_marker in s
s = s.replace(exam_marker, formula89 + "\n" + exam_marker, 1)

# ---------------------------------------------------------------- exam types
new_types = r'''
<div class="ex-type">
  <h4>类型 T1：塞曼效应与超精细结构 <span class="tag key">新增</span></h4>
  <div class="feat">识别特征：给外场 \(B\)，问能级分裂、\(g_J\)、弱场/强场/中间场，或问氢 21 cm 线。</div>
  <ul>
    <li>先判场强：\(B\ll B_{int}\) 用弱场 \(m_j,g_J\)；\(B\gg B_{int}\) 用 Paschen–Back \(m_l,m_s\)；中间场要矩阵对角化。</li>
    <li>弱场：\(E_Z^1=\mu_Bg_JB m_j\)，Landé 因子要会写；强场：\(\Delta E=\mu_BB(m_l+2m_s)\)。</li>
    <li>超精细：质子磁矩 + 电子磁矩的接触/偶极作用；氢基态看 \(S_e\cdot S_p\) 的三重态/单态，21 cm 线。</li>
    <li>代表题：课件 7-4 p02–p06、7-5 p02–p04；教材 §6.4–§6.5。</li>
    <li><b>易错</b>：弱场公式套强场；把超精细当精细；忘记电子磁矩的负号；把 \(g_p\) 当 2。</li>
  </ul>
</div>

<div class="ex-type">
  <h4>类型 T2：含时微扰与辐射跃迁 <span class="tag key">新增</span></h4>
  <div class="feat">识别特征：\(H'(t)\) 显含时间；求跃迁振幅/概率、共振、吸收/受激/自发辐射率。</div>
  <ul>
    <li>标准步骤：展开 \(c_n(t)\) → 一阶振幅 \(c_b^{(1)}\propto\int H'_{ba}e^{iω_{ba}t}dt\) → 取模平方。</li>
    <li>正弦微扰：共振 \(\omega\approx\omega_{ba}\)；非共振项可丢；概率含 \(\sin^2(\Delta\omega t/2)/\Delta\omega^2\)。</li>
    <li>辐射：无规场对角平均给 \(1/3\)；Einstein 关系 \(B_{ab}=B_{ba}\)、\(A\propto\omega^3B\)；选择定则。</li>
    <li>代表题：课件 8-1 p02–p08、8-2 p02–p05、8-3 p02–p09；教材 §9.1–§9.3。</li>
    <li><b>易错</b>：丢相位；把单色 \(t^2\) 与无规线性 \(t\) 混用；把吸收/受激/自发混为一谈；忘简并因子。</li>
  </ul>
</div>

<div class="ex-type">
  <h4>类型 T3：分波、相移与玻恩近似 <span class="tag key">新增</span></h4>
  <div class="feat">识别特征：球对称势散射、分波展开、相移、Yukawa/Coulomb/软球势、Born 近似。</div>
  <ul>
    <li>分波：\(f(\theta)=\frac1k\sum(2l+1)e^{iδ_l}\sinδ_lP_l\)；\(\sigma=\frac{4π}{k²}\sum(2l+1)\sin²δ_l\)。</li>
    <li>低能只留 \(l=0\)：硬球 \(\sigma≈4πa²\)；Born 球对称积分先写 \(q=2k\sin(\theta/2)\)。</li>
    <li>Born：弱势/高能；Yukawa 的 Fourier 变换 \(1/(q²+\mu²)\)；软球低能 \(f\propto V_0a³\)。</li>
    <li>代表题：课件 9-2 p02–p06、9-3 p02–p04、9-4 p02–p14；教材 §11.2–§11.4。</li>
    <li><b>易错</b>：漏 \(2l+1\)；把微分截面当总截面；Born 用在强 Coulomb 低能；\(q\) 写成 \(k\)。</li>
  </ul>
</div>
'''
quiz_marker = "<!-- ══════════════ 新增章节自测 ══════════════ -->"
assert quiz_marker in s
s = s.replace(quiz_marker, new_types + "\n" + quiz_marker, 1)

# ---------------------------------------------------------------- quiz header and groups
s = s.replace("5 组 · 20 题 · 先做再展开答案", "8 组 · 32 题 · 先做再展开答案", 1)
s = s.replace(
    "题目覆盖这次新增的 §4.4、第 5 章与第 7 章微扰；计算题以“会列式、会判断符号”为主，不追求复杂数值。",
    "题目覆盖 §4.4、第 5 章、第 7 章微扰、第 8 章含时微扰与辐射、第 9 章散射；计算题以“会列式、会判断符号”为主，不追求复杂数值。",
    1,
)

quiz_new = r'''
<h4 class="qgroup">六、塞曼效应与超精细结构（§7.4–7.5）</h4>

<details class="q-card">
  <summary>Q1　弱场 Zeeman 的好量子数是什么？能级移位公式是什么？</summary>
  <div class="q-answer">
    <p>好量子数 \(n,l,j,m_j\)，\[ E_Z^1=\mu_Bg_JBm_j, \] \[ g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}. \]</p>
  </div>
</details>

<details class="q-card">
  <summary>Q2　强场 Paschen–Back 时为什么用 \(m_l+2m_s\)，而不是 \(m_j\)？</summary>
  <div class="q-answer">
    <p>强场大于自旋–轨道场，\(\mathbf L,\mathbf S\) 分别与外场耦合，\(L_z,S_z\) 成为好量子数；能量移位是 \(\mu_BB(m_l+2m_s)\)。弱场时 \(J\) 才是好量子数，才用 \(g_Jm_j\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q3　氢基态超精细分裂为什么对应 21 cm？</summary>
  <div class="q-answer">
    <p>氢基态 \(l=0\)，电子与质子自旋耦合，总自旋 \(S=1\) 与 \(S=0\) 能量略不同；接触项给出 \(\Delta E\approx5.9\times10^{-6}\,\mathrm{eV}\)，所以 \(\nu=\Delta E/h\approx1420\,\mathrm{MHz}\)，\(\lambda=c/\nu\approx21\,\mathrm{cm}\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q4　超精细结构和精细结构有什么不同？</summary>
  <div class="q-answer">
    <p>精细结构来自电子自旋–轨道耦合（同电子）；超精细来自电子与原子核磁矩耦合（质子自旋）。后者能量约小 \(m_e/m_p\) 倍。</p>
  </div>
</details>

<h4 class="qgroup">七、含时微扰与辐射（第8章）</h4>

<details class="q-card">
  <summary>Q1　一阶含时跃迁振幅的公式是什么？出现 \(e^{i\omega_{ba}t}\) 的原因？</summary>
  <div class="q-answer">
    <p>\[ c_b^{(1)}(t)=-\frac{i}{\hbar}\int_0^tH'_{ba}(t')e^{i\omega_{ba}t'}dt'. \]</p>
    <p>因为 \(\Psi(t)=\sum c_n(t)e^{-iE_nt/\hbar}|n\rangle\)，把 \(e^{-iE_bt/\hbar}\) 与 \(e^{-iE_at/\hbar}\) 合到积分里，就出现能量差相位 \(\omega_{ba}=(E_b-E_a)/\hbar\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q2　正弦微扰共振时，跃迁概率为什么是 \(t^2\) 型？</summary>
  <div class="q-answer">
    <p>\[ P_{a\to b}\propto \frac{\sin^2[(\omega_{ba}-\omega)t/2]}{(\omega_{ba}-\omega)^2}. \]</p>
    <p>当 \(\omega=\omega_{ba}\) 时，分子 \(\sim(\Delta\omega t/2)^2\)，分母 \(\sim(\Delta\omega)^2\)，极限正比于 \(t^2\)；这是相干驱动，长时间后一阶近似失效。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q3　Einstein 系数 \(A,B\) 的关系是什么？\(A\) 为什么正比于 \(\omega^3\)？</summary>
  <div class="q-answer">
    <p>\[ B_{ab}=B_{ba},\qquad A=\frac{\hbar\omega^3}{\pi^2c^3}B_{ba}. \]</p>
    <p>把 A、B 代入热平衡速率方程，与 Planck 黑体谱比较；最高次 \(\omega^3\) 项给出 A 与 B 的关系。\(A\propto\omega^3\) 使高能级寿命更短。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q4　电偶极跃迁的选择定则是什么？</summary>
  <div class="q-answer">
    <p>\[ \Delta m=0,\pm1,\qquad \Delta l=\pm1. \]</p>
    <p>\(l=0\) 与 \(l=0\) 之间的 \(\Delta l=0\) 电偶极跃迁禁止。选择定则来自 \([L_z,z]\)、\([L^2,z]\) 等对易子的矩阵元条件。</p>
  </div>
</details>

<h4 class="qgroup">八、散射（第9章）</h4>

<details class="q-card">
  <summary>Q1　分波展开下 \(f(\theta)\) 和 \(\sigma\) 怎么写？</summary>
  <div class="q-answer">
    <p>\[ f(\theta)=\frac1k\sum_l(2l+1)e^{i\delta_l}\sin\delta_lP_l(\cos\theta), \] \[ \sigma=\frac{4\pi}{k^2}\sum_l(2l+1)\sin^2\delta_l. \]</p>
    <p>\(D(\theta)=|f(\theta)|^2\) 是微分截面；\(2l+1\) 来自平面波的分波权重。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q2　相移 \(\delta_l\) 的物理意义是什么？无势时为什么为零？</summary>
  <div class="q-answer">
    <p>相移是每个分波相对无势解在远场多出的相位；无势时径向解就是自由解，所以 \(\delta_l=0\)。势场只改变相位，不改变入射振幅。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q3　一阶 Born 近似的适用条件和基本公式是什么？</summary>
  <div class="q-answer">
    <p>适用：势足够弱或入射能量足够高，使散射波对势场的二次作用可忽略。</p>
    <p>\[ f(\theta)=-\frac{m}{2\pi\hbar^2}\int e^{-i\mathbf k'\cdot\mathbf r'}V(\mathbf r')e^{i\mathbf k\cdot\mathbf r'}d^3r'. \]</p>
    <p>球对称时 \(f=-\frac{2m}{\hbar^2}\int V(r)\sin(qr)/(qr)r^2dr\)，\(q=2k\sin(\theta/2)\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q4　Yukawa 势的 Born 振幅为什么是 \(1/(q^2+\mu^2)\)？低能软球为什么 \(f\propto a^3\)？</summary>
  <div class="q-answer">
    <p>\(e^{-\mu r}/r\) 的三维 Fourier 变换是 \(4\pi/(q^2+\mu^2)\)，于是 \(f=-2m\beta/[\hbar^2(q^2+\mu^2)]\)。</p>
    <p>低能 \(q\to0\)，球对称积分 \(\int_0^a V(r)r^2dr\propto V_0a^3\)，所以 \(f\propto V_0a^3\)，\(\sigma\propto a^6\)。</p>
  </div>
</details>
'''
idx = s.rfind("</details>\n\n</main>")
assert idx >= 0
s = s[:idx] + "</details>\n" + quiz_new + "\n</main>" + s[idx + len("</details>\n\n</main>"):]

P.write_text(s, encoding="utf-8", newline="\n")
print("written", len(s))
