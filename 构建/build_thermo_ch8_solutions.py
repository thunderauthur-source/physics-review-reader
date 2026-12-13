# -*- coding: utf-8 -*-
"""Build worked solutions for selected chapter 8 exercises."""
import base64
import re
from pathlib import Path

APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "thermo_ch8_solutions.html"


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


def card(num, title, tag, problem, idea, steps, result, pitfall):
    step_html = "".join(
        f'<li><div class="step-title">{t}</div><div class="step-body">{b}</div></li>'
        for t, b in steps
    )
    return f'''
<article class="qcard" id="q{num.replace('.', '_')}">
  <div class="qhead">
    <div class="qnum">{num}</div>
    <h2>{title}</h2>
    <span class="tag">{tag}</span>
  </div>
  <div class="qbody">
    <div class="problem"><span class="problem-label">题目</span>{problem}</div>
    <div class="callout gold"><b>思路：</b>{idea}</div>
    <ol class="steps">{step_html}</ol>
    <div class="result"><span class="result-label">结果</span>{result}</div>
    <div class="callout pink"><b>易错点：</b>{pitfall}</div>
  </div>
</article>
'''


cards = {}

cards["8.3"] = card(
    "8.3", "弱简并费米/玻色气体的压强与熵", "巨配分函数展开",
    r'''<p>求弱简并理想费米气体和玻色气体的压强与熵。</p>''',
    r'''用巨配分函数按逸度 \(z=e^{-\alpha}\) 展开。弱简并意味着 \(z\ll1\)，也就是 \(x=n\lambda^3/g\ll1\)；保留到 \(x\) 的一次项。''',
    [
        ("定义热波长和简并参数", r'''<p>\[
          \lambda=\frac{h}{\sqrt{2\pi mkT}},
          \qquad
          x=\frac{n\lambda^3}{g},
          \qquad n=\frac NV.
        \]</p>
        <p>\(g\) 是自旋/内部简并度。</p>'''),
        ("展开 \(\ln\Xi\)", r'''<p>费米：</p>
        \[
          \ln\Xi=\frac{gV}{\lambda^3}
          \left(z-\frac{z^2}{2^{5/2}}+\cdots\right),
        \]
        <p>玻色：</p>
        \[
          \ln\Xi=\frac{gV}{\lambda^3}
          \left(z+\frac{z^2}{2^{5/2}}+\cdots\right).
        \]</p>'''),
        ("求粒子数并解出 \(z\)", r'''<p>用 \(N=-\partial_\alpha\ln\Xi=z\partial_z\ln\Xi\)：</p>
        \[
          N=\frac{gV}{\lambda^3}
          \left(z\mp\frac{z^2}{2^{3/2}}+\cdots\right),
        \]
        <p>其中“\(-\)”费米、“\(+\)”玻色。写成 \(x=N\lambda^3/(gV)\)，反解：</p>
        \[
          z=x\pm\frac{x^2}{2^{3/2}}+\cdots
        \]
        <p>“\(+\)”费米，“\(-\)”玻色。</p>'''),
        ("求压强", r'''<p>\[
          \frac{pV}{kT}=\ln\Xi
          =\frac{gV}{\lambda^3}
          \left(z\mp\frac{z^2}{2^{5/2}}+\cdots\right).
        \]</p>
        <p>代入 \(z(x)\)，整理得</p>
        \[
          p=nkT\left[1\pm\frac{x}{4\sqrt2}+\cdots\right].
        \]</p>'''),
        ("求熵", r'''<p>用</p>
        \[
          S=\frac{U+pV-\mu N}{T},
          \qquad
          U=\frac32pV,
          \qquad
          \mu=kT\ln z.
        \]</p>
        <p>代入展开式，得到</p>
        \[
          S=Nk\left[
          \frac52-\ln x
          \pm\frac{x}{8\sqrt2}+\cdots
          \right].
        \]</p>'''),
    ],
    r'''\[
      \boxed{
      p=nkT\left[1\pm\frac{1}{4\sqrt2}\frac{n\lambda^3}{g}\right]
      }
    \]
    \[
      \boxed{
      S=Nk\left[
      \frac52-\ln\left(\frac{n\lambda^3}{g}\right)
      \pm\frac{1}{8\sqrt2}\frac{n\lambda^3}{g}
      \right]
      }
    \]
    <p>其中上下符号：<b>上面的 \(+\) 对应费米子，下面的 \(-\) 对应玻色子</b>。</p>''',
    r'''<p>不要把 \(x\) 写成 \(n\lambda^3\) 而漏掉简并度 \(g\)；也不要把熵修正的系数 \(1/(8\sqrt2)\) 写成 \(1/(4\sqrt2)\)。</p>
    <p>压强修正是一阶小量，必须满足 \(x\ll1\)；强简并时这个展开失效。</p>''',
)

cards["8.4"] = card(
    "8.4", "二维理想玻色气体为什么没有 BEC", "态密度",
    r'''<p>证明：在热力学极限下，均匀的二维理想玻色气体不会发生玻色–爱因斯坦凝聚。</p>''',
    r'''二维自由粒子的态密度是常数，不会随能量趋于零而消失。于是低能激发态的容量在 \(\mu\to0\) 时对数发散，可以把任意多的粒子装进激发态，不需要宏观占据基态。''',
    [
        ("二维态密度", r'''<p>面积 \(A\)、自旋简并度 \(g_s\) 的二维自由气体：</p>
        \[
          D(\varepsilon)=\frac{g_sAm}{2\pi\hbar^2}
          =\text{常数}.
        \]</p>
        <p>它与 \(\varepsilon\) 无关，特别地 \(D(0)\ne0\)。</p>'''),
        ("激发态粒子数", r'''<p>玻色分布：</p>
        \[
          N_{\rm ex}=\int_0^\infty
          \frac{D(\varepsilon)\,d\varepsilon}
          {e^{(\varepsilon-\mu)/(kT)}-1}.
        \]</p>
        <p>当 \(\mu\to0^-\) 时，这个积分在 \(\varepsilon\to0\) 处像</p>
        \[
          \int_0\frac{d\varepsilon}{\varepsilon}
        \]
        <p>一样对数发散，而不是收敛到有限值。</p>'''),
        ("结论", r'''<p>对任意有限温度 \(T>0\)，总可以取一个负的 \(\mu\)，使 \(N_{\rm ex}=N\)。因此不需要让 \(\mu\to0\)，也就不需要宏观占据 \(\varepsilon=0\) 的基态。</p>
        <p>二维玻色气体只在 \(T=0\) 时全部粒子落在基态；在有限温度没有 BEC。</p>'''),
    ],
    r'''<p>均匀二维理想玻色气体在 \(T>0\) 不发生 BEC；临界温度 \(T_c=0\)。</p>
    <p>对比：三维态密度 \(D(\varepsilon)\propto\varepsilon^{1/2}\)，低能处趋于零，积分在 \(\mu\to0\) 时有限，所以才有 \(T_c>0\)。</p>''',
    r'''<p>不要套三维的 \(T_c\propto n^{2/3}\) 公式。二维的态密度是常数，积分发散是“没有 BEC”的根本原因。</p>
    <p>这里说的是均匀二维自由气体；如果加上横向谐振子束缚，能谱变成离散的，情况会不同。</p>''',
)

cards["8.5"] = card(
    "8.5", "三维谐振势中的玻色–爱因斯坦凝聚", "谐振势 BEC",
    r'''<p>原子在三维谐振势</p>
    \[
      V=\frac12m(\omega_1^2x^2+\omega_2^2y^2+\omega_3^2z^2)
    \]
    <p>中运动。证明：\(T\le T_c\) 时，有宏观量级的原子凝聚在能量为</p>
    \[
      \varepsilon_0=\frac{\hbar}{2}(\omega_1+\omega_2+\omega_3)
    \]
    <p>的基态；在 \(N\to\infty,\bar\omega\to0\)、\(N\bar\omega^3\) 有限的热力学极限下，</p>
    \[
      N=1.202\left(\frac{kT_c}{\hbar\bar\omega}\right)^3,
      \qquad
      \bar\omega=(\omega_1\omega_2\omega_3)^{1/3}.
    \]
    <p>并证明 \(N_0/N=1-(T/T_c)^3\)。</p>''',
    r'''把三维谐振子能级当成“量子态”，用态密度积分算激发态能容纳多少粒子。令 \(\mu\to\varepsilon_0\)，激发态容量达到最大值；这个最大值随 \(T^3\) 增长，于是存在临界温度。''',
    [
        ("写单粒子能级", r'''<p>\[
          \varepsilon_{n_1n_2n_3}
          =\varepsilon_0+\hbar\omega_1n_1+\hbar\omega_2n_2
          +\hbar\omega_3n_3,
        \]
        \[
          n_i=0,1,2,\ldots
        \]</p>
        <p>基态能量正是题给的 \(\varepsilon_0\)。</p>'''),
        ("求态密度", r'''<p>令激发能 \(E=\varepsilon-\varepsilon_0\)。满足</p>
        \[
          \hbar\omega_1n_1+\hbar\omega_2n_2+\hbar\omega_3n_3\le E
        \]
        <p>的整数点数，近似为四面体体积：</p>
        \[
          \mathcal N(E)=\frac{E^3}
          {6\hbar^3\omega_1\omega_2\omega_3}
          =\frac{E^3}{6(\hbar\bar\omega)^3}.
        \]</p>
        <p>因此</p>
        \[
          g(E)=\frac{d\mathcal N}{dE}
          =\frac{E^2}{2(\hbar\bar\omega)^3}.
        \]</p>'''),
        ("激发态粒子数", r'''<p>\(T\le T_c\) 时 \(\mu\to\varepsilon_0\)，所以</p>
        \[
          N_{\rm ex}
          =\int_0^\infty\frac{g(E)dE}{e^{E/(kT)}-1}
          =\frac{(kT)^3}{2(\hbar\bar\omega)^3}
          \int_0^\infty\frac{x^2dx}{e^x-1}.
        \]</p>
        <p>用</p>
        \[
          \int_0^\infty\frac{x^2dx}{e^x-1}=2\zeta(3)=2.404,
        \]
        <p>得到</p>
        \[
          N_{\rm ex}=\zeta(3)\left(\frac{kT}{\hbar\bar\omega}\right)^3
          =1.202\left(\frac{kT}{\hbar\bar\omega}\right)^3.
        \]</p>'''),
        ("临界温度", r'''<p>令 \(N_{\rm ex}=N\)：</p>
        \[
          \boxed{
          N=1.202\left(\frac{kT_c}{\hbar\bar\omega}\right)^3
          }
        \]</p>
        <p>热力学极限 \(N\to\infty,\bar\omega\to0\)、\(N\bar\omega^3\) 有限，保证 \(T_c\) 有限。</p>'''),
        ("凝聚体比例", r'''<p>\(T\lt T_c\) 时，激发态最多容纳 \(N(T/T_c)^3\)，其余在基态：</p>
        \[
          N_0=N-N_{\rm ex}
          =N\left[1-\left(\frac{T}{T_c}\right)^3\right].
        \]</p>
        \[
          \boxed{\frac{N_0}{N}=1-\left(\frac{T}{T_c}\right)^3}
        \]</p>'''),
    ],
    r'''\[
      \boxed{
      N=1.202\left(\frac{kT_c}{\hbar\bar\omega}\right)^3,\quad
      \bar\omega=(\omega_1\omega_2\omega_3)^{1/3}
      }
    \]
    \[
      \boxed{\frac{N_0}{N}=1-\left(\frac{T}{T_c}\right)^3}
    \]
    <p>基态能量为 \(\varepsilon_0=\frac{\hbar}{2}(\omega_1+\omega_2+\omega_3)\)。</p>''',
    r'''<p>不要把三维谐振子的态密度写成 \(E^{1/2}\)；那是自由粒子。谐振势中 \(g(E)\propto E^2\)，所以 \(N_{\rm ex}\propto T^3\)。</p>
    <p>临界温度公式里的 \(\bar\omega\) 是几何平均，不是算术平均；热力学极限条件不能漏。</p>''',
)

cards["8.7"] = card(
    "8.7", "光子气体的平均总光子数", "Planck 分布",
    r'''<p>计算温度为 \(T\) 时，体积 \(V\) 内光子气体的平均总光子数，并估算：</p>
    <p>(a) \(T=1000\,\mathrm K\) 的平衡辐射；</p>
    <p>(b) \(T=3\,\mathrm K\) 的宇宙背景辐射中的光子数密度。</p>''',
    r'''光子数不是守恒量，\(\mu=0\)。用 Planck 分布 \(\bar n=1/(e^{\hbar\omega/kT}-1)\) 乘光子态密度积分；积分给出 \(\zeta(3)\)。''',
    [
        ("光子态密度", r'''<p>两个偏振：</p>
        \[
          g(\omega)d\omega=\frac{V\omega^2}{\pi^2c^3}d\omega.
        \]</p>'''),
        ("积分", r'''<p>\[
          N=\int_0^\infty\frac{g(\omega)d\omega}
          {e^{\hbar\omega/(kT)}-1}
          =\frac{V}{\pi^2c^3}
          \left(\frac{kT}{\hbar}\right)^3
          \int_0^\infty\frac{x^2dx}{e^x-1}.
        \]</p>
        <p>其中 \(x=\hbar\omega/(kT)\)，且</p>
        \[
          \int_0^\infty\frac{x^2dx}{e^x-1}=2\zeta(3).
        \]</p>'''),
        ("总光子数和数密度", r'''<p>\[
          N=\frac{2\zeta(3)}{\pi^2}V
          \left(\frac{kT}{\hbar c}\right)^3,
        \]
        \[
          n_\gamma=\frac NV
          =\frac{2\zeta(3)}{\pi^2}
          \left(\frac{kT}{\hbar c}\right)^3
          \approx2.03\times10^7T^3\ \mathrm{m^{-3}}.
        \]</p>'''),
        ("数值估算", r'''<p>(a) \(T=1000\,\mathrm K\)：</p>
        \[
          n_\gamma\approx2.03\times10^{16}\ \mathrm{m^{-3}}.
        \]</p>
        <p>(b) \(T=3\,\mathrm K\)：</p>
        \[
          n_\gamma\approx5.48\times10^8\ \mathrm{m^{-3}}.
        \]</p>'''),
    ],
    r'''\[
      \boxed{N=\frac{2\zeta(3)}{\pi^2}V
      \left(\frac{kT}{\hbar c}\right)^3}
    \]
    \[
      \boxed{n_\gamma\approx2.03\times10^7T^3\ \mathrm{m^{-3}}}
    \]
    <p>1000 K：\(2.03\times10^{16}\,\mathrm{m^{-3}}\)；3 K：\(5.48\times10^8\,\mathrm{m^{-3}}\)。</p>''',
    r'''<p>不要漏掉两个偏振因子 2；也不要用 \(\mu\ne0\) 的玻色分布。光子数密度正比于 \(T^3\)，不是 \(T^4\)；\(T^4\) 是能量密度。</p>''',
)

cards["8.9"] = card(
    "8.9", "由太阳辐射峰值求表面温度", "Wien 位移律",
    r'''<p>太阳辐射能的极大值在 \(\lambda\approx480\,\mathrm{nm}\) 处。假设太阳是黑体，求太阳表面温度。</p>''',
    r'''用 Wien 位移律 \(\lambda_{\max}T=b\)，其中 \(b=hc/(4.965k)=2.898\times10^{-3}\,\mathrm{m\cdot K}\)。''',
    [
        ("Wien 位移律", r'''<p>\[
          \lambda_{\max}T
          =\frac{hc}{4.965k}
          =2.898\times10^{-3}\ \mathrm{m\cdot K}.
        \]</p>'''),
        ("代入", r'''<p>\[
          T=\frac{2.898\times10^{-3}}{480\times10^{-9}}
          \approx6.04\times10^3\ \mathrm K.
        \]</p>'''),
    ],
    r'''\[
      \boxed{T\approx6.0\times10^3\ \mathrm K}
    \]
    <p>约 6037 K，和太阳表面温度的量级一致。</p>''',
    r'''<p>不要把 \(480\,\mathrm{nm}\) 代成 \(480\times10^{-7}\,\mathrm{cm}\) 或忘记换成米；也不要用 \(T=b/\lambda\) 时把 \(b\) 的单位弄错。</p>''',
)

cards["8.13"] = card(
    "8.13", "银的费米能、费米速率与简并压", "T=0 自由电子气",
    r'''<p>银的电子数密度为 \(n=5.9\times10^{28}\,\mathrm{m^{-3}}\)。试求 0 K 时电子的费米能级、费米速率和简并压。</p>''',
    r'''自由电子自旋 2，三维费米球：\(k_F=(3\pi^2n)^{1/3}\)，\(E_F=\hbar^2k_F^2/(2m)\)，\(v_F=\hbar k_F/m\)，\(p=2nE_F/5\)。''',
    [
        ("费米波矢", r'''<p>\[
          k_F=(3\pi^2n)^{1/3}
          =(3\pi^2\times5.9\times10^{28})^{1/3}
          \approx1.20\times10^{10}\ \mathrm{m^{-1}}.
        \]</p>'''),
        ("费米能", r'''<p>\[
          E_F=\frac{\hbar^2k_F^2}{2m}
          \approx8.85\times10^{-19}\ \mathrm J
          \approx5.53\ \mathrm{eV}.
        \]</p>'''),
        ("费米速率", r'''<p>\[
          v_F=\frac{\hbar k_F}{m}
          \approx1.39\times10^6\ \mathrm{m/s}.
        \]</p>'''),
        ("简并压", r'''<p>\[
          p=\frac25nE_F
          \approx2.09\times10^{10}\ \mathrm{Pa}.
        \]</p>
        <p>零温下仍有压力，来自泡利原理。</p>'''),
    ],
    r'''\[
      \boxed{k_F\approx1.20\times10^{10}\ \mathrm{m^{-1}}}
    \]
    \[
      \boxed{E_F\approx5.53\ \mathrm{eV},\quad
      v_F\approx1.39\times10^6\ \mathrm{m/s}}
    \]
    \[
      \boxed{p\approx2.09\times10^{10}\ \mathrm{Pa}}
    \]''',
    r'''<p>电子自旋因子 2 已经包含在 \(k_F=(3\pi^2n)^{1/3}\) 中；不要再乘 2。简并压不是热压，零温也不为零。</p>''',
)

cards["8.16"] = card(
    "8.16", "0 K 理想费米气体的声速", "状态方程",
    r'''<p>已知声速</p>
    \[
      a=\sqrt{\left(\frac{\partial p}{\partial\rho}\right)_S}.
    \]
    <p>证明：在 0 K 理想费米气体中，</p>
    \[
      a=\frac{v_F}{\sqrt3}.
    \]''',
    r'''0 K 时 \(p=\frac25nE_F\)，而 \(E_F\propto n^{2/3}\)，所以 \(p\propto n^{5/3}\)。求导后把结果写成 \(v_F^2/3\)。''',
    [
        ("写状态方程", r'''<p>\[
          p=\frac25nE_F,
          \qquad
          E_F=\frac{\hbar^2}{2m}(3\pi^2n)^{2/3}.
        \]</p>
        <p>因此 \(p\propto n^{5/3}\)。</p>'''),
        ("对密度求导", r'''<p>\[
          \frac{dp}{dn}
          =\frac53\frac pn
          =\frac23E_F.
        \]</p>'''),
        ("换成声速", r'''<p>质量密度 \(\rho=mn\)，且 \(d\rho=m\,dn\)。0 K 下沿等熵线：</p>
        \[
          a^2=\frac1m\frac{dp}{dn}
          =\frac{2E_F}{3m}
          =\frac13\frac{p_F^2}{m^2}
          =\frac13v_F^2.
        \]</p>'''),
    ],
    r'''\[
      \boxed{a=\frac{v_F}{\sqrt3}}
    \]''',
    r'''<p>不要把 \(\rho\) 当成电子数密度 \(n\)；质量密度是 \(mn\)，所以多一个 \(1/m\)。</p>
    <p>0 K 下熵为零，等熵导数可以用 \(p\propto n^{5/3}\) 直接算。</p>''',
)

cards["8.19"] = card(
    "8.19", "二维电子气体的费米能、内能与简并压", "二维自由电子气",
    r'''<p>假设自由电子在二维平面上运动，面密度为 \(n\)。试求 0 K 时二维电子气体的费米能级、内能和简并压。</p>''',
    r'''二维自由电子态密度是常数；先由 \(n=k_F^2/(2\pi)\) 定 \(k_F\)，再积分求内能，最后用 \(p=U/A\)。''',
    [
        ("二维费米波矢", r'''<p>自旋 2，二维 \(k\) 空间面积元：</p>
        \[
          n=\frac{N}{A}=\frac{k_F^2}{2\pi}.
        \]</p>
        <p>所以</p>
        \[
          k_F=\sqrt{2\pi n}.
        \]</p>'''),
        ("费米能", r'''<p>\[
          E_F=\frac{\hbar^2k_F^2}{2m}
          =\frac{\pi\hbar^2n}{m}.
        \]</p>'''),
        ("内能", r'''<p>二维态密度（含自旋 2）：</p>
        \[
          D(\varepsilon)=\frac{Am}{\pi\hbar^2}.
        \]</p>
        <p>\[
          U=\int_0^{E_F}\varepsilon D(\varepsilon)d\varepsilon
          =\frac{Am}{2\pi\hbar^2}E_F^2
          =\frac{A\pi\hbar^2}{2m}n^2.
        \]</p>
        <p>每个粒子平均能量</p>
        \[
          \frac UN=\frac12E_F.
        \]</p>'''),
        ("简并压", r'''<p>二维中 \(p=U/A\)，所以</p>
        \[
          p=\frac{\pi\hbar^2}{2m}n^2
          =\frac12nE_F.
        \]</p>'''),
    ],
    r'''\[
      \boxed{k_F=\sqrt{2\pi n},\qquad
      E_F=\frac{\pi\hbar^2n}{m}}
    \]
    \[
      \boxed{\frac UN=\frac12E_F,\qquad
      p=\frac{\pi\hbar^2}{2m}n^2=\frac12nE_F}
    \]''',
    r'''<p>二维和三维的态密度不同：二维是常数，三维是 \(\propto\varepsilon^{1/2}\)。不要套三维的 \(E_F\propto n^{2/3}\)。</p>
    <p>二维简并压 \(p=U/A\)，不是三维的 \(2U/3V\)。</p>''',
)

cards["8.22"] = card(
    "8.22", "各向异性谐振势中的极化费米气体", "T=0 费米气体",
    r'''<p>\(N\) 个自旋极化的粒子组成的费米气体处在径向频率为 \(\omega\)、轴向频率为 \(\lambda\omega\) 的磁光陷阱中，粒子能量为</p>
    \[
      \varepsilon=\frac{1}{2m}(p_x^2+p_y^2+p_z^2)
      +\frac{m}{2}(\omega^2x^2+\omega^2y^2+\lambda^2\omega^2z^2).
    \]
    <p>求 0 K 时费米气体的化学势和粒子的平均能量。设 \(N=10^5,\omega=3800\,\mathrm{s^{-1}},\lambda=2\)，求数值结果。</p>''',
    r'''自旋极化 → 每个态只放一个粒子。把能级看成三维谐振子，求 \(E\le E_F\) 的态数，得到 \(N\propto E_F^3\)；平均能量用 \(\int E g(E)dE\)。''',
    [
        ("单粒子能级", r'''<p>令</p>
        \[
          \varepsilon=\varepsilon_0+\hbar\omega n_x+\hbar\omega n_y
          +\hbar\lambda\omega n_z,
        \]
        \[
          \varepsilon_0=\frac{\hbar}{2}(2\omega+\lambda\omega)
          =\frac{\hbar\omega}{2}(2+\lambda).
        \]</p>'''),
        ("态数", r'''<p>激发能 \(E=\varepsilon-\varepsilon_0\)。满足</p>
        \[
          n_x+n_y+\lambda n_z\le\frac{E}{\hbar\omega}
        \]
        <p>的态数近似为四面体体积：</p>
        \[
          \mathcal N(E)=\frac{E^3}{6\lambda(\hbar\omega)^3}.
        \]</p>
        <p>所以</p>
        \[
          g(E)=\frac{E^2}{2\lambda(\hbar\omega)^3}.
        \]</p>'''),
        ("费米能（相对基态）", r'''<p>\[
          N=\int_0^{E_F}g(E)dE
          =\frac{E_F^3}{6\lambda(\hbar\omega)^3},
        \]
        \[
          E_F=(6\lambda N)^{1/3}\hbar\omega
          =(6N)^{1/3}\hbar\bar\omega,
          \qquad
          \bar\omega=\omega\lambda^{1/3}.
        \]</p>'''),
        ("平均能量", r'''<p>\[
          U=\int_0^{E_F}E g(E)dE
          =\frac{E_F^4}{8\lambda(\hbar\omega)^3}
          =\frac34NE_F.
        \]</p>
        <p>所以每个粒子的平均激发能为 \(\frac34E_F\)。</p>'''),
        ("数值", r'''<p>\[
          \bar\omega=3800\times2^{1/3}\approx4788\ \mathrm{s^{-1}},
        \]
        \[
          E_F=(6\times10^5)^{1/3}\hbar\bar\omega
          \approx4.26\times10^{-29}\ \mathrm J.
        \]</p>
        <p>平均激发能：</p>
        \[
          \frac UN=\frac34E_F
          \approx3.19\times10^{-29}\ \mathrm J.
        \]</p>
        <p>基态零点能：</p>
        \[
          \varepsilon_0=2\hbar\omega
          \approx8.02\times10^{-31}\ \mathrm J.
        \]</p>
        <p>若把能量零点取在陷阱基态，\(\mu(0)=E_F\)；若用哈密顿量的绝对零点，则 \(\mu(0)=\varepsilon_0+E_F\)。</p>'''),
    ],
    r'''\[
      \boxed{\mu(0)=E_F=(6N)^{1/3}\hbar\omega\lambda^{1/3}}
    \]
    \[
      \boxed{\frac UN=\frac34E_F}
    \]
    <p>数值：\(E_F\approx4.26\times10^{-29}\,\mathrm J\)，\(\frac UN\approx3.19\times10^{-29}\,\mathrm J\)。绝对零点再加 \(\varepsilon_0=2\hbar\omega\approx8.02\times10^{-31}\,\mathrm J\)。</p>''',
    r'''<p>“自旋极化”意味着自旋简并度 \(g=1\)，不要乘 2。谐振势的态密度是 \(E^2\)，不是自由粒子的 \(E^{1/2}\)。</p>
    <p>化学势的零点约定要写清楚：相对基态还是相对哈密顿量零点。</p>''',
)

cards["8.24"] = card(
    "8.24", "原子核内的核子费米气体", "核物理估算",
    r'''<p>原子核半径的经验公式为</p>
    \[
      R=(1.3\times10^{-15}\ \mathrm m)A^{1/3}.
    \]
    <p>设质子数与中子数相等，均为 \(A/2\)。把核内质子和中子看作简并费米气体，求核内密度 \(n\)、二者的 \(\mu(0)\) 以及核内核子的平均动能。核子质量取 \(m=1.67\times10^{-27}\,\mathrm{kg}\)。</p>''',
    r'''核体积 \(V=\frac43\pi R^3\propto A\)，所以核密度与 \(A\) 无关。质子和中子各占一半密度，各自用自旋 1/2 的费米气体公式。''',
    [
        ("核密度", r'''<p>\[
          V=\frac43\pi R^3
          =\frac43\pi(1.3\times10^{-15})^3A.
        \]</p>
        <p>\[
          n=\frac AV
          =\frac{3}{4\pi(1.3\times10^{-15})^3}
          \approx1.09\times10^{44}\ \mathrm{m^{-3}}.
        \]</p>
        <p>每种核子：</p>
        \[
          n_p=n_n=\frac n2
          \approx5.43\times10^{43}\ \mathrm{m^{-3}}.
        \]</p>'''),
        ("费米动量", r'''<p>每种核子自旋 1/2，简并度 2：</p>
        \[
          p_F=\hbar(3\pi^2n_i)^{1/3},
          \qquad n_i=\frac n2.
        \]</p>
        <p>\[
          p_F\approx1.17\times10^{-19}\ \mathrm{kg\cdot m/s}
        \]</p>'''),
        ("化学势", r'''<p>0 K 时</p>
        \[
          \mu_p(0)=\mu_n(0)=E_F
          =\frac{p_F^2}{2m}
          \approx4.57\times10^{-12}\ \mathrm J
          \approx28.5\ \mathrm{MeV}.
        \]</p>
        <p>这里不计核子静止质量；若计及静止质量，再加 \(mc^2\approx938\,\mathrm{MeV}\)。</p>'''),
        ("平均动能", r'''<p>每个物种：</p>
        \[
          \frac{U_i}{N_i}=\frac35E_F.
        \]</p>
        <p>质子和中子相同，所以每个核子的平均动能仍是</p>
        \[
          \frac UN=\frac35E_F
          \approx17.1\ \mathrm{MeV}.
        \]</p>'''),
    ],
    r'''\[
      \boxed{n\approx1.09\times10^{44}\ \mathrm{m^{-3}}}
    \]
    \[
      \boxed{\mu_p(0)=\mu_n(0)\approx28.5\ \mathrm{MeV}}
    \]
    \[
      \boxed{\frac UN\approx17.1\ \mathrm{MeV}}
    \]
    <p>以上不计核子静止质量；若计及，化学势再加 \(938\,\mathrm{MeV}\)。</p>''',
    r'''<p>不要把总核子密度 \(n\) 直接代入单个物种的费米动量；质子和中子各占 \(n/2\)。</p>
    <p>“平均动能”是 \(3E_F/5\)，不是 \(3E_F/4\)；后者是谐振势费米气体。</p>''',
)

body = r'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_thermo.html">热力学·统计物理</a><span>/</span>
      <span>第八章题解</span>
    </div>
    <p class="kicker">Thermodynamics & Statistical Physics · Chapter 8</p>
    <h1>第八章 · 玻色/费米统计 10 题详解</h1>
    <p class="sub">弱简并气体、二维无 BEC、谐振势 BEC、光子气体、太阳温度、金属电子气、声速、二维电子气、磁光陷阱与核物质。每题按“思路 → 列式 → 代入 → 检查”展开。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="outline_thermo.html">← 返回热力学提纲</a>
      <button class="btn btn-ghost" id="printBtn" type="button">打印 / 存 PDF</button>
    </div>
    <div class="hero-meta">
      <span>10 题</span>
      <span>8.3–8.24 选讲</span>
      <span>含数值结果</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="题目快速导航">
  <div class="quicknav-in">
    <span class="qn-label">第八章</span>
    <a class="qlink" href="#q8_3">8.3 弱简并</a>
    <a class="qlink" href="#q8_4">8.4 二维 BEC</a>
    <a class="qlink" href="#q8_5">8.5 谐振势 BEC</a>
    <a class="qlink" href="#q8_7">8.7 光子数</a>
    <a class="qlink" href="#q8_9">8.9 太阳温度</a>
    <a class="qlink" href="#q8_13">8.13 银</a>
    <a class="qlink" href="#q8_16">8.16 声速</a>
    <a class="qlink" href="#q8_19">8.19 二维电子气</a>
    <a class="qlink" href="#q8_22">8.22 磁光陷阱</a>
    <a class="qlink" href="#q8_24">8.24 原子核</a>
  </div>
</nav>

<main class="page">
  <section class="intro panel" aria-labelledby="introTitle">
    <p class="eyebrow">Before You Start</p>
    <h2 id="introTitle">这十题的主线</h2>
    <div class="intro-grid">
      <div>
        <p>第八章的计算基本围绕三条线：</p>
        <ul class="checklist">
          <li><span class="dot"></span><span><b>态密度 + 积分：</b>弱简并、二维无 BEC、谐振势 BEC、光子数。</span></li>
          <li><span class="dot"></span><span><b>费米球：</b>银、二维电子气、磁光陷阱、原子核。</span></li>
          <li><span class="dot"></span><span><b>热力学关系：</b>压强、内能、声速、化学势。</span></li>
        </ul>
      </div>
      <div>
        <div class="notation"><b>\(\lambda\)：</b>热波长 \(h/\sqrt{2\pi mkT}\)。</div>
        <div class="notation"><b>\(g_s\)：</b>自旋简并度；电子 2，自旋极化费米子 1。</div>
        <div class="notation"><b>\(\zeta(3)\)：</b>黎曼 zeta，约 1.202；光子数积分会出现。</div>
        <div class="notation"><b>化学势零点：</b>有陷阱时要说明“相对基态”还是“绝对能量零点”。</div>
      </div>
    </div>
  </section>

  __CARDS__
</main>

<footer class="foot">
  <span>热力学·统计物理 · 第八章课后习题选讲</span>
  <span><a href="outline_thermo.html">返回提纲</a> · <a href="index.html">打开阅读器</a></span>
</footer>
</body>
</html>
'''

body = body.replace("__CARDS__", "\n".join(cards[k] for k in ["8.3","8.4","8.5","8.7","8.9","8.13","8.16","8.19","8.22","8.24"]))

src = TEMPLATE.read_text(encoding="utf-8")
prefix = src[: src.index("<body>")]
suffix = src[src.index('<script src="katex/katex.min.js">'):]
prefix = re.sub(r"<title>.*?</title>", "<title>热统第八章 · 玻色/费米统计 10 题详解</title>", prefix, count=1)
prefix = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="热力学统计物理第八章课后习题 8.3、8.4、8.5、8.7、8.9、8.13、8.16、8.19、8.22、8.24 的逐步详解。">',
    prefix, count=1, flags=re.S,
)
extra_css = r"""
  .qcard { scroll-margin-top: 78px; }
  .qhead .tag { white-space: nowrap; }
"""
prefix = prefix.replace("</style>", extra_css + "</style>", 1)
out = prefix + body + suffix
out = inline_katex(out)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("written", OUT, len(out))
