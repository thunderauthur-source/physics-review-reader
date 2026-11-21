# -*- coding: utf-8 -*-
"""Build a page-by-page PPT / textbook / study-guide cross reference."""
import html
import re
from pathlib import Path

import fitz

BASE = Path(r"C:\Users\aaaa\Desktop\学习\热统")
APP = Path(r"F:\物理复习提纲合集\程序\resources\app")
RENDER = APP / "renderer"
TEMPLATE = RENDER / "thermo_ch6_solutions.html"
OUT = RENDER / "thermo_ppt_map.html"

PPT = {
    "ch6": BASE / "热统第六章.pdf",
    "ch7": BASE / "热统第七章.pdf",
}

# page ranges (inclusive), section label, textbook printed pages, guide anchors/label
RANGES = {
    "ch6": [
        (1, 1, "章首：近独立粒子的最概然分布", "章首", "指南导言"),
        (2, 2, "绪论：统计物理的研究对象", "章首/导论", "指南 0"),
        (3, 8, "6.1 粒子运动状态的经典描述", "§6.1，pp.136–138", "指南 6.1"),
        (9, 24, "6.2 粒子运动状态的量子描述", "§6.2，pp.139–142", "指南 6.2"),
        (25, 32, "6.3 系统微观运动状态的描述", "§6.3，pp.143–145", "指南 6.3"),
        (33, 36, "6.4 等概率原理", "§6.4，p.146", "指南 6.3/6.4"),
        (37, 55, "6.5 分布和微观状态", "§6.5，pp.147–149", "指南 6.1–6.3"),
        (56, 65, "6.6 玻尔兹曼分布", "§6.6，pp.150–151", "指南 6.3"),
        (66, 70, "6.7 玻色分布和费米分布", "§6.7，pp.152–153", "指南 6.4"),
        (71, 72, "6.8 三种分布的关系", "§6.8，p.154", "指南 6.4"),
    ],
    "ch7": [
        (1, 1, "章首：玻尔兹曼统计", "章首", "指南导言"),
        (2, 13, "7.1 热力学量的统计表达式", "§7.1，pp.157–160", "指南 7.1–7.2"),
        (14, 19, "7.3 熵的统计解释", "§7.3，pp.159–160", "指南 7.2"),
        (20, 34, "7.2 理想气体的物态方程", "§7.2，pp.161–162", "指南 7.2–7.3"),
        (35, 55, "7.4 能量均分定理", "§7.4，pp.165–169", "指南 7.3"),
        (56, 71, "7.5 理想气体的内能和热容量", "§7.5，pp.170–175", "指南 7.3–7.4"),
        (72, 76, "7.6 理想气体的熵", "§7.6，p.176", "指南 7.4"),
        (77, 79, "7.7 固体热容量的爱因斯坦理论", "§7.7，pp.177–178", "指南 7.4"),
        (80, 86, "7.8 顺磁性固体", "§7.8，pp.179–180", "指南 7.4"),
    ],
}

CH8 = [
    ("8.1", "热力学量的统计表达式", "pp.186–188", "巨配分函数、lnΞ、N/U/p/S", "s81–s83"),
    ("8.2", "弱简并理想玻色气体和费米气体", "pp.189–190", "nλ³、弱简并修正", "s84"),
    ("8.3", "玻色–爱因斯坦凝聚", "pp.191–193", "Tc、凝聚体比例、热容尖峰", "s85"),
    ("8.4", "光子气体", "pp.194–196", "Planck 谱、T⁴、p=U/3V", "s86"),
    ("8.5", "金属中的自由电子气体", "pp.197–204", "费米球、EF、简并压、电子热容", "s87"),
]


def clean_lines(text):
    lines = []
    for x in text.splitlines():
        x = x.strip()
        if not x:
            continue
        if re.match(r"^第[678]章", x):
            continue
        if re.match(r"^[678]\.\d+\s", x):
            continue
        if x in ("第6章", "第7章"):
            continue
        lines.append(x)
    return lines


def summary(doc, pageno, section):
    text = doc[pageno - 1].get_text()
    lines = clean_lines(text)
    if not lines:
        return "公式推导 / 图示"
    # Prefer a line with Chinese characters and some length, but keep the first two.
    picked = []
    for x in lines:
        if len(x) >= 4 and not re.fullmatch(r"[0-9\s\.\,\-\+\=\(\)\[\]\{\}]+", x):
            picked.append(x)
        if len(picked) >= 2:
            break
    if not picked:
        picked = lines[:2]
    s = "；".join(picked)
    s = s.replace("  ", " ")
    return s[:120] + ("…" if len(s) > 120 else "")


def rows_for_chapter(doc, ranges):
    out = []
    for start, end, sec, book, guide in ranges:
        for p in range(start, end + 1):
            out.append((p, sec, summary(doc, p, sec), book, guide))
    return out


def main():
    rows6 = rows_for_chapter(fitz.open(PPT["ch6"]), RANGES["ch6"])
    rows7 = rows_for_chapter(fitz.open(PPT["ch7"]), RANGES["ch7"])

    src = TEMPLATE.read_text(encoding="utf-8")
    prefix = src[: src.index("<body>")]
    prefix = re.sub(r"<title>.*?</title>", "<title>统计物理 6–8 章 · PPT—教材—指南对照</title>", prefix, count=1)
    prefix = re.sub(
        r'<meta name="description" content=".*?">',
        '<meta name="description" content="热统第六、七章 PPT 逐页对照教材页码与统计物理学习指南；第八章按教材节次补充。">',
        prefix, count=1, flags=re.S,
    )
    prefix = prefix.replace('<link rel="stylesheet" href="katex/katex.min.css">\n', "")

    css = r"""
  .part-head { margin:24px 0 10px; padding:16px 20px; border-radius:14px; background:linear-gradient(135deg,#eef9f5,#fbfdfc); border:1px solid var(--line); }
  .part-head .eyebrow { margin-bottom:2px; }
  .part-head h2 { margin:0 0 3px; font-size:1.2rem; color:var(--teal); }
  .part-head p:last-child { margin:0; color:var(--muted); font-size:.9rem; }
  .map-wrap { overflow:auto; max-height:72vh; border:1px solid var(--line); border-radius:10px; }
  .map-table { width:100%; border-collapse:collapse; font-size:.78rem; line-height:1.5; }
  .map-table th { position:sticky; top:0; z-index:2; background:#eaf6f2; color:var(--teal); text-align:left; padding:8px 7px; border-bottom:1px solid #cde7df; white-space:nowrap; }
  .map-table td { padding:7px; border-bottom:1px solid #edf3f1; vertical-align:top; }
  .map-table tr:nth-child(even) td { background:#fbfdfc; }
  .map-table td.pp { font-weight:700; color:var(--teal); white-space:nowrap; width:7%; }
  .map-table td.sec { width:22%; color:var(--ink); font-weight:600; }
  .map-table td.sum { width:38%; color:var(--ink-2); }
  .map-table td.book { width:18%; color:var(--ink-2); white-space:nowrap; }
  .map-table td.guide { width:15%; white-space:nowrap; }
  .map-note { margin:8px 0 14px; padding:9px 12px; background:var(--gold-soft); border:1px solid #ecd9a8; border-radius:9px; font-size:.86rem; color:var(--ink-2); }
  .map-count { color:var(--muted); font-size:.82rem; }
  .ch8-table td { font-size:.84rem; }
  @media (max-width:800px) {
    .map-table { font-size:.72rem; }
    .map-table th, .map-table td { padding:5px; }
    .map-table td.book, .map-table td.guide { white-space:normal; }
  }
"""
    prefix = prefix.replace("</style>", css + "</style>", 1)

    anchors = {
        "指南导言": "#s0", "指南 0": "#s0",
        "指南 6.1": "#s61", "指南 6.2": "#s62", "指南 6.3": "#s63",
        "指南 6.4": "#s64", "指南 6.1–6.3": "#s61", "指南 6.3/6.4": "#s63",
        "指南 7.1–7.2": "#s71", "指南 7.2": "#s72", "指南 7.2–7.3": "#s72",
        "指南 7.3": "#s73", "指南 7.3–7.4": "#s73", "指南 7.4": "#s74",
        "指南 7.4–7.5": "#s74", "指南 7.5": "#s75",
    }

    def table(rows):
        out = ['<div class="map-wrap"><table class="map-table"><thead><tr>'
               '<th>PPT页</th><th>PPT 所属节</th><th>页面内容（自动摘要）</th><th>教材</th><th>学习指南</th>'
               '</tr></thead><tbody>']
        for p, sec, sm, book, guide in rows:
            href = "thermo_statistics_guide.html" + anchors.get(guide, "")
            out.append(
                f'<tr><td class="pp">p{p:02d}</td><td class="sec">{html.escape(sec)}</td>'
                f'<td class="sum">{html.escape(sm)}</td><td class="book">{html.escape(book)}</td>'
                f'<td class="guide"><a href="{href}">{html.escape(guide)}</a></td></tr>'
            )
        out.append("</tbody></table></div>")
        return "".join(out)

    body = f'''
<body>
<header class="hero">
  <div class="hero-in">
    <div class="crumb">
      <a href="index.html">物理 · 提纲阅读器</a><span>/</span>
      <a href="outline_thermo.html">热力学·统计物理</a><span>/</span>
      <span>PPT—教材—指南对照</span>
    </div>
    <p class="kicker">Lecture Slides · Textbook · Study Guide</p>
    <h1>统计物理 6–8 章：PPT 讲义对照</h1>
    <p class="sub">第六、七章按 PPT 原页逐页对照教材节页与学习指南；第八章没有现成 PPT，按教材节次和课堂进度补充。表格里的“页面内容”是对该页文字/公式的自动摘要，用来快速定位，不代替原页。</p>
    <div class="hero-actions">
      <a class="btn btn-light" href="thermo_statistics_guide.html">← 返回学习指南</a>
      <a class="btn btn-ghost" href="outline_thermo.html">热力学提纲</a>
    </div>
    <div class="hero-meta">
      <span>第六章 PPT 72 页</span>
      <span>第七章 PPT 86 页</span>
      <span>第八章：教材/课堂补充</span>
    </div>
  </div>
</header>

<nav class="quicknav" aria-label="对照快速导航">
  <div class="quicknav-in">
    <span class="qn-label">对照</span>
    <a class="qlink" href="#ch6">第六章 · 72 页</a>
    <a class="qlink" href="#ch7">第七章 · 86 页</a>
    <a class="qlink" href="#ch8">第八章 · 无 PPT</a>
    <a class="qlink" href="#howto">怎么用</a>
  </div>
</nav>

<main class="page">
  <section class="intro panel" aria-labelledby="introTitle">
    <p class="eyebrow">How to Read This Map</p>
    <h2 id="introTitle">怎么用这张对照表</h2>
    <div class="intro-grid">
      <div>
        <p>上课前先看老师这次要讲哪几页 PPT，在表里找到对应行，再看“教材”和“学习指南”两列。这样你不需要在 PPT、教材、指南之间来回猜。</p>
        <ul class="checklist">
          <li><span class="dot"></span><span><b>跟课：</b>按 PPT 页码找行，先看指南对应小节的“物理图像”。</span></li>
          <li><span class="dot"></span><span><b>复习：</b>按教材页看定义和推导，再回指南看检查点。</span></li>
          <li><span class="dot"></span><span><b>第八章：</b>没有 PPT 文件，按教材节次和指南的 8.1–8.5 走。</span></li>
        </ul>
      </div>
      <div>
        <div class="notation"><b>第六章：</b>72 页，覆盖经典/量子描述、微观状态、等概率原理、分布与三种统计。</div>
        <div class="notation"><b>第七章：</b>86 页，覆盖统计表达式、物态方程、熵、能量均分、内能/热容、固体与顺磁。</div>
        <div class="notation"><b>第八章：</b>老师刚讲巨配分函数；本表按教材 §8.1–8.5 给出落点，不假装有 PPT 页码。</div>
      </div>
    </div>
  </section>

  <div class="part-head" id="ch6">
    <p class="eyebrow">Chapter 6 · 72 slides</p>
    <h2>第六章：近独立粒子的最概然分布</h2>
    <p>PPT 页序与教材节序不完全一致；下表按 PPT 实际页段标注，教材页指中译本印刷页。</p>
  </div>
  <p class="map-count">共 {len(rows6)} 页。表格可上下滚动，表头会自动固定。</p>
  {table(rows6)}

  <div class="part-head" id="ch7">
    <p class="eyebrow">Chapter 7 · 86 slides</p>
    <h2>第七章：玻尔兹曼统计</h2>
    <p>注意 PPT 的节序是 7.1 → 7.3 → 7.2；表中按 PPT 顺序排列，教材页仍按书上的节次。</p>
  </div>
  <p class="map-count">共 {len(rows7)} 页。表格可上下滚动，表头会自动固定。</p>
  {table(rows7)}

  <div class="part-head" id="ch8">
    <p class="eyebrow">Chapter 8 · No slide deck</p>
    <h2>第八章：玻色统计和费米统计</h2>
    <p>目前没有第八章 PPT 文件。下面按教材节次给落点；老师讲到巨配分函数时，先看指南 8.1–8.3。</p>
  </div>
  <div class="map-wrap">
    <table class="map-table ch8-table">
      <thead><tr><th>教材节</th><th>标题</th><th>教材页</th><th>核心内容</th><th>学习指南</th></tr></thead>
      <tbody>
        {''.join(f'<tr><td class="pp">{s}</td><td class="sec">{t}</td><td class="book">{p}</td><td class="sum">{c}</td><td class="guide"><a href="thermo_statistics_guide.html#{g.split("–")[0] if False else ""}">{g}</a></td></tr>' for s,t,p,c,g in CH8)}
      </tbody>
    </table>
  </div>
  <div class="map-note"><b>第八章的读法：</b>先把 <a href="thermo_statistics_guide.html#s81">8.1</a> 的 \(\ln\Xi\) 和五条派生公式看明白，再按老师进度看 8.2 弱简并、8.3 BEC、8.4 光子、8.5 电子气。第八章没有 PPT 页可对，表中的“教材页”是主索引。</div>

  <div class="part-head" id="howto">
    <p class="eyebrow">Workflow</p>
    <h2>推荐使用顺序</h2>
    <p>不要从第一行读到最后一行；按课堂进度查表。</p>
  </div>
  <div class="callout gold">
    <ol>
      <li>课前：看老师要讲的 PPT 页段，在表里找到对应行。</li>
      <li>课前 10 分钟：只读指南对应小节的“物理图像”和“检查点”。</li>
      <li>课后：按教材页复习公式来源，再做指南里的 1–2 道例题。</li>
      <li>周末：把本周 PPT 页段对应的指南小节串一遍，做自测。</li>
    </ol>
  </div>
</main>

<footer class="foot">
  <span>热力学·统计物理 · 第六、七章 PPT 逐页对照 · 第八章按教材补充</span>
  <span><a href="thermo_statistics_guide.html">学习指南</a> · <a href="outline_thermo.html">热力学提纲</a></span>
</footer>
</body>
</html>
'''
    # fix chapter 8 guide links properly
    ch8_rows = []
    link_map = {"8.1":"s81", "8.2":"s84", "8.3":"s85", "8.4":"s86", "8.5":"s87"}
    for s,t,p,c,g in CH8:
        ch8_rows.append(
            f'<tr><td class="pp">{s}</td><td class="sec">{t}</td><td class="book">{p}</td>'
            f'<td class="sum">{c}</td><td class="guide"><a href="thermo_statistics_guide.html#{link_map[s]}">{g}</a></td></tr>'
        )
    body = re.sub(r"<tbody>\s*<tr><td class=\"pp\">8\.1.*?</tbody>", "<tbody>" + "".join(ch8_rows) + "</tbody>", body, flags=re.S)

    body = body.replace(r"\(\ln\Xi\)", "ln Ξ")
    out = prefix + body
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("written", OUT, len(out), "rows", len(rows6), len(rows7))


if __name__ == "__main__":
    main()
