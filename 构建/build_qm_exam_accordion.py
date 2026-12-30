# -*- coding: utf-8 -*-
"""Build the original-question/answer comparison page for the 2024A and 2025 QM exams."""
import base64
import re
from pathlib import Path
from choice_details import choice_details_2025, choice_details_2024

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "qm_exams_2024A_2025_solutions.html"


def inline_katex(page: str) -> str:
    kdir = RENDER / "katex"
    css = (kdir / "katex.min.css").read_text(encoding="utf-8")
    for m in list(re.finditer(r"fonts/([^)]+\.woff2)", css)):
        name = m.group(1)
        f = kdir / "fonts" / name
        if not f.exists():
            continue
        css = css.replace("fonts/" + name, "data:font/woff2;base64," + base64.b64encode(f.read_bytes()).decode("ascii"))
    page = page.replace('<link rel="stylesheet" href="katex/katex.min.css">', "<style>" + css + "</style>", 1)
    page = page.replace('<script src="katex/katex.min.js"></script>', "<script>" + (kdir / "katex.min.js").read_text(encoding="utf-8") + "</script>", 1)
    page = page.replace('<script src="katex/contrib/auto-render.min.js"></script>', "<script>" + (kdir / "contrib" / "auto-render.min.js").read_text(encoding="utf-8") + "</script>", 1)
    return page


def card(paper, num, title, orig, ans):
    return f'''
<article class="exam-q">
  <div class="qhead"><span class="qnum">{paper} · {num}</span><span class="qtitle">{title}</span></div>
  <div class="qa-grid">
    <div class="qa-orig"><span class="qa-tag">原题</span>{orig}</div>
    <div class="qa-ans">
      <details class="ans-fold"><summary>显示答案与详解</summary><div class="ans-body">{ans}</div></details>
    </div>
  </div>
</article>'''


def choice(paper, num, title, stem, opts, ans_html):
    o = "".join(f'<div class="opt">{x}</div>' for x in opts)
    return card(paper, num, title, f'<p>{stem}</p><div class="options">{o}</div>', ans_html)


judge_2025 = [
    (r"1", r"波函数与概率幅", r"根据波恩统计诠释，波函数表示概率，所以也称为几率振幅。", r"×", r"波函数是概率幅；只有 \(|\Psi|^2\) 才是概率密度，不能把两者混为一谈。"),
    (r"2", r"不确定关系", r"一个微观粒子的动量测量越精确，位置就越不精确。", r"✓", r"Heisenberg 关系 \(\sigma_x\sigma_p\ge\hbar/2\)。"),
    (r"3", r"无限深阱的宇称", r"一维无限深方势阱的波函数关于势阱中心总是对称的。", r"×", r"本征函数宇称交替：以中心为原点，\(n\) 奇为偶函数、\(n\) 偶为奇函数，并非总是对称。"),
    (r"4", r"定态方程", r"定态薛定谔方程描写了波函数随时间的演化。", r"×", r"定态方程 \(H\psi=E\psi\) 只决定空间部分；含时演化由 \(i\hbar\partial_t\Psi=H\Psi\) 描写。"),
    (r"5", r"有限深势阱", r"一维有限深方势阱，既有束缚态的解，又有散射态的解。", r"✓", r"\(E\lt0\) 为束缚态，\(E\gt0\) 为散射态；有限深势阱通常有有限个束缚态，同时存在连续散射谱。"),
    (r"6", r"太阳系类比", r"若将氢原子视为一个微型的日地系统，将会发现一个荒谬的结论：电子赤道处的一个质点，其转动的切线速度将超光速。", r"×", r"Bohr 轨道电子速度 \(v=\alpha c\approx2.2\times10^6\,\mathrm{m/s}\lt c\)，并不超光速；电子也没有经典“赤道”。若把电子硬当作有经典半径的刚体并令自旋为 \(\hbar/2\)，才会得到表面超光速——这恰好说明经典刚体模型失效。"),
    (r"7", r"费米子的交换", r"费米子的波函数具有交换反对称性。即交换波函数所依赖的空间位置矢量，波函数正负号改变。", r"✓*", r"全同费米子总波函数交换反对称。严格地说，只交换空间坐标、不交换自旋时，空间部分不一定反号；本题按“总波函数”理解。"),
    (r"8", r"Balmer 系", r"氢原子光谱的巴耳末系指从任一高发态至第一激发态（\(n=2\)）跃迁时，辐射光子的光谱合集，可见光的频段包含于其中。", r"✓", r"Balmer 系是 \(n\ge3\to n=2\) 的跃迁族，包含 \(H_\alpha,H_\beta,\dots\) 等可见光及更短波谱线。"),
    (r"9", r"自发辐射", r"高能态的电子，无需电磁场激发而向低能态自动跃迁并发射一个光子的过程为自发辐射。", r"✓", r"这正是自发辐射的定义；受激辐射需要外场诱导。"),
    (r"10", r"汤川散射", r"汤川散射的总截面为无穷大，说明汤川势具有“无穷大作用距离”。", r"×", r"汤川势 \(V\propto e^{-\mu r}/r\) 是短程势，总截面有限；总截面发散的是 Coulomb/Rutherford 势。"),
]

judge_2024 = [
    (r"1", r"波函数的边界行为", r"波函数在无穷远处为零。", r"×", r"平面波、散射态在无穷远不趋于零；只有束缚态/波包通常满足。"),
    (r"2", r"不确定关系", r"一个微观粒子的位置测量的越精确，动量就越不精确。", r"✓", r"位置与动量是一对对易子为 \(i\hbar\) 的共轭量。"),
    (r"3", r"自由粒子", r"自由粒子是一种典型的束缚态，其波函数是一个波包解。", r"×", r"自由粒子是连续谱、非束缚态；波包是连续平面波的叠加，不是定态。"),
    (r"4", r"无限深阱基态", r"一维无限深方势阱的基态是动量算符的本征态。", r"×", r"基态是驻波，\(\langle p\rangle=0\) 但 \(\sigma_p\ne0\)，不是动量本征态。"),
    (r"5", r"微分算符的厄米性", r"算符 \(Q=d^2/d\varphi^2\) 为厄米算符。", r"✓", r"在周期边界下分部积分两次，边界项消失，\(Q=Q^\dagger\)。"),
    (r"6", r"引力 Bohr 半径", r"若将日地系统视为一个巨型的氢原子，将会发现一个荒谬的结论：该氢原子的“玻尔半径”远小于当前所知的宇宙中最小物理尺度。", r"✓", r"把引力当 Coulomb 耦合：\(a_g=\hbar^2/(G M_\odot m_\oplus^2)\sim10^{-138}\,\mathrm m\)，远小于 Planck 长度，确实荒谬。"),
    (r"7", r"玻色子的交换", r"玻色子的波函数具有交换对称性。即交换波函数所依赖的空间位置矢量，波函数正负号改变。", r"×", r"交换对称意味着交换后波函数不变号；题中“正负号改变”与对称性矛盾。"),
    (r"8", r"好量子态", r"一个与 \(H^0\) 和 \(H'\) 都对易的厄米算符，若 \(H^0\) 的简并波函数恰好也是它的非简并解，则该算符的这些解所对应的态为“好量子态”。", r"✓", r"与 \(H_0,H'\) 都对易的算符可用于同时对角化；若其本征值能标定 \(H_0\) 的简并态，就是好量子态。"),
    (r"9", r"受激辐射", r"高能态的光子，无需电磁场激发而向低能态自动跃迁并发射一个光子的过程为受激辐射。", r"×", r"无外场诱导的自动发射是自发辐射；受激辐射必须有入射光子诱发。"),
    (r"10", r"Rutherford 散射", r"卢瑟福散射的总截面为无穷大，说明库仑势具有“无穷大作用距离”。", r"✓", r"Coulomb 势长程，Rutherford 微分散射截面在小角发散，总截面无穷大。"),
]

# 2025 selected questions
choices_2025 = [
    (r"1", r"厄米算符的性质", r"下列说法错误的是（　）", [r"(A) 波函数存在于希尔伯特空间中", r"(B) 可观测量由厄米算符表示", r"(C) 确定值态对可由厄米算符的本征函数表示", r"(D) 厄米算符的本征值可以为复数"],
     r"选 <b>D</b>。厄米算符的本征值必为实数；“本征值可以为复数”错误。"),
    (r"2", r"谐振子归一化", r"有一个在谐振子势场中的粒子，在初始时刻的波函数为 \(\Psi(x,0)=A[4\psi_0(x)+3\psi_1(x)]\)，它的归一化常数是（　）", [r"(A) \(\sqrt{1/5}\)", r"(B) \(1/5\)", r"(C) \(\sqrt{1/3}\)", r"(D) \(1/3\)"],
     r"选 <b>B</b>。\(|A|^2(4^2+3^2)=1\Rightarrow 25|A|^2=1\Rightarrow A=1/5\)。"),
    (r"3", r"三维谐振子能级", r"三维谐振子的势函数为 \(V(r)=\frac12m\omega^2r^2\)，则其能量本征值为（　）", [r"(A) \(E_n=(n+\frac12)\hbar\omega\)", r"(B) \(E_n=(n+1)\hbar\omega\)", r"(C) \(E_n=(n+\frac32)\hbar\omega\)", r"(D) \(E_n=(n+2)\hbar\omega\)"],
     r"选 <b>C</b>。三维各向同性谐振子有三个方向，各贡献 \(\frac12\hbar\omega\)，故 \(E_n=(n+\frac32)\hbar\omega\)。"),
    (r"4", r"类氢原子的 Rydberg 常数", r"类氢原子与氢原子类似，描述一个电子围绕有 \(Z\) 个质子的原子核运动的图象。若氢原子里德伯常数为 \(R\)，那么类氢原子的里德伯常数 \(R(Z)\) 为（　）", [r"(A) \(R\)", r"(B) \(ZR\)", r"(C) \(Z^2R\)", r"(D) \(2ZR\)"],
     r"选 <b>C</b>。Coulomb 耦合 \(e^2/(4\pi\epsilon_0)\to Ze^2/(4\pi\epsilon_0)\)，能量和 Rydberg 常数按 \(Z^2\) 标度。"),
    (r"5", r"角动量对易子", r"下列对易子不正确的为（　）", [r"(A) \([\sigma_1,\sigma_2]=2i\sigma_3\)", r"(B) \([L_x,z]=-i\hbar y\)", r"(C) \([L_x,p_z]=-i\hbar p_y\)", r"(D) \([L_x,L_z]=i\hbar L_y\)"],
     r"选 <b>D</b>。\([L_x,L_z]=-i\hbar L_y\)，D 的符号写反；其余三项正确。"),
    (r"6", r"两自旋的单态", r"由两个自旋为 \(\frac12\) 粒子组成的复合粒子系统，其自旋波函数中属于单态的为（　）", [r"(A) \(\frac1{\sqrt2}(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle)\)", r"(B) \(\frac1{\sqrt2}(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)\)", r"(C) \(|\uparrow\uparrow\rangle\)", r"(D) \(|\downarrow\downarrow\rangle\)"],
     r"选 <b>B</b>。单态 \(s=0\)、\(m=0\) 是反对称组合；A 是三重态 \(m=0\)，C、D 是三重态 \(m=\pm1\)。"),
    (r"7", r"氢原子谱中的微扰", r"在研究氢原子光谱的系列问题中，下列哪部分贡献不需要用到微扰论的方法（　）", [r"(A) 氢原子光谱的精细结构", r"(B) 氢原子光谱的超精细结构", r"(C) 玻尔能级", r"(D) 氢原子在弱磁场中的塞曼效应"],
     r"选 <b>C</b>。Bohr 能级是 Coulomb 方程的精确解；精细结构、超精细结构、弱场 Zeeman 都要微扰。"),
    (r"8", r"电偶极选择定则", r"在含时微扰论中，关于跃迁速率等物理量的计算归根到底都涉及矩阵元 \(\langle n'l'm'|r|nlm\rangle\)。对于该矩阵元，有一套可简化计算的选择定则。以下关于选择定则来判断非零矩阵元的说法，不正确的是（　）", [r"(A) \(\Delta m=\pm1\)", r"(B) \(\Delta m=0\)", r"(C) \(\Delta l=\pm1\)", r"(D) \(\Delta l=0\)"],
     r"选 <b>D</b>。电偶极矩阵元要求 \(\Delta l=\pm1\)；\(\Delta l=0\) 不满足。\(\Delta m=0,\pm1\) 均允许。"),
    (r"9", r"自旋测量", r"氢原子中的电子处在自旋和位置的结合态 \(R_{21}\left(\sqrt{\frac13}Y_1^0\chi_+ + \sqrt{\frac23}Y_1^1\chi_-\right)\)。测量自旋角动量的第三分量的值和概率各为多少？（　）", [r"(A) \((\hbar/2,1/3;\ -\hbar/2,2/3)\)", r"(B) \((\hbar/2,\sqrt{1/3};\ -\hbar/2,\sqrt{2/3})\)", r"(C) \((\hbar,1/3;\ -\hbar,2/3)\)", r"(D) \((\hbar,\sqrt{1/3};\ -\hbar,\sqrt{2/3})\)"],
     r"选 <b>A</b>。\(\chi_+\) 系数模平方 \(1/3\)，\(\chi_-\) 系数模平方 \(2/3\)；本征值 \(\pm\hbar/2\)。"),
    (r"10", r"Ehrenfest 定理", r"下列方程不满足 Ehrenfest 定理的是（　）", [r"(A) \(\frac{d\langle p\rangle}{dt}=-\left\langle\frac{\partial V}{\partial x}\right\rangle\)", r"(B) \(\frac{d\langle x\rangle}{dt}=\frac{\langle p\rangle}{m}\)", r"(C) \(\frac{d\langle L\rangle}{dt}=-\langle r\times\nabla V\rangle,\ V\) 是中心势场", r"(D) \(-i\hbar\frac{\partial\psi}{\partial t}=H\psi\)"],
     r"选 <b>D</b>。正确含时薛定谔方程是 \(i\hbar\partial_t\psi=H\psi\)；D 写成负号，不是 TDSE，也不满足 Ehrenfest 定理。"),
]

questions_2025 = [
    (r"1", r"有限深势阱") ,
]

# We'll assemble the 2024A choice questions separately below.
choices_2024 = [
    (r"1", r"谐振子归一化", r"有一个在谐振子势场中的粒子，在初始时刻的波函数为 \(\Psi(x,0)=A[3\psi_0(x)+4\psi_1(x)]\)，它的归一化常数是（　）", [r"(A) \(\sqrt{1/5}\)", r"(B) \(1/5\)", r"(C) \(\sqrt{1/3}\)", r"(D) \(1/3\)"],
     r"选 <b>B</b>。\(|A|^2(3^2+4^2)=25|A|^2=1\)，\(A=1/5\)。"),
    (r"2", r"谐振子波包的 ⟨x⟩", r"考虑到时间演化，上题中粒子波函数在任意时刻的波函数为 \(\Psi(x,t)\)，则坐标算符的平均值 \(\langle x\rangle\) 为（　）", [r"(A) \(\frac{12}{25}\sqrt{\frac{\hbar}{2m\omega}}\cos\omega t\)", r"(B) \(\frac{12}{25}\sqrt{\frac{\hbar}{2m\omega}}\sin\omega t\)", r"(C) \(\frac{24}{25}\sqrt{\frac{\hbar}{2m\omega}}\cos\omega t\)", r"(D) \(\frac{24}{25}\sqrt{\frac{\hbar}{2m\omega}}\sin\omega t\)"],
     r"选 <b>C</b>。\(c_0=3/5,c_1=4/5\)，\(\langle x\rangle=2c_0c_1 x_{01}\cos\omega t=\frac{24}{25}\sqrt{\frac{\hbar}{2m\omega}}\cos\omega t\)。"),
    (r"3", r"三维谐振子能级", r"三维谐振子的势函数为 \(V(r)=\frac12m\omega^2r^2\)，则其能量本征值为（　）", [r"(A) \(E_n=(n+\frac12)\hbar\omega\)", r"(B) \(E_n=(n+1)\hbar\omega\)", r"(C) \(E_n=(n+\frac32)\hbar\omega\)", r"(D) \(E_n=(n+2)\hbar\omega\)"],
     r"选 <b>C</b>。三维各向同性谐振子 \(E_n=(n+\frac32)\hbar\omega\)。"),
    (r"4", r"类氢原子能级", r"类氢原子是一个电子围绕有 \(Z\) 个质子的原子核运动，那么类氢原子的玻尔能量 \(E_n(Z)\) 为（　）", [r"(A) \(E_n\)", r"(B) \(ZE_n\)", r"(C) \(Z^2E_n\)", r"(D) \(2ZE_n\)"],
     r"选 <b>C</b>。Coulomb 耦合乘 \(Z\)，能量按 \(Z^2\) 标度。"),
    (r"5", r"角动量对易子", r"下列对易子不正确的为（　）", [r"(A) \([L_z,r^2]=0\)", r"(B) \([L_x,y]=i\hbar z\)", r"(C) \([L_x,p_y]=i\hbar p_z\)", r"(D) \([L_x,L_y]=-i\hbar L_z\)"],
     r"选 <b>D</b>。标准关系是 \([L_x,L_y]=i\hbar L_z\)，D 的负号错。"),
    (r"6", r"可见光的发射机制", r"对于可见光，哪一种发射光占主导地位（　）", [r"(A) 自发发射", r"(B) 热激发发射", r"(C) 受激发射", r"(D) 吸收"],
     r"选 <b>A</b>。普通光源中可见光以自发辐射为主；受激辐射需要粒子数反转。"),
    (r"7", r"二能级本征值", r"某二能级系统的哈密顿量为 \(\hat H=\epsilon(|1\rangle\langle1|+|2\rangle\langle2|-|1\rangle\langle2|-|2\rangle\langle1|)\)，则它的非零本征值为（　）", [r"(A) \(\epsilon\)", r"(B) \(\sqrt2\epsilon\)", r"(C) \(2\epsilon\)", r"(D) \(2\sqrt2\epsilon\)"],
     r"选 <b>C</b>。矩阵 \(\epsilon\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\)，本征值 \(0,2\epsilon\)。"),
    (r"8", r"氢原子基态 ⟨r²⟩", r"在氢原子基态中的电子，其半径平方的平均值用玻尔半径表示为 \(\langle r^2\rangle=\)（　）", [r"(A) \(a^2\)", r"(B) \(2a^2\)", r"(C) \(3a^2\)", r"(D) \(4a^2\)"],
     r"选 <b>C</b>。氢原子基态 \(\langle r^2\rangle=3a_0^2\)。"),
    (r"9", r"超精细结构", r"下列哪项贡献了氢原子光谱中的超精细结构（　）", [r"(A) 相对论修正", r"(B) 自旋–轨道耦合", r"(C) 自旋–自旋耦合", r"(D) 轨道–轨道耦合"],
     r"选 <b>C</b>。超精细结构来自电子自旋与核自旋的耦合；相对论修正和自旋–轨道给出精细结构。"),
    (r"10", r"Ehrenfest 定理", r"下列方程不满足 Ehrenfest 定理的是（　）", [r"(A) \(\frac{d\langle p\rangle}{dt}=-\left\langle\frac{\partial V}{\partial x}\right\rangle\)", r"(B) \(\frac{d\langle x\rangle}{dt}=\frac{\langle p\rangle}{m}\)", r"(C) \(\frac{d\langle L\rangle}{dt}=-\langle r\times\nabla V\rangle,\ V\) 是中心势场", r"(D) \(-i\hbar\frac{\partial\psi}{\partial t}=H\psi\)"],
     r"选 <b>D</b>。正确 TDSE 为 \(i\hbar\partial_t\psi=H\psi\)。"),
]

# Build judge cards.
blocks = []
blocks.append('''
<section class="exam-sec" id="y2025">
  <div class="sec-head"><div class="sec-num">02</div><div><h2>2025 A 卷 · 原题与答案对照</h2><p>2025—2026 学年第 1 学期，徐繁荣，2026-01-15。原题在左，答案默认折叠在右。</p></div></div>
  <div class="toolbar"><button class="btn-mini" data-paper-toggle="2025">展开本卷答案</button><button class="btn-mini" data-paper-toggle="2025" data-close="1">收起本卷答案</button></div>
  <h3>一、判断题（10×1=10）</h3>
''')
for num, title, orig, ans, reason in judge_2025:
    blocks.append(card("2025", f"判断{num}", title, f'<p>{orig}</p>', f'<p><b>答案：{ans}</b></p><p>{reason}</p>'))

blocks.append('<h3>二、选择题（10×2=20）</h3>')
for num, title, stem, opts, ans in choices_2025:
    blocks.append(choice("2025", f"选择{num}", title, stem, opts, f'<p>{ans}</p>'+choice_details_2025.get(num, '')))

blocks.append('''<h3>三、填空题（7空×2=14）</h3>''')
blocks.append(card("2025", "填空1", "自旋归一化与 ⟨Sz⟩", r'''
<p>一个粒子处在自旋 \(\chi=A\binom{3i}{4}\)，则归一化常数是 ________，\(S_z\) 的期望值 \(\langle S_z\rangle\) 是 ________。</p>''', r'''
<p><b>答案：</b>\(A=1/5\)（可乘任意相位），\(\langle S_z\rangle=-7\hbar/50\)。</p>
<p>归一化：\(|A|^2(|3i|^2+|4|^2)=25|A|^2=1\)。概率 \(P_+=9/25,\ P_-=16/25\)，故</p>
\[
  \langle S_z\rangle=\frac\hbar2(P_+-P_-)=\frac\hbar2\left(\frac9{25}-\frac{16}{25}\right)=-\frac7{50}\hbar.
\]
'''))
blocks.append(card("2025", "填空2", "内积", r'''
<p>由正交归一基 \(|1\rangle,|2\rangle,|3\rangle\) 张成的三维矢量空间，右矢 \(|\alpha\rangle\) 和 \(|\beta\rangle\) 由下式给定</p>
\[
  |\alpha\rangle=|1\rangle-2i|2\rangle-|3\rangle,\qquad
  |\beta\rangle=i|1\rangle+2|3\rangle,
\]
<p>则 \(\langle\alpha|\beta\rangle=\) ________。</p>''', r'''
<p><b>答案：</b>\(i-2\)。</p>
<p>\(\alpha=(1,-2i,-1)\)，\(\beta=(i,0,2)\)，所以 \(\alpha^*=(1,2i,-1)\)：</p>
\[
  \langle\alpha|\beta\rangle=1\cdot i+0+(-1)\cdot2=i-2.
\]
'''))
blocks.append(card("2025", "填空3", "二能级本征值", r'''
<p>某二能级系统的哈密顿量为</p>
\[
  \hat H=\epsilon(|1\rangle\langle1|-|2\rangle\langle2|+|1\rangle\langle2|+|2\rangle\langle1|),
\]
<p>则它的本征值为 ________。</p>''', r'''
<p><b>答案：</b>\(\pm\sqrt2\,\epsilon\)。</p>
<p>在 \(\{|1\rangle,|2\rangle\}\) 基下</p>
\[
  H=\epsilon\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
  \det\begin{pmatrix}1-\lambda&1\\1&-1-\lambda\end{pmatrix}
  =(\lambda^2-2)\Rightarrow \lambda=\pm\sqrt2.
\]
'''))
blocks.append(card("2025", "填空4", "散射振幅与截面", r'''
<p>在散射理论中，微分散射截面与散射振幅之间的关系为 ________；总截面与分波振幅之间的关系为 ________。</p>''', r'''
<p><b>答案：</b>\(\displaystyle \frac{d\sigma}{d\Omega}=|f(\Omega)|^2\)；</p>
\[
  \sigma_{\rm tot}=\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l
  =\frac{4\pi}{k}\operatorname{Im}f(0).
\]
<p>若把分波振幅写成 \(a_l=(e^{2i\delta_l}-1)/(2ik)\)，也可写 \(\sigma_{\rm tot}=4\pi\sum(2l+1)|a_l|^2\)。</p>
'''))
blocks.append(card("2025", "填空5", "半衰期与寿命", r'''
<p>激发态的半衰期（\(t_{1/2}\)）表示在较大样品中有半数粒子跃迁到低能态所需要的时间，则 \(t_{1/2}\) 与粒子寿命 \(\tau\) 之间的关系为 ________。</p>''', r'''
<p><b>答案：</b>\(t_{1/2}=\tau\ln2\)。</p>
<p>粒子数 \(N(t)=N_0e^{-t/\tau}\)，令 \(N=N_0/2\) 得 \(e^{-t_{1/2}/\tau}=1/2\)，故 \(t_{1/2}=\tau\ln2\)。</p>
'''))

blocks.append('''<h3>四、简答与证明（2题，16分）</h3>''')
blocks.append(card("2025", "简答1", "概率与概率流", r'''
<p>(1)（1分）写下在 \(t\) 时刻发现粒子处在区间（\(a\lt x\lt b\)）内的概率 \(P_{ab}\) 的表达式。</p>
<p>(2)（5分）若概率流写成</p>
\[
  J(x,t)=\frac{i\hbar}{2m}\left(\Psi\frac{\partial\Psi^*}{\partial x}-\Psi^*\frac{\partial\Psi}{\partial x}\right),
\]
<p>请证明</p>
\[
  \frac{dP_{ab}}{dt}=J(a,t)-J(b,t).
\]''', r'''
<p><b>答案：</b></p>
\[
  P_{ab}=\int_a^b|\Psi(x,t)|^2dx.
\]
<p>TDSE 及共轭：</p>
\[
  i\hbar\partial_t\Psi=-\frac{\hbar^2}{2m}\partial_x^2\Psi+V\Psi,\qquad
  -i\hbar\partial_t\Psi^*=-\frac{\hbar^2}{2m}\partial_x^2\Psi^*+V\Psi^*.
\]
<p>由 \(\partial_t(\Psi^*\Psi)=\Psi^*\partial_t\Psi+\Psi\partial_t\Psi^*\)，两式相乘相减得</p>
\[
  \partial_t|\Psi|^2
  =-\frac{i\hbar}{2m}\partial_x(\Psi^*\partial_x\Psi-\Psi\partial_x\Psi^*)
  =-\partial_xJ.
\]
<p>对 \(x\) 从 \(a\) 到 \(b\) 积分：</p>
\[
  \frac{dP_{ab}}{dt}=-\int_a^b\partial_xJ\,dx=J(a,t)-J(b,t).
\]
'''))
blocks.append(card("2025", "简答2", "Q=i d/dφ 的厄米性", r'''
<p>定义垂直极坐标平面的角动量算符</p>
\[
  \hat Q=i\frac{d}{d\phi}
\]
<p>(1)（4分）\(\hat Q\) 是厄米算符吗？为什么？</p>
<p>(2)（4分）写出它的本征值和本征函数；</p>
<p>(3)（2分）请指出本征态是简并或非简并。</p>''', r'''
<p><b>答案：</b>（1）是；（2）本征值全体整数，本征函数 \(e^{im\phi}\)（本征值 \(-m\)），或写 \(e^{-i\lambda\phi}\)（本征值 \(\lambda\)）；（3）非简并。</p>
<p>证明：对周期函数 \(f,g\)，分部积分</p>
\[
  \langle f|Qg\rangle=\int_0^{2\pi}f^*\,ig'\,d\phi
  =i[f^*g]_0^{2\pi}-i\int f'^*g\,d\phi
  =-i\int f'^*g\,d\phi
  =\langle Qf|g\rangle.
\]
<p>令 \(i\psi'=\lambda\psi\)，解 \(\psi_\lambda=e^{-i\lambda\phi}\)；周期性要求 \(\lambda\in\mathbb Z\)。每个整数本征值只对应一个独立周期函数，故非简并。</p>
'''))

blocks.append('''<h3>五、计算题（3题，40分）</h3>''')
blocks.append(card("2025", "计算1", "一维无限深阱的展开", r'''
<p>在一维无限深方势阱中运动的粒子，其初始波函数是</p>
\[
  \Psi(x,0)=Ax(a-x),\qquad 0\le x\le a.
\]
<p>求：(1)归一化常数 \(A\)（2分）；(2)在完备基上的展开系数 \(c_n\)（5分）；(3)任意时刻的波函数 \(\Psi(x,t)\)（3分）。</p>''', r'''
<p><b>(1)</b> \(\displaystyle 1=A^2\int_0^ax^2(a-x)^2dx=A^2\frac{a^5}{30}\)，故</p>
\[
  A=\sqrt{\frac{30}{a^5}}.
\]
<p><b>(2)</b> \(\psi_n=\sqrt{2/a}\sin(n\pi x/a)\)，</p>
\[
  c_n=\sqrt{\frac2a}\int_0^a\sqrt{\frac{30}{a^5}}x(a-x)\sin\frac{n\pi x}{a}dx.
\]
<p>令 \(y=n\pi x/a\)，用 \(\int_0^\pi y(\pi-y)\sin(ny)dy=4/n^3\)（\(n\) 奇；偶 \(n\) 为 0）：</p>
\[
  c_n=\begin{cases}\dfrac{8\sqrt{15}}{\pi^3n^3},&n\text{ 奇},\\0,&n\text{ 偶}.\end{cases}
\]
<p><b>(3)</b></p>
\[
  \Psi(x,t)=\sum_{n\text{ 奇}}\frac{8\sqrt{15}}{\pi^3n^3}\sqrt{\frac2a}\sin\frac{n\pi x}{a}e^{-iE_nt/\hbar},\qquad
  E_n=\frac{n^2\pi^2\hbar^2}{2ma^2}.
\]
'''))
blocks.append(card("2025", "计算2", "自旋的本征值与测量", r'''
<p>关于自旋：</p>
<p>(1)（5分）计算自旋第三分量 \(S_z\) 的本征值与本征函数；</p>
<p>(2)（5分）一个自旋 \(\frac12\) 的粒子处在态 \(\chi=\frac1{\sqrt6}\binom{1+i}{2}\)，若测量 \(S_z\)，得到测量值为 \(\frac\hbar2\) 和 \(-\frac\hbar2\) 的概率分别是多少？</p>''', r'''
<p><b>(1)</b></p>
\[
  S_z=\frac\hbar2\begin{pmatrix}1&0\\0&-1\end{pmatrix},
  \quad
  \chi_+=\binom10,\quad\chi_-=\binom01,
  \quad
  S_z\chi_\pm=\pm\frac\hbar2\chi_\pm.
\]
<p><b>(2)</b></p>
\[
  P_+=\frac{|1+i|^2}{6}=\frac{2}{6}=\frac13,\qquad
  P_-=\frac{4}{6}=\frac23.
\]
'''))
blocks.append(card("2025", "计算3", "三维无限深阱的简并微扰", r'''
<p>对于三维无穷深势阱</p>
\[
  V(x,y,z)=\begin{cases}0,&x,y,z\in[0,a],\\\infty,&\text{otherwise}.\end{cases}
\]
<p>(1)（2分）写出定态波函数和能量的一般表达式；</p>
<p>(2)（2分）写出基态波函数和能量的表达式；</p>
<p>(3)（4分）写出第一激发态波函数和能量的表达式，并判断是否为简并；</p>
<p>(4)（4分）引入微扰</p>
\[
  H'=\begin{cases}V_0,&x,y\in[0,a/2],\\0,&\text{otherwise},\end{cases}
\]
<p>计算基态能量的一级修正；</p>
<p>(5)（8分）计算第一激发态能量的一级修正，并找出“好量子态”。</p>''', r'''
<p><b>(1)</b></p>
\[
  \psi_{n_xn_yn_z}=\sqrt{\frac8{a^3}}\sin\frac{n_x\pi x}{a}\sin\frac{n_y\pi y}{a}\sin\frac{n_z\pi z}{a},
\]
\[
  E_{n_xn_yn_z}=E_0(n_x^2+n_y^2+n_z^2),\qquad
  E_0=\frac{\pi^2\hbar^2}{2ma^2}.
\]
<p><b>(2)</b> 基态 \((111)\)：\(\psi_{111}=\sqrt{8/a^3}\sin\frac{\pi x}{a}\sin\frac{\pi y}{a}\sin\frac{\pi z}{a}\)，\(E=3E_0\)。</p>
<p><b>(3)</b> 第一激发态：\((211),(121),(112)\)，\(E=6E_0\)，三重简并。</p>
<p><b>(4)</b> 基态在 \(x,y\in[0,a/2]\) 的概率为 \(\frac12\cdot\frac12=\frac14\)，故</p>
\[
  E_{111}^{(1)}=\frac{V_0}{4}.
\]
<p><b>(5)</b> 记 \(A=|211\rangle,B=|121\rangle,C=|112\rangle\)。对角元均为 \(d=V_0/4\)。\(A,C\) 与 \(B,C\) 的 \(z\) 部分 \(n_z=1\) 与 \(2\) 正交，故 \(H'_{AC}=H'_{BC}=0\)。而</p>
\[
  H'_{AB}=V_0\left(\int_0^{a/2}\frac2a\sin\frac{2\pi x}{a}\sin\frac{\pi x}{a}dx\right)
  \left(\int_0^{a/2}\frac2a\sin^2\frac{\pi y}{a}dy\right)
  =\frac{2V_0}{3\pi}\equiv c.
\]
<p>于是</p>
\[
  H'=\begin{pmatrix}d&c&0\\c&d&0\\0&0&d\end{pmatrix},
\]
<p>本征值 \(d+c,d-c,d\)。好量子态：</p>
\[
  |+\rangle=\frac{|211\rangle+|121\rangle}{\sqrt2},\quad
  |-\rangle=\frac{|211\rangle-|121\rangle}{\sqrt2},\quad
  |112\rangle.
\]
\[
  E^{(1)}_+=\frac{V_0}{4}+\frac{2V_0}{3\pi},\quad
  E^{(1)}_-=\frac{V_0}{4}-\frac{2V_0}{3\pi},\quad
  E^{(1)}_C=\frac{V_0}{4}.
\]
'''))
blocks.append('</section>')

blocks.append('''
<section class="exam-sec" id="y2024">
  <div class="sec-head"><div class="sec-num">03</div><div><h2>2024A 卷 · 原题与答案对照</h2><p>2024—2025 学年第 1 学期，徐繁荣，2025-01-09。原题在左，答案默认折叠在右。</p></div></div>
  <div class="toolbar"><button class="btn-mini" data-paper-toggle="2024">展开本卷答案</button><button class="btn-mini" data-paper-toggle="2024" data-close="1">收起本卷答案</button></div>
  <h3>一、判断题（10×1=10）</h3>
''')
for num, title, orig, ans, reason in judge_2024:
    blocks.append(card("2024A", f"判断{num}", title, f'<p>{orig}</p>', f'<p><b>答案：{ans}</b></p><p>{reason}</p>'))
blocks.append('<h3>二、选择题（10×2=20）</h3>')
for num, title, stem, opts, ans in choices_2024:
    blocks.append(choice("2024A", f"选择{num}", title, stem, opts, f'<p>{ans}</p>'+choice_details_2024.get(num, '')))

blocks.append('''<h3>三、填空题（7空×2=14）</h3>''')
blocks.append(card("2024A", "填空1", "自旋归一化与 ⟨Sx⟩、⟨Sy⟩", r'''
<p>一个粒子处在自旋 \(\chi=A\binom{3i}{4}\)，则归一化常数是 ________，\(S_x\) 的期望值 \(\langle S_x\rangle\) 是 ________，\(S_y\) 的期望值 \(\langle S_y\rangle\) 是 ________。</p>''', r'''
<p><b>答案：</b>\(A=1/5\)（任意相位），\(\langle S_x\rangle=0\)，\(\langle S_y\rangle=-12\hbar/25\)。</p>
<p>\(A=1/5\)；\(\chi=\frac15\binom{3i}{4}\)，</p>
\[
  \langle S_x\rangle=\frac\hbar2(\chi^\dagger\sigma_x\chi)=0,\qquad
  \langle S_y\rangle=\frac\hbar2(\chi^\dagger\sigma_y\chi)=-\frac{12}{25}\hbar.
\]
'''))
blocks.append(card("2024A", "填空2", "内积与共轭", r'''
<p>由正交归一基 \(|1\rangle,|2\rangle,|3\rangle\) 张成的三维矢量空间，右矢 \(|\alpha\rangle\) 和 \(|\beta\rangle\) 由下式给定</p>
\[
  |\alpha\rangle=i|1\rangle-2|2\rangle-i|3\rangle,\qquad
  |\beta\rangle=i|1\rangle+2|3\rangle,
\]
<p>则 \(\langle\alpha|\beta\rangle=\) ________，\(\langle\beta|\alpha\rangle=\) ________。</p>''', r'''
<p><b>答案：</b>\(\langle\alpha|\beta\rangle=1+2i\)，\(\langle\beta|\alpha\rangle=1-2i\)。</p>
<p>\(\alpha=(i,-2,-i)\)，\(\beta=(i,0,2)\)，\(\alpha^*=(-i,-2,i)\)：</p>
\[
  \langle\alpha|\beta\rangle=(-i)(i)+(-2)(0)+(i)(2)=1+2i,
\]
<p>取共轭得 \(\langle\beta|\alpha\rangle=1-2i\)。</p>
'''))
blocks.append(card("2024A", "填空3", "升降算符系数", r'''
<p>角动量升阶和降阶算符使 \(m\) 的值改变 1，形式上可以表示为 \(L_\pm f_\ell^m=(A_\ell^m)f_\ell^{m\pm1}\)，则 \(A_\ell^m=\) ________。</p>''', r'''
<p><b>答案：</b>\(\displaystyle A_\ell^m=\hbar\sqrt{(\ell\mp m)(\ell\pm m+1)}\)。</p>
<p>即 \(L_+| \ell,m\rangle=\hbar\sqrt{(\ell-m)(\ell+m+1)}|\ell,m+1\rangle\)，\(L_-| \ell,m\rangle=\hbar\sqrt{(\ell+m)(\ell-m+1)}|\ell,m-1\rangle\)。</p>
'''))
blocks.append(card("2024A", "填空4", "半衰期与寿命", r'''
<p>激发态的<b>半衰期</b>（\(t_{1/2}\)）表示在较大样品中有半数粒子跃迁到低能态所需要的时间，则 \(t_{1/2}\) 与粒子寿命 \(\tau\) 之间的关系为 ________。</p>''', r'''
<p><b>答案：</b>\(t_{1/2}=\tau\ln2\)。</p>
<p>\(N=N_0e^{-t/\tau}\)，半衰期 \(t_{1/2}\) 满足 \(N=N_0/2\)，故 \(t_{1/2}=\tau\ln2\)。</p>
'''))

blocks.append('''<h3>四、简答题（3题，16分）</h3>''')
blocks.append(card("2024A", "简答1", "厄米算符与乘积", r'''
<p>(1)（2分）什么是厄米算符？</p>
<p>(2)（4分）在什么条件下，两个厄米算符的乘积仍然是厄米算符？请给出证明。</p>''', r'''
<p><b>(1)</b> \(Q^\dagger=Q\)，即对任意态 \(f,g\) 有 \(\langle f|Qg\rangle=\langle Qf|g\rangle\)。</p>
<p><b>(2)</b> 条件：\([A,B]=0\)（两个厄米算符对易）。证明：</p>
\[
  (AB)^\dagger=B^\dagger A^\dagger=BA,
\]
<p>因此 \(AB\) 厄米当且仅当 \(AB=BA\)。</p>
'''))
blocks.append(card("2024A", "简答2", "选择定则与矩阵元", r'''
<p>(1)（2分）请写出含时微扰论中关于 \(\ell\) 的选择定则是什么？</p>
<p>(2)（2分）判断矩阵元 \(\langle310|r|421\rangle\) 是否为 0？</p>''', r'''
<p><b>(1)</b> 电偶极跃迁的选择定则：\(\Delta\ell=\pm1\)；\(\Delta m=0,\pm1\)。</p>
<p><b>(2)</b> \(\langle310|r|421\rangle\)：\(n=3,\ell=1,m=0\) 到 \(n=4,\ell=2,m=1\)，有 \(\Delta\ell=+1\)、\(\Delta m=+1\)，均为允许跃迁，故该矩阵元<b>一般不为零</b>。</p>
'''))
blocks.append(card("2024A", "简答3", "散射理论概念", r'''
<p>请解释量子散射理论中相关概念：</p>
<p>(1)（2分）微分散射截面与亮度有何关系？</p>
<p>(2)（2分）微分散射截面与散射振幅有何关系？</p>
<p>(3)（2分）总截面与分波振幅有何关系？</p>''', r'''
<p><b>(1)</b> 若“亮度”指入射通量 \(j\)（单位面积、单位时间的入射粒子数），则</p>
\[
  \frac{d\sigma}{d\Omega}=\frac{1}{j}\frac{d\dot N}{d\Omega},
\]
<p>即单位入射通量、单位立体角内的散射率。</p>
<p><b>(2)</b> \(\displaystyle \frac{d\sigma}{d\Omega}=|f(\theta,\phi)|^2\)。</p>
<p><b>(3)</b> 分波振幅 \(a_l=(e^{2i\delta_l}-1)/(2ik)\)：</p>
\[
  \sigma_{\rm tot}=\frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l+1)\sin^2\delta_l
  =4\pi\sum_{l=0}^{\infty}(2l+1)|a_l|^2
  =\frac{4\pi}{k}\operatorname{Im}f(0).
\]
'''))

blocks.append('''<h3>五、计算题（3题，40分）</h3>''')
blocks.append(card("2024A", "计算1", "无限深阱的期望值与不确定度", r'''
<p>对于一维无限深方势阱的第 \(n\) 个静态解，请计算 \(\langle x\rangle,\langle x^2\rangle,\langle p\rangle,\langle p^2\rangle,\sigma_x,\sigma_p\)，并指出哪一个解最接近不确定极限 \(\hbar/2\)。（14分）</p>
<p>（提示：\(\langle p\rangle=m\frac{d\langle x\rangle}{dt}\)；\(H=\frac{p^2}{2m}+V\)。）</p>''', r'''
<p>\(\psi_n=\sqrt{2/a}\sin(n\pi x/a)\)，\(E_n=n^2\pi^2\hbar^2/(2ma^2)\)。</p>
<p><b>(1)</b> 对称性 \(\langle x\rangle=a/2\)；</p>
\[
  \langle x^2\rangle=\frac2a\int_0^ax^2\sin^2\frac{n\pi x}{a}dx
  =a^2\left(\frac13-\frac{1}{2n^2\pi^2}\right).
\]
<p><b>(2)</b> \(\langle p\rangle=m\frac{d\langle x\rangle}{dt}=0\)；</p>
\[
  \langle p^2\rangle=2mE_n=\left(\frac{n\pi\hbar}{a}\right)^2.
\]
<p><b>(3)</b></p>
\[
  \sigma_x=a\sqrt{\frac1{12}-\frac1{2n^2\pi^2}},\qquad
  \sigma_p=\frac{n\pi\hbar}{a},
\]
\[
  \sigma_x\sigma_p=\hbar\sqrt{\frac{n^2\pi^2}{12}-\frac12}.
\]
<p>随 \(n\) 增大而增大；最接近 \(\hbar/2\) 的是基态 \(n=1\)（约 \(0.568\hbar\)）。</p>
'''))
blocks.append(card("2024A", "计算2", "对易子与维里定理", r'''
<p>请证明下列对易关系（12分，每小题3分）：</p>
<p>(1) \([f(x),p]=i\hbar\frac{df}{dx}\)；</p>
<p>(2) \([H,x]=-\frac{i\hbar}{m}p\)；</p>
<p>(3) \([H,p]=i\hbar\frac{\partial V}{\partial x}\)；</p>
<p>(4) 维里定理：\(\frac{d}{dt}\langle xp\rangle=2\langle T\rangle-\langle x\frac{dV}{dx}\rangle\)。</p>
<p>（提示：\(\frac{d}{dt}\langle Q\rangle=\frac{i}{\hbar}\langle[H,Q]\rangle+\langle\frac{\partial Q}{\partial t}\rangle\)。）</p>''', r'''
<p><b>(1)</b> \([f,p]g=f(-i\hbar g')-(-i\hbar)(fg')'=i\hbar f'g\)。</p>
<p><b>(2)</b> \([H,x]=\frac1{2m}[p^2,x]=-\frac{i\hbar}{m}p\)。</p>
<p><b>(3)</b> \([H,p]=[V,p]=i\hbar V'(x)\)。</p>
<p><b>(4)</b> 取 \(Q=xp\)，\(\partial_tQ=0\)，</p>
\[
  [H,xp]=[H,x]p+x[H,p]=-\frac{i\hbar}{m}p^2+i\hbar xV',
\]
\[
  \frac{i}{\hbar}[H,xp]=\frac{p^2}{m}-xV'=2T-xV'.
\]
<p>因此</p>
\[
  \frac d{dt}\langle xp\rangle=2\langle T\rangle-\left\langle x\frac{dV}{dx}\right\rangle.
\]
'''))
blocks.append(card("2024A", "计算3", "Feynman–Hellmann 定理", r'''
<p>对于一个特定的量子系统，哈密顿量 \(H\) 与本征能 \(E_n\)（非简并情况）均为某个参数 \(\lambda\) 的函数，则有关系式 \(\frac{\partial E_n}{\partial\lambda}=\langle\psi_n|\frac{\partial H}{\partial\lambda}|\psi_n\rangle\)，此即 Feynman–Hellmann 定理。（14分）</p>
<p>(1)（4分）证明 Feynman–Hellmann 定理；</p>
<p>(2)（5分）对于一维谐振子，取 \(\lambda=\omega\)，求 \(\langle V\rangle\)；</p>
<p>(3)（5分）对于一维谐振子，取 \(\lambda=\hbar\)，求 \(\langle T\rangle\)。</p>''', r'''
<p><b>(1)</b> 对 \(H|\psi_n\rangle=E_n|\psi_n\rangle\) 关于 \(\lambda\) 求导：</p>
\[
  (\partial_\lambda H)|\psi_n\rangle+H|\partial_\lambda\psi_n\rangle
  =(\partial_\lambda E_n)|\psi_n\rangle+E_n|\partial_\lambda\psi_n\rangle.
\]
<p>左乘 \(\langle\psi_n|\)，利用 \(\langle\psi_n|H=E_n\langle\psi_n|\) 与归一化，得</p>
\[
  \frac{\partial E_n}{\partial\lambda}
  =\left\langle\psi_n\left|\frac{\partial H}{\partial\lambda}\right|\psi_n\right\rangle.
\]
<p><b>(2)</b> \(H=\frac{p^2}{2m}+\frac12m\omega^2x^2\)，\(E_n=(n+\frac12)\hbar\omega\)。\(\partial_\omega H=m\omega x^2=2V\)，故</p>
\[
  \langle V\rangle=\frac12\frac{\partial E_n}{\partial\omega}
  =\frac12\left(n+\frac12\right)\hbar\omega=\frac12E_n.
\]
<p><b>(3)</b> \(\partial_\hbar H=-\frac\hbar m\partial_x^2=\frac{2T}{\hbar}\)，\(\partial_\hbar E_n=(n+\frac12)\omega\)。因此</p>
\[
  \langle T\rangle=\frac\hbar2\frac{\partial E_n}{\partial\hbar}
  =\frac12\left(n+\frac12\right)\hbar\omega=\frac12E_n.
\]
'''))
blocks.append('</section>')

body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb"><a href="index.html">物理 · 提纲阅读器</a><span>/</span><a href="outline_qm.html">量子力学</a><span>/</span><span>2024A / 2025 真题原题对照</span></div>
    <p class="kicker">Quantum Mechanics · Past Papers · Question &amp; Answer</p>
    <h1>量子力学 2024A / 2025 真题<br>原题与答案对照详解</h1>
    <p class="sub">左栏是原题，右栏是可折叠的答案与详解。保留原卷题干、选项、填空和计算题；建议先自己做，再点“显示答案与详解”。</p>
    <div class="hero-actions">
      <button class="btn btn-light" id="printBtn" type="button">打印 / 存 PDF</button>
      <a class="btn btn-ghost" href="outline_qm.html">← 返回量子力学提纲</a>
      <a class="btn btn-ghost" href="#analysis">考点分析</a>
      <a class="btn btn-ghost" href="#y2025">2025 原题</a>
      <a class="btn btn-ghost" href="#y2024">2024A 原题</a>
    </div>
    <div class="hero-meta"><span>左：原题</span><span>右：折叠答案</span><span>可展开整卷</span></div>
  </div>
</header>

<nav class="quicknav" aria-label="导航">
  <div class="quicknav-in">
    <span class="qn-label">导航</span>
    <a class="qlink" href="#analysis">考点分析</a>
    <a class="qlink" href="#y2025">2025 A 卷</a>
    <a class="qlink" href="#y2024">2024A 卷</a>
    <a class="qlink" href="#repeat">重复考点</a>
    <a class="qlink" href="#strategy">复习建议</a>
  </div>
</nav>

<main class="page">

<section class="exam-sec" id="analysis">
  <div class="sec-head"><div class="sec-num">01</div><div><h2>考点分析</h2><p>两张卷子的结构和高频模块。</p></div></div>
  <div class="table-wrap"><table class="exam-table">
    <thead><tr><th>题型</th><th>2025</th><th>2024A</th><th>关注点</th></tr></thead>
    <tbody>
      <tr><td>判断 10×1</td><td>10</td><td>10</td><td>Born、定态、Heisenberg、有限深阱、费米/玻色、自发辐射、散射</td></tr>
      <tr><td>选择 10×2</td><td>20</td><td>20</td><td>算符、谐振子、三维谐振子、类氢、自旋、选择定则、Ehrenfest</td></tr>
      <tr><td>填空 7×2</td><td>14</td><td>14</td><td>自旋、内积、二能级、散射截面、半衰期</td></tr>
      <tr><td>简答/证明</td><td>16</td><td>16</td><td>概率流、厄米算符、选择定则、散射概念</td></tr>
      <tr><td>计算</td><td>40</td><td>40</td><td>一维/三维势阱、自旋、期望值、对易子、Feynman–Hellmann</td></tr>
    </tbody>
  </table></div>
  <div class="keybox"><b>结论：</b>两卷共同核心是“态与测量、角动量与自旋、微扰与散射”。2025 多了“三维方势阱简并微扰”和“概率流”；2024A 多了“对易子/维里定理”和“Feynman–Hellmann 定理”。</div>
</section>

''' + "\n".join(blocks) + r'''

<section class="exam-sec" id="repeat">
  <div class="sec-head"><div class="sec-num">04</div><div><h2>两卷重复考点</h2></div></div>
  <div class="keybox"><ol class="tight">
    <li>三维各向同性谐振子 \(E_n=(n+\frac32)\hbar\omega\)；</li>
    <li>类氢原子 \(E_n(Z)=Z^2E_n\)，Rydberg 常数 \(Z^2R\)；</li>
    <li>Ehrenfest 定理与 TDSE 正负号；</li>
    <li>自旋 \(S_z,S_x,S_y\) 的测量与期望；</li>
    <li>散射：\(d\sigma/d\Omega=|f|^2\)、分波、光学定理；</li>
    <li>电偶极选择定则 \(\Delta\ell=\pm1\)；</li>
    <li>一维无限深阱、三维无限深阱与简并微扰；</li>
    <li>Feynman–Hellmann 与维里定理。</li>
  </ol></div>
</section>

<section class="exam-sec" id="strategy">
  <div class="sec-head"><div class="sec-num">05</div><div><h2>复习建议</h2></div></div>
  <div class="teacher"><b>用法：</b>先只在左栏做题；右栏答案全程折叠。做完一套后点“展开本卷答案”，再用“收起”遮住重做错题。计算题不要只看答案，要自己写一遍边界条件和归一化。</div>
</section>

</main>
<footer class="foot"><span>量子力学 2024A / 2025 真题 · 原题与答案对照</span><span><a href="qm_ch4_5_review_handout.html">第4–5章讲义</a> · <a href="outline_qm.html">返回提纲</a></span></footer>
</body>
</html>
'''

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>量子力学 2024A / 2025 真题 · 原题与答案对照</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="量子力学2024A与2025年A卷原题与答案对照详解：题干、选项、填空与计算题全文，答案可折叠。">',
    prefix, count=1, flags=re.S,
)
extra_css = r'''
  .exam-sec { scroll-margin-top: 78px; margin: 26px 0; }
  .sec-head { display:flex; gap:12px; align-items:flex-start; margin:0 0 12px; }
  .sec-num { flex:0 0 auto; width:40px; height:40px; border-radius:10px; display:flex; align-items:center; justify-content:center; background:#eef4ff; color:#315d8a; font-weight:800; }
  .sec-head h2 { margin:0; font-size:1.25rem; }
  .sec-head p { margin:4px 0 0; color:var(--muted); font-size:.86rem; }
  .exam-table { width:100%; border-collapse:collapse; font-size:.84rem; }
  .exam-table th, .exam-table td { border-bottom:1px solid #e3eee9; padding:8px; vertical-align:top; }
  .exam-table th { background:#f1faf6; color:#256b57; text-align:left; }
  .toolbar { display:flex; gap:8px; flex-wrap:wrap; margin:8px 0 14px; }
  .btn-mini { border:1px solid #cddfd8; background:#f3fbf7; color:#1f6654; border-radius:7px; padding:6px 11px; font-size:.82rem; cursor:pointer; }
  .btn-mini:hover { background:#e4f5ed; }
  .exam-q { border:1px solid #dbe8e3; border-left:3px solid #2c9a7e; border-radius:10px; margin:12px 0; background:#fff; overflow:hidden; }
  .qhead { display:flex; gap:9px; align-items:baseline; padding:9px 13px; background:#f7fcfa; border-bottom:1px solid #e5f0eb; }
  .qnum { font-size:.78rem; font-weight:800; color:#236c59; background:#e4f5ed; padding:2px 7px; border-radius:5px; white-space:nowrap; }
  .qhead .qnum { width:auto; height:auto; min-width:0; display:inline-block; border-radius:5px; font-family:inherit; line-height:1.45; flex:0 0 auto; }
  .qtitle { font-size:.9rem; font-weight:700; color:#2d3b3b; }
  .qa-grid { display:grid; grid-template-columns:minmax(0, .92fr) minmax(0, 1.08fr); }
  .qa-orig { padding:11px 13px; border-right:1px dashed #dcebe5; }
  .qa-ans { padding:11px 13px; background:#fcfefd; }
  .qa-tag { display:inline-block; font-size:.72rem; font-weight:700; color:#7b6a3c; background:#fff5d9; border:1px solid #efdfb6; border-radius:4px; padding:1px 6px; margin-bottom:6px; }
  .qa-orig p, .qa-ans p { font-size:.9rem; line-height:1.7; }
  .options { margin-top:6px; display:grid; gap:3px; font-size:.88rem; }
  .opt { padding:3px 0; color:#2d3b3b; }
  .opt-detail { margin-top:10px; padding-top:9px; border-top:1px dashed #dcebe5; display:grid; gap:7px; }
  .opt-row { display:flex; gap:8px; align-items:flex-start; font-size:.84rem; line-height:1.65; color:#2d3b3b; }
  .opt-key { flex:0 0 auto; display:inline-flex; align-items:center; justify-content:center; width:20px; height:20px; border-radius:50%; background:#f0f4f2; color:#52605d; font-size:.72rem; font-weight:800; }
  .opt-row.picked .opt-key { background:#dcf4e8; color:#1a6a52; }
  .opt-row.picked { color:#175c48; }
  .ans-fold > summary { cursor:pointer; color:#1f6d59; font-weight:700; font-size:.86rem; list-style:none; padding:4px 0; }
  .ans-fold > summary::-webkit-details-marker { display:none; }
  .ans-fold > summary::before { content:'▸'; margin-right:6px; }
  .ans-fold[open] > summary::before { content:'▾'; }
  .ans-body { margin-top:8px; padding-top:8px; border-top:1px dashed #dcebe5; }
  .ans-body p { font-size:.88rem; line-height:1.7; }
  .keybox { margin:12px 0; padding:12px 14px; border-radius:10px; background:#fffdf3; border:1px solid #ead9a8; }
  .teacher { margin:10px 0; padding:10px 13px; border-radius:9px; background:#eef6ff; border:1px solid #cfe0f4; color:#2f4f6f; font-size:.92rem; line-height:1.65; }
  .tight { margin:4px 0; padding-left:20px; }
  .tight li { margin:5px 0; }
  .table-wrap { overflow-x:auto; }
  @media (max-width:900px) { .qa-grid { grid-template-columns:1fr; } .qa-orig { border-right:0; border-bottom:1px dashed #dcebe5; } }
'''
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
# Add the toggle-all script before the template's closing script block.
js = r'''
<script>
(function(){
  document.querySelectorAll('[data-paper-toggle]').forEach(function(btn){
    btn.addEventListener('click', function(){
      var paper = btn.getAttribute('data-paper-toggle');
      var close = btn.hasAttribute('data-close');
      document.querySelectorAll('.exam-q').forEach(function(card){
        var q = card.querySelector('.qnum');
        if (q && q.textContent.indexOf(paper) >= 0) {
          card.querySelectorAll('.ans-fold').forEach(function(d){ d.open = !close; });
        }
      });
    });
  });
})();
</script>
'''
out = prefix + body + suffix
out = out.replace("</body>", js + "\n</body>", 1)
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
