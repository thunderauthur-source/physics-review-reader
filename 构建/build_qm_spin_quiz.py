# -*- coding: utf-8 -*-
"""Build the 8-question spin quiz worked-solutions page."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_spin_quiz_solutions.html"


def inline_katex(page: str) -> str:
    kdir = RENDER / "katex"
    css = (kdir / "katex.min.css").read_text(encoding="utf-8")
    for m in list(re.finditer(r"fonts/([^)]+\.woff2)", css)):
        name = m.group(1)
        f = kdir / "fonts" / name
        if not f.exists():
            continue
        b64 = base64.b64encode(f.read_bytes()).decode("ascii")
        css = css.replace("fonts/" + name, "data:font/woff2;base64," + b64)
    page = page.replace('<link rel="stylesheet" href="katex/katex.min.css">', "<style>" + css + "</style>", 1)
    page = page.replace('<script src="katex/katex.min.js"></script>', "<script>" + (kdir / "katex.min.js").read_text(encoding="utf-8") + "</script>", 1)
    page = page.replace('<script src="katex/contrib/auto-render.min.js"></script>', "<script>" + (kdir / "contrib" / "auto-render.min.js").read_text(encoding="utf-8") + "</script>", 1)
    return page


def card(num, title, tag, problem, idea, steps, result, pitfall):
    step_html = "".join(
        f'<li><div class="step-title">{t}</div><div class="step-body">{b}</div></li>'
        for t, b in steps
    )
    return f'''
<article class="qcard" id="q{num}">
  <div class="qhead">
    <div class="qnum">{num}</div>
    <h2>{title}</h2>
    <span class="tag">{tag}</span>
  </div>
  <div class="qbody">
    <div class="problem"><span class="problem-label">题目</span>{problem}</div>
    <div class="callout gold"><b>思路：</b>{idea}</div>
    <ol class="steps">{step_html}</ol>
    <div class="result"><span class="result-label">答案 / 结果</span>{result}</div>
    <div class="callout pink"><b>易错点：</b>{pitfall}</div>
  </div>
</article>
'''


body = r'''
<body>

<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_qm.html">量子力学</a><span>/</span>
      <span>自旋小测详解</span>
    </div>
    <p class="kicker">Quantum Mechanics · Spin Quiz</p>
    <h1>自旋小测 · 8 题详解</h1>
    <p class="sub">按“题目 → 思路 → 逐步推导 → 答案 → 易错点”整理。重点不是记选项，而是把自旋 1/2、泡利矩阵、自旋期望值与含时演化这四件事串起来。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="outline_qm.html">← 返回量子力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
    <div class="hero-meta">
      <span>8 题</span>
      <span>自旋 1/2 · 磁共振</span>
      <span>含完整推导</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="题目快速导航">
  <div class="quicknav-in">
    <span class="qn-label">自旋小测</span>
    <a class="qlink" href="#q1">1 三夸克自旋</a>
    <a class="qlink" href="#q2">2 旋量归一化</a>
    <a class="qlink" href="#q3">3 对易关系</a>
    <a class="qlink" href="#q4">4 Sz 期望</a>
    <a class="qlink" href="#q5">5 磁共振 H</a>
    <a class="qlink" href="#q6">6 经典电子球</a>
    <a class="qlink" href="#q7">7 一般旋量</a>
    <a class="qlink" href="#q8">8 振荡磁场</a>
  </div>
</nav>

<main class="page">
  <section class="intro panel" aria-labelledby="introTitle">
    <p class="eyebrow">Before You Start</p>
    <h2 id="introTitle">先记住四件事</h2>
    <div class="intro-grid">
      <div>
        <p>这份小测所有题都围绕自旋 \(1/2\)。先把下面四个公式放在手边：</p>
        <div class="mathbox">
          \[
            S_z=\frac{\hbar}{2}\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
            S_x=\frac{\hbar}{2}\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
            S_y=\frac{\hbar}{2}\begin{pmatrix}0&-i\\i&0\end{pmatrix}
          \]
          \[
            [S_i,S_j]=i\hbar\varepsilon_{ijk}S_k,\qquad
            S_x^2=S_y^2=S_z^2=\frac{\hbar^2}{4}I
          \]
        </div>
      </div>
      <div>
        <div class="notation"><b>旋量：</b>\(\chi=\binom ab=a\chi_++b\chi_-\)。归一化条件 \(|a|^2+|b|^2=1\)。</div>
        <div class="notation"><b>期望值：</b>\(\langle S_i\rangle=\chi^\dagger S_i\chi\)。先归一化再算。</div>
        <div class="notation"><b>测量概率：</b>把态按目标算符的本征态展开，系数模平方就是概率。</div>
        <div class="notation"><b>含时问题：</b>\(H(t)\) 显含时间时，不能套 \(e^{-iEt/\hbar}\)，要直接解 TDSE。</div>
      </div>
    </div>
  </section>

  __CARD1__
  __CARD2__
  __CARD3__
  __CARD4__
  __CARD5__
  __CARD6__
  __CARD7__
  __CARD8__
</main>

<footer class="foot">
  <span>量子力学 · 自旋小测 8 题详解</span>
  <span><a href="outline_qm.html">返回量子力学提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
</body>
</html>
'''

cards = {}

cards[1] = card(
    "1", "三个夸克组成的重子自旋", "角动量耦合",
    r'''<p>夸克自旋为 \(1/2\)。三个夸克结合成重子（如质子、中子），两个夸克（或一个夸克与一个反夸克）结合成介子。假设夸克处于基态，轨道角动量为零。重子的可能自旋为：</p>
    <p>A. \(3/2\) 或 \(1/2\)　　B. \(3/2\)　　C. \(1/2\)</p>''',
    r'''三个自旋 \(1/2\) 耦合，先两个合成，再和第三个合成。注意：三个自旋 \(1/2\) 不只给出 \(3/2\)，还会给出两个 \(1/2\) 多重态。''',
    [
        ("先耦合两个夸克", r'''<p>两个自旋 \(1/2\)：</p>
        \[
          \frac12\otimes\frac12=1\oplus0.
        \]
        <p>也就是三重态 \(s_{12}=1\) 和单态 \(s_{12}=0\)。</p>'''),
        ("再和第三个耦合", r'''<p>分别把 \(s_{12}=1\) 和 \(s_{12}=0\) 与 \(s_3=1/2\) 耦合：</p>
        \[
          1\otimes\frac12=\frac32\oplus\frac12,
        \]
        \[
          0\otimes\frac12=\frac12.
        \]
        <p>所以总自旋可能为 \(3/2\) 或 \(1/2\)。</p>'''),
        ("考虑轨道角动量", r'''<p>基态 \(L=0\)，总角动量 \(J=S\)。因此重子的自旋就是上述结果。</p>'''),
    ],
    r'''\[
      \boxed{s=\frac32\ \text{或}\ \frac12}
    \]
    <p>答案：<b>A</b>。质子、中子自旋 \(1/2\)；\(\Delta\) 重子自旋 \(3/2\)。</p>''',
    r'''<p>不要把“三个自旋 \(1/2\)”直接想成 \(3/2\)。三个自旋的直积分解是</p>
    \[
      \frac12\otimes\frac12\otimes\frac12
      =\frac32\oplus\frac12\oplus\frac12,
    \]
    <p>确实有 \(1/2\) 的可能。</p>''',
)

cards[2] = card(
    "2", "旋量的归一化与 \(\langle S_x\rangle\)", "泡利矩阵",
    r'''<p>一个粒子处于自旋态</p>
    \[
      \chi=A\binom{3i}{4}.
    \]
    <p>下列哪一项正确？</p>
    <p>A. \(A=1/5\)　　B. \(A=2/5\)　　C. \(\langle S_x\rangle=-12\hbar/25\)　　D. \(\langle S_x\rangle=-7\hbar/50\)</p>''',
    r'''先归一化定 \(A\)，再用 \(\langle S_x\rangle=\chi^\dagger S_x\chi\) 算期望值。不要看到复数就先把 \(i\) 丢掉。''',
    [
        ("归一化", r'''<p>\[
          |3i|^2+4^2=9+16=25.
        \]</p>
        <p>所以</p>
        \[
          |A|^2\cdot25=1
          \quad\Longrightarrow\quad
          |A|=\frac15.
        \]</p>
        <p>取正实数相位，\(A=1/5\)。</p>'''),
        ("写 \(S_x\)", r'''<p>\[
          S_x=\frac{\hbar}{2}
          \begin{pmatrix}0&1\\1&0\end{pmatrix}.
        \]</p>'''),
        ("计算期望值", r'''<p>令 \(a=3i/5,\ b=4/5\)：</p>
        \[
          \langle S_x\rangle
          =\frac{\hbar}{2}(a^*b+b^*a).
        \]
        \[
          a^*b=\left(-\frac{3i}{5}\right)\frac45=-\frac{12i}{25},
        \]
        \[
          b^*a=\frac45\cdot\frac{3i}{5}=\frac{12i}{25}.
        \]
        <p>两项相加为零。</p>'''),
    ],
    r'''\[
      \boxed{A=\frac15,\qquad \langle S_x\rangle=0}
    \]
    <p>答案：<b>A</b>。C、D 的负值都不对。</p>''',
    r'''<p>\(A\) 的相位可以任意，但模必须是 \(1/5\)。计算 \(\langle S_x\rangle\) 时，\(a^*b\) 与 \(b^*a\) 互为共轭，这里正好相消；不要只算一项。</p>''',
)

cards[3] = card(
    "3", "自旋矩阵的对易关系", "角动量代数",
    r'''<p>自旋矩阵</p>
    \[
      S_z=\frac{\hbar}{2}\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
      S_x=\frac{\hbar}{2}\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
      S_y=\frac{\hbar}{2}\begin{pmatrix}0&-i\\i&0\end{pmatrix}
    \]
    <p>满足角动量的对易关系。下列哪一项正确？</p>
    <p>A. \([S_x,S_y]=i\hbar S_z\)　　B. \([S_y,S_z]=-i\hbar S_x\)　　C. \([S_z,S_x]=-i\hbar S_y\)</p>''',
    r'''先写通用关系 \([S_i,S_j]=i\hbar\varepsilon_{ijk}S_k\)，再逐项对照。注意顺序和符号。''',
    [
        ("通用对易关系", r'''<p>\[
          [S_i,S_j]=i\hbar\varepsilon_{ijk}S_k.
        \]</p>'''),
        ("逐项写", r'''<p>\[
          [S_x,S_y]=i\hbar S_z,
        \]
        \[
          [S_y,S_z]=i\hbar S_x,
        \]
        \[
          [S_z,S_x]=i\hbar S_y.
        \]</p>'''),
        ("对照选项", r'''<p>A 完全正确；B 的符号应为 \(+\)；C 的符号应为 \(+\)。</p>'''),
    ],
    r'''\[
      \boxed{[S_x,S_y]=i\hbar S_z}
    \]
    <p>答案：<b>A</b>。</p>''',
    r'''<p>不要只记“循环”，还要记符号：\((x,y,z)\) 正循环给 \(+i\hbar\)，反循环给 \(-i\hbar\)。B、C 都是把反循环的符号写反了。</p>''',
)

cards[4] = card(
    "4", "自旋态与 \(\langle S_z\rangle\)", "判断题",
    r'''<p>一电子处在自旋态</p>
    \[
      \chi=A\binom{1-2i}{2}.
    \]
    <p>测量其 \(S_z\) 分量，\(\langle S_z\rangle=\hbar/18\)。判断对错。</p>''',
    r'''先归一化，再用 \(\langle S_z\rangle=\frac{\hbar}{2}(|a|^2-|b|^2)\)。''',
    [
        ("归一化", r'''<p>\[
          |1-2i|^2+2^2=(1+4)+4=9.
        \]</p>
        <p>所以 \(|A|=1/3\)。相位不影响期望值，取 \(A=1/3\)。</p>'''),
        ("算 \(S_z\) 期望", r'''<p>\[
          \langle S_z\rangle
          =\frac{\hbar}{2}(|a|^2-|b|^2)
          =\frac{\hbar}{2}\left(\frac59-\frac49\right)
          =\frac{\hbar}{18}.
        \]</p>'''),
    ],
    r'''\[
      \boxed{\langle S_z\rangle=\frac{\hbar}{18}}
    \]
    <p>答案：<b>对</b>。</p>''',
    r'''<p>不要忘记 \(a=1-2i\) 的模平方是 \(1^2+(-2)^2=5\)，不是 \((1-2)^2\)。复数的模平方要分别平方实部和虚部。</p>''',
)

cards[5] = card(
    "5", "磁共振的哈密顿矩阵", "判断题",
    r'''<p>一个自旋 \(1/2\) 的粒子静止在稳恒磁场 \(B_0\hat k\) 中，旋磁比为 \(\gamma\)，以拉莫尔频率 \(\omega_0=\gamma B_0\) 进动。施加很小的横向射频场</p>
    \[
      \mathbf B_{\rm rf}
      =B_{\rm rf}[\cos(\omega t)\hat i-\sin(\omega t)\hat j],
    \]
    <p>总磁场</p>
    \[
      \mathbf B
      =B_{\rm rf}\cos(\omega t)\hat i
      -B_{\rm rf}\sin(\omega t)\hat j
      +B_0\hat k.
    \]
    <p>该体系的 \(2\times2\) 哈密顿矩阵为</p>
    \[
      H=-\frac{\gamma\hbar}{2}
      \begin{pmatrix}
        B_0 & B_{\rm rf}e^{i\omega t}\\
        B_{\rm rf}e^{-i\omega t} & -B_0
      \end{pmatrix}.
    \]
    <p>判断对错。</p>''',
    r'''用 \(H=-\gamma\mathbf S\cdot\mathbf B\)，把 \(S_x,S_y,S_z\) 矩阵代入，重点算非对角项 \(B_x-iB_y\)。''',
    [
        ("写 \(S\cdot B\)", r'''<p>\[
          \mathbf S\cdot\mathbf B
          =S_xB_x+S_yB_y+S_zB_z.
        \]</p>
        <p>在 \(S_z\) 基底下：</p>
        \[
          \mathbf S\cdot\mathbf B
          =\frac{\hbar}{2}
          \begin{pmatrix}
            B_0 & B_x-iB_y\\
            B_x+iB_y & -B_0
          \end{pmatrix}.
        \]</p>'''),
        ("计算非对角元", r'''<p>\[
          B_x-iB_y
          =B_{\rm rf}(\cos\omega t+i\sin\omega t)
          =B_{\rm rf}e^{i\omega t},
        \]
        \[
          B_x+iB_y
          =B_{\rm rf}e^{-i\omega t}.
        \]</p>'''),
        ("乘 \(-\\gamma\)", r'''<p>\[
          H=-\gamma\mathbf S\cdot\mathbf B
          =-\frac{\gamma\hbar}{2}
          \begin{pmatrix}
            B_0 & B_{\rm rf}e^{i\omega t}\\
            B_{\rm rf}e^{-i\omega t} & -B_0
          \end{pmatrix}.
        \]</p>'''),
    ],
    r'''<p>与题中矩阵完全一致，答案：<b>对</b>。</p>''',
    r'''<p>易错在非对角元的相位：\(B_x-iB_y\) 对应 \(e^{i\omega t}\)，\(B_x+iB_y\) 对应 \(e^{-i\omega t}\)。不要把它们写反。</p>''',
)

cards[6] = card(
    "6", "经典电子球模型", "主观题",
    r'''<p>如果电子是一个经典固体球，半径为</p>
    \[
      r_c=\frac{e^2}{4\pi\varepsilon_0mc^2},
    \]
    <p>它的角动量为 \(\frac12\hbar\)。问在“赤道”上一点的运动速度有多快？这个模型有意义吗？</p>''',
    r'''题目说“固体球”，转动惯量用 \(I=\frac25mr_c^2\)，不是 \(mr^2\)。由 \(L=I\omega\) 求角速度，再算 \(v=\omega r_c\)。''',
    [
        ("写转动惯量", r'''<p>均匀实心球：</p>
        \[
          I=\frac25mr_c^2.
        \]</p>'''),
        ("用角动量求角速度", r'''<p>\[
          L=I\omega=\frac12\hbar,
        \]
        \[
          \omega=\frac{\hbar/2}{\frac25mr_c^2}
          =\frac{5\hbar}{4mr_c^2}.
        \]</p>'''),
        ("赤道速度", r'''<p>\[
          v=\omega r_c
          =\frac{5\hbar}{4mr_c}.
        \]</p>
        <p>用</p>
        \[
          r_c=\frac{e^2}{4\pi\varepsilon_0mc^2}
        \]
        <p>可写成</p>
        \[
          \frac vc=\frac{5}{4\alpha},
          \qquad
          \alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}.
        \]</p>'''),
        ("数值与结论", r'''<p>\[
          \frac vc\approx\frac{5\times137}{4}\approx171,
        \]
        \[
          v\approx5.1\times10^{10}\ \mathrm{m/s}.
        \]</p>
        <p>速度约为光速的 171 倍，违反相对论，所以经典固体球模型没有物理意义。电子不是真正在自转的带电小球。</p>'''),
    ],
    r'''\[
      \boxed{v=\frac{5\hbar}{4mr_c}\approx171c}
    \]
    <p>模型不成立：电子自旋是内禀量子属性，不能用经典刚体转动解释。</p>''',
    r'''<p>如果题目按薄球壳或质点近似，转动惯量系数会不同，结论仍然超光速。但本题明确说 solid sphere，标准做法是 \(I=\frac25mr^2\)。</p>''',
)

cards[7] = card(
    "7", "最一般旋量的自旋期望值", "主观题",
    r'''<p>对于最一般的旋量</p>
    \[
      \chi=\binom ab=a\chi_++b\chi_-,
    \]
    <p>计算 \(\langle S_x\rangle,\langle S_y\rangle,\langle S_z\rangle,\langle S_x^2\rangle,\langle S_y^2\rangle,\langle S_z^2\rangle\)，并验证</p>
    \[
      \langle S_x^2\rangle+\langle S_y^2\rangle+\langle S_z^2\rangle
      =\langle S^2\rangle.
    \]''',
    r'''先假设归一化 \(|a|^2+|b|^2=1\)。用 \(\chi^\dagger S_i\chi\)；平方期望值用 \(S_x^2=S_y^2=S_z^2=\frac{\hbar^2}{4}I\)。''',
    [
        ("三个一次期望", r'''<p>\[
          \langle S_x\rangle
          =\frac{\hbar}{2}(a^*b+b^*a),
        \]
        \[
          \langle S_y\rangle
          =\frac{\hbar}{2i}(a^*b-ab^*),
        \]
        \[
          \langle S_z\rangle
          =\frac{\hbar}{2}(|a|^2-|b|^2).
        \]</p>'''),
        ("三个平方期望", r'''<p>对自旋 \(1/2\)：</p>
        \[
          S_x^2=S_y^2=S_z^2=\frac{\hbar^2}{4}I.
        \]
        <p>所以</p>
        \[
          \langle S_x^2\rangle
          =\langle S_y^2\rangle
          =\langle S_z^2\rangle
          =\frac{\hbar^2}{4}.
        \]</p>'''),
        ("求和", r'''<p>\[
          \langle S_x^2\rangle+\langle S_y^2\rangle+\langle S_z^2\rangle
          =3\cdot\frac{\hbar^2}{4}
          =\frac{3\hbar^2}{4}.
        \]</p>'''),
        ("验证 \(S^2\)", r'''<p>自旋 \(1/2\) 的 \(S^2\) 本征值：</p>
        \[
          S^2=\hbar^2s(s+1)
          =\hbar^2\cdot\frac12\cdot\frac32
          =\frac{3\hbar^2}{4}.
        \]</p>
        <p>因此等式成立。</p>'''),
    ],
    r'''\[
      \boxed{
      \begin{aligned}
      \langle S_x\rangle&=\frac{\hbar}{2}(a^*b+b^*a),\\
      \langle S_y\rangle&=\frac{\hbar}{2i}(a^*b-ab^*),\\
      \langle S_z\rangle&=\frac{\hbar}{2}(|a|^2-|b|^2),\\
      \langle S_x^2\rangle&=\langle S_y^2\rangle
      =\langle S_z^2\rangle=\frac{\hbar^2}{4},\\
      \langle S_x^2\rangle+\langle S_y^2\rangle+\langle S_z^2\rangle
      &=\frac{3\hbar^2}{4}=\langle S^2\rangle.
      \end{aligned}
      }
    \]''',
    r'''<p>如果 \(\chi\) 未归一化，所有期望值都要除以 \(|a|^2+|b|^2\)。另外，\(\langle S_x^2\rangle\) 不是 \(\langle S_x\rangle^2\)；前者是算符平方的期望。</p>''',
)

cards[8] = card(
    "8", "振荡磁场中的电子", "主观题",
    r'''<p>一电子静止在振荡磁场中</p>
    \[
      \mathbf B=B_0\cos(\omega t)\hat k,
    \]
    <p>其中 \(B_0,\omega\) 为常数。</p>
    <p>(a) 构造哈密顿矩阵。</p>
    <p>(b) \(t=0\) 时电子处于 \(x\) 轴方向的上自旋态，即 \(\chi(0)=\chi_+^{(x)}\)。求任意时刻的 \(\chi(t)\)。</p>
    <p>(c) 若测量 \(S_x\)，求得到 \(-\hbar/2\) 的概率。</p>
    <p>(d) 迫使 \(S_x\) 完全翻转所需的最小磁场 \(B_0\) 是多大？</p>''',
    r'''\(H(t)\) 显含时间，不能套定态相位。直接解 TDSE。因为 \(H\propto S_z\)，两个分量各自积一个相位，最后算 \(S_x\) 本征态上的概率。''',
    [
        ("(a) 写哈密顿矩阵", r'''<p>\[
          H=-\gamma\mathbf S\cdot\mathbf B
          =-\gamma B_0\cos(\omega t)S_z.
        \]</p>
        \[
          \boxed{
          H=-\frac{\gamma B_0\hbar}{2}\cos(\omega t)
          \begin{pmatrix}1&0\\0&-1\end{pmatrix}
          }
        \]'''),
        ("(b) 解含时方程", r'''<p>设 \(\chi=\binom ab\)。TDSE：</p>
        \[
          i\hbar\dot a=-\frac{\gamma B_0\hbar}{2}\cos(\omega t)a,
        \]
        \[
          i\hbar\dot b=+\frac{\gamma B_0\hbar}{2}\cos(\omega t)b.
        \]</p>
        <p>积分得</p>
        \[
          a(t)=a(0)e^{i\phi(t)},\qquad
          b(t)=b(0)e^{-i\phi(t)},
        \]
        \[
          \phi(t)=\frac{\gamma B_0}{2\omega}\sin(\omega t).
        \]</p>
        <p>初始 \(\chi(0)=\frac1{\sqrt2}\binom11\)，所以</p>
        \[
          \boxed{
          \chi(t)=\frac1{\sqrt2}
          \begin{pmatrix}
            e^{i\phi(t)}\\
            e^{-i\phi(t)}
          \end{pmatrix}
          }
        \]'''),
        ("(c) 求 \(S_x=-\hbar/2\) 的概率", r'''<p>\(S_x=-\hbar/2\) 的本征态：</p>
        \[
          \chi_-^{(x)}=\frac1{\sqrt2}\binom1{-1}.
        \]</p>
        <p>振幅：</p>
        \[
          \langle\chi_-^{(x)}|\chi(t)\rangle
          =\frac12(e^{i\phi}-e^{-i\phi})
          =i\sin\phi.
        \]</p>
        <p>概率：</p>
        \[
          P(S_x=-\hbar/2)
          =|\langle\chi_-^{(x)}|\chi(t)\rangle|^2
          =\sin^2\phi.
        \]</p>
        \[
          \boxed{
          P=\sin^2\left[
          \frac{\gamma B_0}{2\omega}\sin(\omega t)
          \right]
          }
        \]'''),
        ("(d) 完全翻转的最小 \(B_0\)", r'''<p>完全翻转要求 \(P=1\)，即</p>
        \[
          |\phi|=\frac{\pi}{2}.
        \]</p>
        <p>因为 \(|\sin\omega t|\le1\)，</p>
        \[
          |\phi|\le\frac{|\gamma|B_0}{2\omega}.
        \]</p>
        <p>要能达到 \(\pi/2\)，必须</p>
        \[
          \frac{|\gamma|B_0}{2\omega}\ge\frac{\pi}{2}
          \quad\Longrightarrow\quad
          B_0\ge\frac{\pi\omega}{|\gamma|}.
        \]</p>
        <p>所以最小磁场为</p>
        \[
          \boxed{B_0^{\min}=\frac{\pi\omega}{|\gamma|}}
        \]'''),
    ],
    r'''\[
      \boxed{
      H(t)=-\frac{\gamma B_0\hbar}{2}\cos(\omega t)
      \begin{pmatrix}1&0\\0&-1\end{pmatrix}
      }
    \]
    \[
      \boxed{
      \chi(t)=\frac1{\sqrt2}
      \begin{pmatrix}e^{i\phi(t)}\\e^{-i\phi(t)}\end{pmatrix},\quad
      \phi(t)=\frac{\gamma B_0}{2\omega}\sin(\omega t)
      }
    \]
    \[
      \boxed{
      P(S_x=-\hbar/2)=\sin^2\phi(t),\qquad
      B_0^{\min}=\frac{\pi\omega}{|\gamma|}
      }
    \]''',
    r'''<p>\(\gamma\) 是旋磁比；电子 \(\gamma<0\)，所以写最小磁场时用 \(|\gamma|\)。完全翻转发生在 \(|\sin\omega t|=1\)，即 \(\omega t=\pi/2\) 等时刻。</p>
    <p>不要把 \(H(t)\) 当成定态；这里不能直接用 \(e^{-iEt/\hbar}\)，必须对 \(\cos\omega t\) 积分。</p>''',
)

body = body.replace("__CARD1__", cards[1]).replace("__CARD2__", cards[2]).replace("__CARD3__", cards[3]).replace("__CARD4__", cards[4]).replace("__CARD5__", cards[5]).replace("__CARD6__", cards[6]).replace("__CARD7__", cards[7]).replace("__CARD8__", cards[8])

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 · 自旋小测 8 题详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="自旋小测 8 题详解：夸克自旋、泡利矩阵、自旋期望值、磁共振、经典电子模型与含时自旋演化。">',
    prefix, count=1, flags=re.S,
)
extra_css = r"""
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
  .qbody .problem p + p { margin-top: 6px; }
"""
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
