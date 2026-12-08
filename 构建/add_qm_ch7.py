# -*- coding: utf-8 -*-
"""Add QM chapter 7 (non-degenerate / degenerate perturbation) to outline_qm.html."""
from pathlib import Path

P = Path(r"F:\物理复习提纲合集\程序\resources\app\renderer\outline_qm.html")
s = P.read_text(encoding="utf-8")

# ---------------------------------------------------------------- title / hero / sidebar / footer
s = s.replace("量子力学 · 复习提纲（第1–5章）", "量子力学 · 复习提纲（第1–5、7章）", 1)
s = s.replace(
    "第4章 三维空间中的量子力学 &nbsp;·&nbsp; 第5章 全同粒子</p>",
    "第4章 三维空间中的量子力学 &nbsp;·&nbsp; 第5章 全同粒子 &nbsp;·&nbsp; 第7章 微扰理论</p>",
    1,
)
s = s.replace(
    '  <a href="#s53">5.3 固体</a>\n  <div class="side-h">速查 · 考点</div>',
    '  <a href="#s53">5.3 固体</a>\n'
    '  <div class="side-h">CH.7 微扰理论</div>\n'
    '  <a href="#s71">7.1 非简并微扰</a>\n'
    '  <a href="#s72">7.2 简并微扰</a>\n'
    '  <div class="side-h">速查 · 考点</div>',
    1,
)
s = s.replace("📚 作业与题解 · 六份", "📚 作业与题解 · 十份", 2)
s = s.replace(
    "Griffiths《量子力学概论》第二版（中译本）· 课件范围：绪论、概率论与第 1–5 章",
    "Griffiths《量子力学概论》第二版（中译本）· 课件范围：绪论、概率论与第 1–5、7 章",
    1,
)

# ---------------------------------------------------------------- chapter cards
cards = r'''
<!-- ══════════════ 第7章 微扰理论 ══════════════ -->
<div class="chap" id="ch7" style="background:linear-gradient(135deg,#eef8ff,#f8fcff);color:#315d8a">
  <span class="cn">CH.7</span> 微扰理论
  <span class="cm">2 节 · 非简并与简并微扰</span>
</div>

<article class="card c4" id="s71">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§7.1</span>
    <h3>非简并微扰论：一阶与二阶 <span class="tag">课件 7-1</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="176" data-end="179" data-printed="164–167" href="#" title="原书 §6.1，pp.164–167（PDF 第 176–179 页）">原书 §6.1，pp.164–167</a>
      <span class="dot">·</span>
      <span class="src">课件 7-1（p02–p09）</span>
    </div>

    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>系统原来的哈密顿量 \(H^0\) 已经解出，能级 \(E_n^0\)、波函数 \(|n^0\rangle\) 都知道；现在加一个很小的微扰 \(\lambda H'\)。微扰论不是“重新解一遍”，而是把原解当作起点，逐级修正：能量先修正一阶，再修正二阶；波函数也逐级混入别的态。</p>
      <p>适用前提是<b>非简并</b>：要修正的那个能级 \(E_n^0\) 不能和别的能级重合，否则分母 \(E_n^0-E_m^0\) 会出现零，必须改用简并微扰（§7.2）。</p>
    </div>

    <div class="blk b-key">
      <h4>三条主公式</h4>
      <div class="concl">
        <p>把微扰写成 \(\lambda H'\)，按 \(\lambda\) 的幂次展开：</p>
        \[
          H=H^0+\lambda H',\qquad
          E_n=E_n^0+\lambda E_n^1+\lambda^2E_n^2+\cdots,\qquad
          |n\rangle=|n^0\rangle+\lambda|n^1\rangle+\cdots
        \]
        <p>一阶能量：</p>
        \[
          \boxed{E_n^1=\langle n^0|H'|n^0\rangle}
        \]
        <p>一阶波函数：</p>
        \[
          |n^1\rangle=\sum_{m\ne n}
          \frac{\langle m^0|H'|n^0\rangle}{E_n^0-E_m^0}|m^0\rangle
        \]
        <p>二阶能量：</p>
        \[
          \boxed{
          E_n^2=\sum_{m\ne n}
          \frac{|\langle m^0|H'|n^0\rangle|^2}{E_n^0-E_m^0}
          }
        \]
      </div>
    </div>

    <details class="blk b-deriv" data-hint="先展开，再按 λ 的阶数比较">
      <summary>推导脉络：三条公式是怎么来的</summary>
      <div class="dbody">
        <ol>
          <li><b>代入并展开</b>：把 \(H=H^0+\lambda H'\)、\(E_n\)、\(|n\rangle\) 的级数代入 \(H|n\rangle=E_n|n\rangle\)。</li>
          <li><b>零阶</b>：得到原来的方程 \(H^0|n^0\rangle=E_n^0|n^0\rangle\)，自动满足。</li>
          <li><b>一阶</b>：
            \[
              H^0|n^1\rangle+H'|n^0\rangle
              =E_n^0|n^1\rangle+E_n^1|n^0\rangle.
            \]
            两边左乘 \(\langle n^0|\)，利用 \(\langle n^0|H^0=\langle n^0|E_n^0\) 和归一化 \(\langle n^0|n^0\rangle=1\)，得到
            \[
              E_n^1=\langle n^0|H'|n^0\rangle.
            \]
          </li>
          <li><b>求一阶波函数</b>：把 \(|n^1\rangle\) 在 \(\{|m^0\rangle\}\) 上展开，左乘 \(\langle m^0|\)（\(m\ne n\)），得到
            \[
              (E_n^0-E_m^0)\langle m^0|n^1\rangle
              =\langle m^0|H'|n^0\rangle,
            \]
            所以系数就是上面的分式。</li>
          <li><b>二阶能量</b>：比较 \(\lambda^2\) 阶，左乘 \(\langle n^0|\)，会得到
            \[
              E_n^2=\langle n^0|H'|n^1\rangle.
            \]
            代入一阶波函数即得二阶公式。这里用到 \(\langle n^0|n^1\rangle=0\)（可选相位使一阶修正与零阶态正交）。</li>
        </ol>
      </div>
    </details>

    <div class="blk b-key">
      <h4>课件里的两个方势阱例子</h4>
      <div class="concl">
        <p>一维无限深势阱 \(0\lt x\lt a\)：</p>
        \[
          \psi_n^0(x)=\sqrt{\frac2a}\sin\frac{n\pi x}{a},
          \qquad
          E_n^0=\frac{n^2\pi^2\hbar^2}{2ma^2}.
        \]
        <p><b>例 1：整个势阱底部抬高 \(V_0\)。</b> 微扰 \(H'=V_0\) 在阱内处处相同，所以</p>
        \[
          E_n^1=\langle n|V_0|n\rangle
          =V_0\langle n|n\rangle=V_0.
        \]
        <p>所有能级整体平移 \(V_0\)，能级差不变；波函数也不变。</p>
        <p><b>例 2：只把左半边 \(0\lt x\lt a/2\) 抬高 \(V_0\)。</b></p>
        \[
          E_n^1
          =V_0\int_0^{a/2}|\psi_n^0(x)|^2dx
          =V_0\cdot\frac12
          =\frac{V_0}{2}.
        \]
        <p>因为 \(\sin^2(n\pi x/a)\) 在任意半个周期上的积分都等于 \(a/4\)，乘 \(2/a\) 得 \(1/2\)，与 \(n\) 无关。</p>
      </div>
    </div>

    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>一阶能量只取对角元</b>：\(E_n^1=\langle n|H'|n\rangle\)，不是 \(\langle n|H'|m\rangle\)；后者进入波函数修正和二阶能量。</li>
        <li><b>分母不能为零</b>：如果 \(E_m^0=E_n^0\)，非简并公式失效，必须用简并微扰。</li>
        <li><b>一阶波函数不归一化</b>：\(|n^1\rangle\) 是修正量，不是新的归一化态；通常取 \(\langle n^0|n^1\rangle=0\)。</li>
        <li><b>二阶能量的符号</b>：基态 \(E_0^0-E_m^0\lt0\)，而分子为正，所以基态二阶修正一般为负；不要漏掉分母的负号。</li>
        <li><b>常数平移不改变物理</b>：整体加常数只改能量零点，不改能级差和波函数。</li>
      </ul>
    </div>

    <div class="blk b-key">
      <h4>代表题</h4>
      <ul>
        <li>给 \(H'\) 和 \(H^0\) 的本征态，求 \(E_n^1\)、\(|n^1\rangle\)、\(E_n^2\)。</li>
        <li>无限深势阱：整体抬高 / 半边上抬 / 局部势，求一级修正。</li>
        <li>谐振子加 \(x\)、\(x^2\) 或 \(x^3\) 微扰，判断哪些矩阵元为零。</li>
        <li>配套作业：<a href="qm_perturbation_hw_solutions.html">微扰作业 4 题详解 ↗</a>（第 1、4 题）。</li>
      </ul>
    </div>
  </div>
</article>

<article class="card c4" id="s72">
  <div class="chead" onclick="foldCard(event,this)">
    <span class="secnum">§7.2</span>
    <h3>简并微扰论：W 矩阵与好态 <span class="tag">课件 7-2</span></h3>
    <div class="mark" onclick="markDone(event,this)">✓</div>
    <span class="caret">▼</span>
  </div>
  <div class="cbody">
    <div class="meta">
      <a class="loc" data-doc="book" data-page="180" data-end="185" data-printed="168–173" href="#" title="原书 §6.2，pp.168–173（PDF 第 180–185 页）">原书 §6.2，pp.168–173</a>
      <span class="dot">·</span>
      <span class="src">课件 7-2（p02–p09）</span>
    </div>

    <div class="blk b-img">
      <h4>物理图像</h4>
      <p>若 \(E_a^0=E_b^0\)，非简并公式的分母 \(E_n^0-E_m^0\) 为零，微扰会强烈混合这两个态。正确的做法不是直接套公式，而是<b>只在简并子空间里</b>先把微扰矩阵 \(W\) 写出来，对角化它；得到的本征值就是一级修正，本征矢就是“好”的零级波函数。</p>
      <p>简并微扰的核心问题是：<b>在简并子空间里，哪一组基才是微扰真正喜欢的那一组？</b></p>
    </div>

    <div class="blk b-key">
      <h4>W 矩阵与久期方程</h4>
      <div class="concl">
        <p>设简并子空间的基为 \(|i^0\rangle\)，定义</p>
        \[
          W_{ij}=\langle i^0|H'|j^0\rangle.
        \]
        <p>把一阶修正态写成 \(|\psi\rangle=\sum_i c_i|i^0\rangle\)，代入一阶方程，得到</p>
        \[
          W\mathbf c=E^1\mathbf c,
          \qquad
          \boxed{\det(W-E^1 I)=0}.
        \]
        <p>这就是久期方程；本征值 \(E^1\) 是一级能量修正，本征矢给出好态。</p>
        <p>二重简并时：</p>
        \[
          W=
          \begin{pmatrix}
            W_{aa}&W_{ab}\\
            W_{ba}&W_{bb}
          \end{pmatrix},
          \qquad
          \boxed{
          E_\pm^1=\frac12\left[
          W_{aa}+W_{bb}
          \pm\sqrt{(W_{aa}-W_{bb})^2+4|W_{ab}|^2}
          \right]
          }
        \]
      </div>
    </div>

    <details class="blk b-deriv" data-hint="先看 W 是否已经对角，再决定是否要解久期方程">
      <summary>推导脉络：从两个简并态到 W 矩阵</summary>
      <div class="dbody">
        <ol>
          <li><b>写试探态</b>：\(|\psi^0\rangle=\alpha|a^0\rangle+\beta|b^0\rangle\)。</li>
          <li><b>一阶方程</b>：
            \[
              H^0|\psi^1\rangle+H'|\psi^0\rangle
              =E^0|\psi^1\rangle+E^1|\psi^0\rangle.
            \]
          </li>
          <li><b>左乘 \(\langle a^0|,\langle b^0|\)</b>：
            \[
              \alpha W_{aa}+\beta W_{ab}=\alpha E^1,
            \]
            \[
              \alpha W_{ba}+\beta W_{bb}=\beta E^1.
            \]
            写成矩阵就是 \(W\mathbf c=E^1\mathbf c\)。</li>
          <li><b>有非零解的条件</b>：系数行列式为零，\(\det(W-E^1I)=0\)。</li>
          <li><b>解出本征值</b>：二重简并时解二次方程，得到上面的 \(E_\pm^1\)；把本征值代回，得到 \(\alpha,\beta\)，即好态。</li>
        </ol>
      </div>
    </details>

    <div class="blk b-key">
      <h4>好态定理：什么时候 \(W_{ab}=0\)？</h4>
      <div class="concl">
        <p>若存在一个厄密算符 \(A\)，同时与 \(H^0,H'\) 对易，并且</p>
        \[
          A|a^0\rangle=\mu|a^0\rangle,\qquad
          A|b^0\rangle=\nu|b^0\rangle,\qquad
          \mu\ne\nu,
        \]
        <p>则</p>
        \[
          \boxed{W_{ab}=0}.
        \]
        <p>也就是说，\(|a^0\rangle,|b^0\rangle\) 已经是“好”的零级基，简并微扰矩阵自动对角，不需要再解久期方程。</p>
        <p><b>证明</b>：由 \([A,H']=0\)，</p>
        \[
          0=\langle a^0|[A,H']|b^0\rangle
          =(\mu-\nu)\langle a^0|H'|b^0\rangle
          =(\mu-\nu)W_{ab}.
        \]
        <p>因为 \(\mu\ne\nu\)，所以 \(W_{ab}=0\)。</p>
      </div>
    </div>

    <div class="blk b-key">
      <h4>课件例子：三维立方势阱的三重简并</h4>
      <div class="concl">
        <p>边长 \(a\) 的三维无限深立方势阱：</p>
        \[
          \psi_{n_xn_yn_z}^0
          =\left(\frac2a\right)^{3/2}
          \sin\frac{n_x\pi x}{a}
          \sin\frac{n_y\pi y}{a}
          \sin\frac{n_z\pi z}{a},
        \]
        \[
          E_{n_xn_yn_z}^0
          =\frac{\pi^2\hbar^2}{2ma^2}
          (n_x^2+n_y^2+n_z^2).
        \]
        <p>第一激发态 \((211),(121),(112)\) 三重简并。设微扰</p>
        \[
          H'=
          \begin{cases}
            V_0,&0\lt x\lt a/2,\ 0\lt y\lt a/2,\\
            0,&\text{其他区域},
          \end{cases}
        \]
        <p>即只把 \(xy\) 平面左前四分之一柱体抬高，\(z\) 方向不受影响。</p>
        <p>取基 \(|a\rangle=\psi_{112},|b\rangle=\psi_{121},|c\rangle=\psi_{211}\)。计算得到</p>
        \[
          W=\frac{V_0}{4}
          \begin{pmatrix}
            1&0&0\\
            0&1&\kappa\\
            0&\kappa&1
          \end{pmatrix},
          \qquad
          \kappa=\left(\frac{8}{3\pi}\right)^2\approx0.7205.
        \]
        <p>本征值：</p>
        \[
          E^1=\frac{V_0}{4},\quad
          \frac{V_0}{4}(1+\kappa),\quad
          \frac{V_0}{4}(1-\kappa).
        \]
        <p>好态：</p>
        \[
          \psi_a^0=\psi_{112},\qquad
          \psi_\pm^0=\frac{1}{\sqrt2}(\psi_{121}\pm\psi_{211}).
        \]
        <p>基态 \(111\) 非简并，一级修正为</p>
        \[
          E_{111}^1=\frac{V_0}{4}.
        \]
      </div>
    </div>

    <div class="blk b-warn">
      <h4>易错点</h4>
      <ul>
        <li><b>不能只取 \(W\) 的对角元</b>：简并子空间里非对角元 \(W_{ab}\) 可能很大，必须对角化整个 \(W\)。</li>
        <li><b>简并可能只被部分解除</b>：三重简并可能分成二重 + 一重，甚至完全不 split；要看 \(W\) 的本征值。</li>
        <li><b>“好态”不是随便选的</b>：要选使 \(W\) 对角的那组基；若 \(W\) 已经对角，原基就是好态。</li>
        <li><b>\(W\) 必须厄密</b>：\(W_{ij}=\langle i|H'|j\rangle\)，所以 \(W_{ji}=W_{ij}^*\)；不要漏共轭。</li>
        <li><b>一阶波函数要小心</b>：简并子空间内的混合已由好态处理；子空间外的一阶修正才用非简并公式。</li>
        <li><b>例子的 \(\kappa\) 因子</b>：\(W_{bc}=\frac{V_0}{4}\kappa\)，\(\kappa=(8/3\pi)^2\)；不要把它和 \(16/(9\pi^2)\) 混成同一个数。</li>
      </ul>
    </div>

    <div class="blk b-key">
      <h4>代表题</h4>
      <ul>
        <li>给二重简并的 \(W_{aa},W_{bb},W_{ab}\)，求 \(E_\pm^1\) 和好态。</li>
        <li>三维立方势阱：第一激发态三重简并，写 \(W\) 并求一级修正。</li>
        <li>利用对称性/好量子数证明某些 \(W_{ij}=0\)。</li>
        <li>配套作业：<a href="qm_perturbation_hw_solutions.html">微扰作业 4 题详解 ↗</a>（第 1、2 题）。</li>
      </ul>
    </div>
  </div>
</article>
'''

marker = "</article>\n\n<!-- ══════════════ 公式速查 ══════════════ -->"
assert marker in s, "cards marker missing"
s = s.replace(marker, "</article>\n" + cards + "\n<!-- ══════════════ 公式速查 ══════════════ -->", 1)

# ---------------------------------------------------------------- formula table
formula_group = r'''
<div class="fsheet">
  <h4 class="fgroup-h c4">第7章 微扰理论（教材 Ch.6，pp.164–173）</h4>
  <table class="tab">
    <thead><tr><th style="width:18%">名称</th><th style="width:52%">公式</th><th>要点 / 定位</th></tr></thead>
    <tbody>
      <tr class="frow" data-ch="7"><td class="fname">微扰展开</td><td class="fml">H=H⁰+λH′，E<sub>n</sub>=E<sub>n</sub>⁰+λE<sub>n</sub>¹+λ²E<sub>n</sub>²+…，|n⟩=|n⁰⟩+λ|n¹⟩+…</td><td class="fnote">§6.1，p.164；λ 只是记账参数</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">一阶能量</td><td class="fml">E<sub>n</sub>¹=⟨n⁰|H′|n⁰⟩</td><td class="fnote">§6.1，p.165；非简并</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">一阶波函数</td><td class="fml">|n¹⟩=Σ<sub>m≠n</sub>⟨m⁰|H′|n⁰⟩/(E<sub>n</sub>⁰−E<sub>m</sub>⁰)·|m⁰⟩</td><td class="fnote">§6.1，p.166；分母不能为零</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">二阶能量</td><td class="fml">E<sub>n</sub>²=Σ<sub>m≠n</sub>|⟨m⁰|H′|n⁰⟩|²/(E<sub>n</sub>⁰−E<sub>m</sub>⁰)</td><td class="fnote">§6.1，p.167；基态二阶修正通常为负</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">简并 W 矩阵</td><td class="fml">W<sub>ij</sub>=⟨i⁰|H′|j⁰⟩，Wc=E¹c，det(W−E¹I)=0</td><td class="fnote">§6.2，p.168；只在简并子空间内</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">二重简并</td><td class="fml">E<sub>±</sub>¹=½[W<sub>aa</sub>+W<sub>bb</sub>±√((W<sub>aa</sub>−W<sub>bb</sub>)²+4|W<sub>ab</sub>|²)]</td><td class="fnote">§6.2，p.169；本征矢给好态</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">好态定理</td><td class="fml">[A,H⁰]=[A,H′]=0，A|a⟩=μ|a⟩，A|b⟩=ν|b⟩，μ≠ν ⇒ W<sub>ab</sub>=0</td><td class="fnote">§6.2，p.170；对称性可预先对角化</td></tr>
      <tr class="frow" data-ch="7"><td class="fname">立方势例子</td><td class="fml">W=(V<sub>0</sub>/4)[[1,0,0],[0,1,κ],[0,κ,1]]，κ=(8/3π)²≈0.7205</td><td class="fnote">§6.2，p.172；三重简并部分解除</td></tr>
    </tbody>
  </table>
</div>
'''

tail_marker = '''      <tr class="frow" data-ch="5"><td class="fname">总能量与简并压</td><td class="fml">E<sub>tot</sub>=3NE<sub>F</sub>/5，P=2E<sub>tot</sub>/3V=(2/5)ρE<sub>F</sub></td><td class="fnote">§5.3.1，p.148；零温压力来自泡利原理</td></tr>
    </tbody>
  </table>
</div>
'''
assert tail_marker in s, "formula tail missing"
s = s.replace(tail_marker, tail_marker + formula_group, 1)

# ---------------------------------------------------------------- exam types
exam_types = r'''
<div class="ex-type">
  <h4>类型 Q1：非简并微扰 <span class="tag key">新增</span></h4>
  <div class="feat">识别特征：给 \(H^0\) 的能级/本征态和一个小的 \(H'\)，能级不简并；求和求一级、二级能量或一阶波函数。</div>
  <ul>
    <li>标准步骤：确认非简并 → 算 \(E_n^1=\langle n|H'|n\rangle\) → 需要时算 \(|n^1\rangle\) → 再算 \(E_n^2\)。</li>
    <li>关键分母：\(E_n^0-E_m^0\)；只要出现零分母，就说明这里不能用非简并公式。</li>
    <li>代表题：教材 §6.1 节末；课件 7-1 p04–p09；<a href="qm_perturbation_hw_solutions.html">微扰作业 4 题详解</a>第 1、4 题。</li>
    <li><b>易错</b>：把 \(H'\) 的矩阵元全算成对角；忘记 \(m\ne n\)；二阶能量漏绝对值平方；常数平移误以为会改变能级差。</li>
  </ul>
</div>

<div class="ex-type">
  <h4>类型 Q2：简并微扰与好态 <span class="tag key">新增</span></h4>
  <div class="feat">识别特征：能级简并；给微扰后问“一级修正”“能级如何分裂”“好态是什么”。</div>
  <ul>
    <li>标准步骤：圈定简并子空间 → 写全 \(W_{ij}\) → 解 \(\det(W-E^1I)=0\) → 本征矢给好态。</li>
    <li>对称性捷径：找与 \(H^0,H'\) 都对易的厄密算符 \(A\)；若两个态 \(A\) 的本征值不同，则 \(W_{ab}=0\)。</li>
    <li>代表题：教材 §6.2 节末；课件 7-2 p03–p09；<a href="qm_perturbation_hw_solutions.html">微扰作业 4 题详解</a>第 1、2 题。</li>
    <li><b>易错</b>：只取对角元；忘记非对角元；把“简并解除”当成一定完全解除；好态不归一化。</li>
  </ul>
</div>
'''

exam_marker = "<!-- ══════════════ 新增章节自测 ══════════════ -->"
assert exam_marker in s
s = s.replace(exam_marker, exam_types + "\n" + exam_marker, 1)

# ---------------------------------------------------------------- quiz header + group
s = s.replace("4 组 · 16 题 · 先做再展开答案", "5 组 · 20 题 · 先做再展开答案", 1)
s = s.replace(
    "题目只覆盖这次新增的 §4.4 与第 5 章；计算题以“会列式、会判断符号”为主，不追求复杂数值。",
    "题目覆盖这次新增的 §4.4、第 5 章与第 7 章微扰；计算题以“会列式、会判断符号”为主，不追求复杂数值。",
    1,
)

quiz_group = r'''
<h4 class="qgroup">五、微扰理论（第7章）</h4>

<details class="q-card">
  <summary>Q1　非简并微扰的一阶能量公式是什么？为什么简并时不能直接套？</summary>
  <div class="q-answer">
    <p>\[ E_n^1=\langle n^0|H'|n^0\rangle. \]</p>
    <p>简并时，微扰会把简并子空间内的态混合；非简并公式中的分母 \(E_n^0-E_m^0\) 出现零，必须改为在简并子空间内对角化 \(W_{ij}=\langle i|H'|j\rangle\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q2　二重简并，\(W_{aa}=W_{bb}=0\)，\(W_{ab}=V\)。一级修正和好态是什么？</summary>
  <div class="q-answer">
    <p>\[ W=\begin{pmatrix}0&V\\V&0\end{pmatrix},\qquad E_\pm^1=\pm V. \]</p>
    <p>好态：\[ |\pm\rangle=\frac{1}{\sqrt2}(|a\rangle\pm|b\rangle). \]</p>
    <p>简并被完全解除，分裂宽度 \(2|V|\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q3　三维立方势阱第一激发态三重简并，微扰只加在 \(0\lt x\lt a/2,0\lt y\lt a/2\)。为什么不能只取 \(W\) 的对角元？</summary>
  <div class="q-answer">
    <p>因为三个波函数在微扰区域内有非零重叠，\(W_{bc}\ne0\)。只取对角元会漏掉混合；必须对角化整个 \(W\)。</p>
    <p>本题 \(W=\frac{V_0}{4}\begin{pmatrix}1&0&0\\0&1&\kappa\\0&\kappa&1\end{pmatrix}\)，本征值为 \(\frac{V_0}{4},\frac{V_0}{4}(1+\kappa),\frac{V_0}{4}(1-\kappa)\)。</p>
  </div>
</details>

<details class="q-card">
  <summary>Q4　二阶能量公式的分母是什么？为什么基态的二阶修正通常是负的？</summary>
  <div class="q-answer">
    <p>\[ E_n^2=\sum_{m\ne n}\frac{|\langle m|H'|n\rangle|^2}{E_n^0-E_m^0}. \]</p>
    <p>对基态，\(E_n^0\lt E_m^0\)，分母为负，分子非负，所以每一项都 \(\le0\)，总和为负。物理上，微扰使基态“避开”激发态，能量被压低。</p>
  </div>
</details>
'''

# insert before the final </main>
idx = s.rfind("</details>\n\n</main>")
assert idx >= 0, "quiz end marker missing"
s = s[:idx] + "</details>\n" + quiz_group + "\n</main>" + s[idx + len("</details>\n\n</main>"):]

with open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write(s)
print("written", P, len(s))
