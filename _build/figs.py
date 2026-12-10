# -*- coding: utf-8 -*-
"""Açıklayıcı SVG şekiller (çizim; gerçek ekran görüntüsü değil)."""
import os
from helpers import T

NAVY = "var(--fig-a)"
ORANGE = "var(--orange)"
GREEN = "#1f8a5b"
RED = "#c2410c"
BOX = 'fill="var(--surface-2)" stroke="var(--line-2)"'
TXT = 'style="fill:var(--text)"'


def L(tr, en):
    return f'<tspan class="tr">{tr}</tspan><tspan class="en">{en}</tspan>'


def FIG(svg_body, w, h, cap_tr, cap_en, mid):
    return (f'<figure class="fig"><svg viewBox="0 0 {w} {h}" role="img" style="font:12px var(--sans);fill:var(--dim)">'
            f'<defs><marker id="ar{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="var(--dim)"/></marker></defs>{svg_body}</svg>'
            f'<figcaption>{T(cap_tr, cap_en)}</figcaption></figure>')


def box(x, y, w, h, tr, en=None, fill=None, bold=False, size=12, rx=8):
    f = f'fill="{fill}" stroke="none"' if fill else BOX
    col = "#fff" if fill else "var(--text)"
    fw = "font-weight:600;" if bold else ""
    label = L(tr, en if en is not None else tr)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {f}/>'
            f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" style="fill:{col};{fw}font-size:{size}px">{label}</text>')


def arrow(x1, y1, x2, y2, mid, label=None, dy=-6):
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--dim)" stroke-width="1.4" marker-end="url(#ar{mid})"/>'
    if label:
        s += f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2+dy}" text-anchor="middle" style="font-family:var(--mono);font-size:11px">{label}</text>'
    return s


def flow(steps, mid, cap_tr, cap_en, per_row=4, bw=150, bh=44, gx=34, gy=40):
    """Satır satır dolanan adım kutuları (soldan sağa, sonra bir alt satır)."""
    rows = (len(steps) + per_row - 1) // per_row
    w = per_row * bw + (per_row - 1) * gx + 20
    h = rows * bh + (rows - 1) * gy + 20
    s = ""
    pos = []
    for i, st in enumerate(steps):
        r, c = divmod(i, per_row)
        x, y = 10 + c * (bw + gx), 10 + r * (bh + gy)
        pos.append((x, y))
        tr, en = st[0], st[1]
        sub_tr = st[2] if len(st) > 2 else ""
        sub_en = st[3] if len(st) > 3 else sub_tr
        s += f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="9" {BOX}/>'
        if sub_tr:
            s += f'<text x="{x+bw/2}" y="{y+19}" text-anchor="middle" style="fill:var(--text);font-weight:600">{L(tr, en)}</text>'
            s += f'<text x="{x+bw/2}" y="{y+35}" text-anchor="middle" style="font-size:11px">{L(sub_tr, sub_en)}</text>'
        else:
            s += f'<text x="{x+bw/2}" y="{y+bh/2+4}" text-anchor="middle" style="fill:var(--text);font-weight:600">{L(tr, en)}</text>'
    for i in range(len(steps) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            s += arrow(x1 + bw, y1 + bh / 2, x2 - 2, y2 + bh / 2, mid)
        else:
            s += (f'<path d="M{x1+bw/2},{y1+bh} V{y1+bh+gy/2} H{x2+bw/2} V{y2-2}" fill="none" stroke="var(--dim)" '
                  f'stroke-width="1.4" marker-end="url(#ar{mid})"/>')
    return FIG(s, w, h, cap_tr, cap_en, mid)


# ------------------------------------------------------------------ RStudio
def fig_rstudio():
    W, H = 640, 420
    s = f'<rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="var(--surface)" stroke="var(--line-2)"/>'
    s += f'<rect x="0" y="0" width="{W}" height="26" rx="10" fill="var(--surface-2)"/><rect x="0" y="16" width="{W}" height="10" fill="var(--surface-2)"/>'
    s += "".join(f'<circle cx="{16+i*16}" cy="13" r="5" fill="{c}"/>' for i, c in enumerate(["#e0605a", "#e6b545", "#5bb764"]))
    s += f'<text x="{W/2}" y="17" text-anchor="middle" style="font-size:11px">starterpack-data - RStudio</text>'
    s += f'<text x="14" y="44" style="font-size:11px">File  Edit  Code  View  Plots  Session  Build  Debug  Profile  Tools  Help</text>'
    s += f'<line x1="0" y1="52" x2="{W}" y2="52" stroke="var(--line)"/>'
    # panes
    L_, R_, T_, M_, B_ = 8, 328, 60, 238, 412
    def pane(x, y, w, h, tabs, n):
        out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="var(--bg)" stroke="var(--line-2)"/>'
        out += f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="6" fill="var(--surface-2)"/>'
        tx = x + 10
        for i, t in enumerate(tabs):
            out += f'<text x="{tx}" y="{y+15}" style="font-size:11px;{"fill:var(--text);font-weight:600" if i == 0 else ""}">{t}</text>'
            tx += 7 * (len(t) if "<" not in t else 10) + 16
        out += f'<circle cx="{x+w-16}" cy="{y+h-16}" r="11" fill="{ORANGE}"/><text x="{x+w-16}" y="{y+h-12}" text-anchor="middle" style="fill:#fff;font-weight:700">{n}</text>'
        return out
    s += pane(L_, T_, 312, 172, [L("analiz.R", "analysis.R"), "Untitled1"], 1)
    s += pane(L_, M_, 312, 166, ["Console", "Terminal", "Background Jobs"], 2)
    s += pane(R_, T_, 304, 172, ["Environment", "History", "Connections"], 3)
    s += pane(R_, M_, 304, 166, ["Files", "Plots", "Packages", "Help", "Viewer"], 4)
    mono = 'style="font-family:var(--mono);font-size:11px;fill:var(--text);white-space:pre" xml:space="preserve"'
    code = ['library(vegan)', 'meta &lt;- read.delim("data/16s/metadata.tsv",', '                   row.names = 1)', 'mean(meta$bmi)', '']
    for i, c in enumerate(code):
        s += f'<text x="{L_+8}" y="{T_+44+i*16}" style="font-size:10px">{i+1}</text><text x="{L_+26}" y="{T_+44+i*16}" {mono}>{c}</text>'
    s += f'<rect x="{L_+252}" y="{T_+27}" width="44" height="16" rx="4" fill="var(--surface-2)" stroke="var(--line-2)"/><text x="{L_+274}" y="{T_+39}" text-anchor="middle" style="font-size:10px">▶ Run</text>'
    con = ['R version 4.4.2', '&gt; mean(meta$bmi)', '[1] 25.7375', '&gt; ']
    for i, c in enumerate(con):
        s += f'<text x="{L_+10}" y="{M_+42+i*16}" {mono}>{c}</text>'
    s += f'<text x="{R_+10}" y="{T_+42}" style="font-size:11px">Global Environment</text>'
    s += f'<text x="{R_+10}" y="{T_+62}" style="font-size:11px;fill:var(--text);font-weight:600">Data</text>'
    s += f'<text x="{R_+18}" y="{T_+80}" {mono}>meta   8 obs. of 6 variables</text>'
    files = ["data", "envs", "workflows", "README_FIRST.txt", "starterpack-data.Rproj"]
    for i, f in enumerate(files):
        icon = "📁" if "." not in f else "📄"
        s += f'<text x="{R_+12}" y="{M_+42+i*18}" style="font-size:11px;fill:var(--text)">{icon} {f}</text>'
    return FIG(s, W, H,
        "RStudio'nun dört bölmesi (çizim). <b>1 Kaynak (Source):</b> betik dosyalarını yazdığın editör; satırı ya da seçimi <kbd>Ctrl</kbd>+<kbd>Enter</kbd> ile çalıştırırsın. <b>2 Konsol (Console):</b> kodun çalıştığı ve sonuçların yazıldığı yer. <b>3 Ortam (Environment):</b> o an bellekte duran nesneler; bir tabloya tıklarsan açılır. <b>4 Dosyalar, grafikler, paketler, yardım:</b> proje klasörü, çizdiğin grafikler, kurulu paketler ve <code>?vegdist</code> gibi yardım sayfaları burada açılır.",
        "RStudio's four panes (a sketch). <b>1 Source:</b> the editor where you write script files; run a line or a selection with <kbd>Ctrl</kbd>+<kbd>Enter</kbd>. <b>2 Console:</b> where code runs and results are printed. <b>3 Environment:</b> the objects currently in memory; click a table to open it. <b>4 Files, Plots, Packages, Help:</b> the project folder, the plots you draw, installed packages and help pages such as <code>?vegdist</code> open here.", "rs")


# ------------------------------------------------------------------ FASTQ record
def fig_fastq():
    W, H = 660, 222
    parts = [("@", "var(--dim)"), ("M05412", "#2b6cb0"), (":", "var(--dim)"), ("118", "#7b4fb3"), (":", "var(--dim)"),
             ("000000000-LBX7K", "#1f8a5b"), (":", "var(--dim)"), ("1", "#b7791f"), (":", "var(--dim)"), ("1101", "#c2410c"),
             (":", "var(--dim)"), ("16992:8623", "#0e7490"), (" ", "var(--dim)"), ("1", ORANGE), (":", "var(--dim)"),
             ("N", "#be185d"), (":0:", "var(--dim)"), ("1", "#4d7c0f")]
    hdr = "".join(f'<tspan style="fill:{c}">{t}</tspan>' for t, c in parts)
    mono = "font-family:var(--mono);font-size:13px"
    s = f'<rect x="0" y="0" width="{W}" height="104" rx="10" fill="var(--code-bg)"/>'
    s += f'<text x="14" y="24" style="{mono};font-weight:600">{hdr}</text>'
    s += f'<text x="14" y="46" style="{mono};fill:var(--code-text)">GGTGTGATAAGCAAACCACCCTACTGGCACGAAGTTCACAGAAGTGAGATTATG…</text>'
    s += f'<text x="14" y="68" style="{mono};fill:var(--code-dim)">+</text>'
    s += f'<text x="14" y="90" style="{mono}"><tspan style="fill:#5bb764">FFFFFFF</tspan><tspan style="fill:#e6b545">:</tspan><tspan style="fill:#5bb764">FFF</tspan><tspan style="fill:#e6b545">:</tspan><tspan style="fill:#5bb764">FFFFFFFFFFF</tspan><tspan style="fill:#e0605a">,</tspan><tspan style="fill:#5bb764">FFFFF</tspan><tspan style="fill:#e0605a">,</tspan><tspan style="fill:#5bb764">FFFFFFFFFFFFFFFFFFFF…</tspan></text>'
    for i, (tr, en) in enumerate([("1 başlık", "1 header"), ("2 dizi", "2 sequence"), ("3 ayraç", "3 separator"), ("4 kalite", "4 quality")]):
        s += f'<text x="{W-12}" y="{24+i*22}" text-anchor="end" style="font-size:11px;fill:var(--code-dim)">{L(tr, en)}</text>'
    legend = [("M05412", "#2b6cb0", "cihaz", "instrument"), ("118", "#7b4fb3", "koşu", "run"), ("000000000-LBX7K", "#1f8a5b", "flow cell", "flow cell"),
              ("1", "#b7791f", "lane", "lane"), ("1101", "#c2410c", "tile", "tile"), ("16992:8623", "#0e7490", "x:y konumu", "x:y position"),
              ("1", ORANGE, "R1 / R2", "R1 / R2"), ("N", "#be185d", "filtre (N = geçti)", "filter (N = passed)"), ("1", "#4d7c0f", "indeks", "index")]
    for i, (t, c, tr, en) in enumerate(legend):
        col, row = i % 3, i // 3
        x, y = 14 + col * 216, 128 + row * 26
        s += f'<rect x="{x}" y="{y-11}" width="12" height="12" rx="3" fill="{c}"/>'
        s += f'<text x="{x+18}" y="{y}" style="font-size:12px"><tspan style="font-family:var(--mono);fill:var(--text)">{t}</tspan>  {L(tr, en)}</text>'
    s += f'<text x="14" y="{H-12}" style="font-size:12px">{L("Kalite: <tspan style=\'fill:#5bb764;font-family:var(--mono)\'>F</tspan> Q37 · <tspan style=\'fill:#e6b545;font-family:var(--mono)\'>:</tspan> Q25 · <tspan style=\'fill:#e0605a;font-family:var(--mono)\'>,</tspan> Q11", "Quality: <tspan style=\'fill:#5bb764;font-family:var(--mono)\'>F</tspan> Q37 · <tspan style=\'fill:#e6b545;font-family:var(--mono)\'>:</tspan> Q25 · <tspan style=\'fill:#e0605a;font-family:var(--mono)\'>,</tspan> Q11")}</text>'
    return FIG(s, W, H,
        "Alıştırma verisindeki ilk okuma, parçalarına ayrılmış hâliyle. Kalite satırındaki her karakter, dizideki aynı konumdaki bazın kalitesidir.",
        "The first read in the exercise data, broken into its parts. Each character on the quality line is the quality of the base at the same position in the sequence.", "fq")


# ------------------------------------------------------------------ public archive layouts
def fig_layouts():
    W, H = 660, 330
    s = ""
    def reads(x, y, kind, n=5, w=110):
        out = ""
        for i in range(n):
            yy = y + i * 12
            if kind == "r1":
                out += f'<rect x="{x}" y="{yy}" width="{w}" height="7" rx="2" fill="{ORANGE}"/>'
            elif kind == "r2":
                out += f'<rect x="{x}" y="{yy}" width="{w}" height="7" rx="2" fill="{NAVY}"/>'
            elif kind == "inter":
                out += f'<rect x="{x}" y="{yy}" width="{w}" height="7" rx="2" fill="{ORANGE if i % 2 == 0 else NAVY}"/>'
            elif kind == "concat":
                out += f'<rect x="{x}" y="{yy}" width="{w/2}" height="7" rx="2" fill="{ORANGE}"/><rect x="{x+w/2}" y="{yy}" width="{w/2}" height="7" rx="2" fill="{NAVY}"/>'
        return out
    def filebox(x, y, name, kind, w=130, n=5):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{n*12+30}" rx="7" {BOX}/>'
                f'<text x="{x+8}" y="{y+15}" style="font-family:var(--mono);font-size:10.5px;fill:var(--text)">{name}</text>'
                + reads(x + 10, y + 22, kind, n, w - 20))
    def title(x, y, tr, en, sub_tr, sub_en):
        return (f'<text x="{x}" y="{y}" style="font-weight:600;fill:var(--text)">{L(tr, en)}</text>'
                f'<text x="{x}" y="{y+16}" style="font-size:11px">{L(sub_tr, sub_en)}</text>')
    # A
    s += title(10, 18, "A · İki dosya", "A · Two files", "beklenen biçim", "the expected layout")
    s += filebox(10, 44, "SRR…_1.fastq.gz", "r1") + filebox(150, 44, "SRR…_2.fastq.gz", "r2")
    # B
    s += title(340, 18, "B · Tek dosya, sırayla (interleaved)", "B · One file, alternating (interleaved)", "R1, R2, R1, R2…", "R1, R2, R1, R2…")
    s += filebox(340, 44, "SRR….fastq.gz", "inter", n=6)
    s += arrow(478, 82, 512, 82, "ly", None)
    s += filebox(516, 44, "_1", "r1", w=62, n=3) + filebox(586, 44, "_2", "r2", w=62, n=3)
    # C
    s += title(10, 170, "C · Tek dosya, yapışık (concatenated)", "C · One file, glued (concatenated)", "her okuma R1+R2, iki kat uzun", "each read is R1+R2, twice as long")
    s += filebox(10, 196, "SRR….fastq.gz", "concat", w=270)
    # D
    s += title(340, 170, "D · Bir örnek, birkaç dosya", "D · One sample, several files", "lane'ler ya da ayrı run'lar", "lanes or separate runs")
    for i in range(3):
        s += filebox(340, 196 + i * 46, f"L00{i+1}_R1", "r1", w=90, n=1)
    s += arrow(436, 242, 486, 242, "ly", "cat")
    s += filebox(492, 214, "sample_R1.fastq.gz", "r1", w=150, n=4)
    s += f'<rect x="10" y="{H-18}" width="12" height="8" rx="2" fill="{ORANGE}"/><text x="28" y="{H-10}">R1</text><rect x="64" y="{H-18}" width="12" height="8" rx="2" fill="{NAVY}"/><text x="82" y="{H-10}">R2</text>'
    return FIG(s, W, H,
        "NCBI SRA ya da ENA'dan indirilen eşli verinin karşına çıkabilecek dört hâli (çizim). A dışındaki her durumda, analize başlamadan önce dosyaları A biçimine getirmen gerekir.",
        "Four shapes paired data downloaded from NCBI SRA or ENA can come in (a sketch). In every case other than A, bring the files into shape A before starting the analysis.", "ly")


# ------------------------------------------------------------------ MultiQC status heatmap from the exercise table
def fig_multiqc():
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, "repo", "data", "qc", "16s_multiqc_fastqc.txt"), os.path.join(here, "..", "data", "qc", "16s_multiqc_fastqc.txt")):
        if os.path.exists(p):
            rows = [l.rstrip("\n").split("\t") for l in open(p)]
            break
    head, rows = rows[0], rows[1:]
    mods = head[11:]
    short = {"per_base_sequence_quality": "Seq quality", "per_tile_sequence_quality": "Tile quality", "per_sequence_quality_scores": "Read quality",
             "per_base_sequence_content": "Seq content", "per_sequence_gc_content": "GC content", "per_base_n_content": "N content",
             "sequence_length_distribution": "Length dist.", "sequence_duplication_levels": "Duplication", "overrepresented_sequences": "Overrep. seqs",
             "adapter_content": "Adapters"}
    col = {"pass": "#5bb764", "warn": "#e6b545", "fail": "#e0605a"}
    cw, rh, x0, y0 = 46, 13, 92, 84
    W, H = x0 + cw * len(mods) + 12, y0 + rh * len(rows) + 40
    s = ""
    for j, m in enumerate(mods):
        x = x0 + j * cw + cw / 2
        s += f'<text transform="translate({x+4},{y0-6}) rotate(-45)" style="font-size:10.5px">{short.get(m, m)}</text>'
    for i, r in enumerate(rows):
        y = y0 + i * rh
        s += f'<text x="{x0-6}" y="{y+10}" text-anchor="end" style="font-family:var(--mono);font-size:10px;fill:var(--text)">{r[0]}</text>'
        for j, m in enumerate(mods):
            s += f'<rect x="{x0+j*cw+1}" y="{y+1}" width="{cw-2}" height="{rh-2}" fill="{col[r[11+j]]}"/>'
    lx = x0
    for k, (tr, en) in enumerate([("pass", "pass"), ("warn", "warn"), ("fail", "fail")]):
        s += f'<rect x="{lx+k*70}" y="{H-24}" width="12" height="12" fill="{col[tr]}"/><text x="{lx+k*70+17}" y="{H-14}">{tr}</text>'
    return FIG(s, W, H,
        "<code>data/qc/16s_multiqc_fastqc.txt</code> tablosunun MultiQC'deki <em>Status Checks</em> ısı haritası hâli. Bütün satırlarda kırmızı olan sütunlar (sequence content, duplication, overrepresented) amplikon verisinin doğasından gelir. Asıl dikkat isteyenler tek tük farklı hücrelerdir: negatif kontrollerin adaptör sütunu ve P04'ün R2 kalitesi.",
        "The <code>data/qc/16s_multiqc_fastqc.txt</code> table drawn as MultiQC's <em>Status Checks</em> heatmap. Columns that are red in every row (sequence content, duplication, overrepresented) come from the nature of amplicon data. What needs attention are the odd cells that differ: the negative controls' adapter column and P04's R2 quality.", "mq")


# ------------------------------------------------------------------ HPC cluster
def fig_cluster():
    W, H = 660, 300
    s = box(10, 120, 120, 54, "Senin bilgisayarın", "Your computer", bold=True)
    s += arrow(130, 147, 196, 147, "cl", "ssh")
    s += box(200, 110, 130, 74, "Giriş düğümü", "Login node", fill="var(--fig-a)", bold=True)
    s += f'<text x="265" y="200" text-anchor="middle" style="font-size:11px">{L("dosya düzenle, iş gönder", "edit files, submit jobs")}</text>'
    s += arrow(330, 147, 386, 147, "cl", "sbatch")
    s += box(390, 120, 90, 54, "Slurm", "Slurm", bold=True)
    s += f'<text x="435" y="190" text-anchor="middle" style="font-size:11px">{L("sıra ve kaynak", "queue and resources")}</text>'
    for i in range(4):
        y = 14 + i * 58
        s += f'<rect x="530" y="{y}" width="120" height="46" rx="8" {BOX}/>'
        s += f'<text x="590" y="{y+17}" text-anchor="middle" style="fill:var(--text);font-weight:600">{L("Hesap düğümü", "Compute node")} {i+1}</text>'
        s += "".join(f'<rect x="{542+k*13}" y="{y+26}" width="9" height="9" rx="2" fill="{ORANGE if (k + i) % 3 else "var(--line-2)"}"/>' for k in range(8))
        s += f'<path d="M480,147 C505,147 505,{y+23} 528,{y+23}" fill="none" stroke="var(--dim)" stroke-width="1.2" marker-end="url(#arcl)"/>'
    s += f'<rect x="200" y="246" width="450" height="42" rx="8" fill="none" stroke="var(--dim)" stroke-dasharray="5 4"/>'
    s += f'<text x="425" y="264" text-anchor="middle" style="fill:var(--text);font-weight:600">{L("Ortak disk: /arf/home ve /arf/scratch", "Shared storage: /arf/home and /arf/scratch")}</text>'
    s += f'<text x="425" y="280" text-anchor="middle" style="font-size:11px">{L("giriş düğümü de hesap düğümleri de aynı dosyaları görür", "the login node and the compute nodes see the same files")}</text>'
    return FIG(s, W, H,
        "Bir kümenin yapısı (TRUBA'daki adlarla). Giriş düğümünde yalnızca dosya düzenler ve iş gönderirsin; ağır işi Slurm'ün seçtiği hesap düğümleri yapar. Turuncu kareler kullanımda olan çekirdeklerdir.",
        "How a cluster is laid out (with TRUBA's names). On the login node you only edit files and submit jobs; the heavy work runs on the compute nodes Slurm picks. Orange squares are cores in use.", "cl")


# ------------------------------------------------------------------ Git
def fig_git_areas():
    W, H = 680, 170
    xs = [10, 182, 354, 526]
    names = [("Çalışma klasörü", "Working folder", "dosyaları düzenlediğin yer", "where you edit files"),
             ("Hazırlık alanı", "Staging area", "commit'e girecekler", "what goes into the commit"),
             ("Yerel depo (.git)", "Local repo (.git)", "commit'lerin geçmişi", "the history of commits"),
             ("GitHub", "GitHub", "uzak kopya", "the remote copy")]
    s = ""
    for x, (a, b, c, d) in zip(xs, names):
        s += f'<rect x="{x}" y="30" width="140" height="64" rx="9" {BOX if a != "GitHub" else "fill=" + chr(34) + "var(--fig-a)" + chr(34) + " stroke=" + chr(34) + "none" + chr(34)}/>'
        col = "#fff" if a == "GitHub" else "var(--text)"
        sub = "#dfe7ef" if a == "GitHub" else "var(--dim)"
        s += f'<text x="{x+70}" y="58" text-anchor="middle" style="fill:{col};font-weight:600">{L(a, b)}</text>'
        s += f'<text x="{x+70}" y="76" text-anchor="middle" style="fill:{sub};font-size:10.5px">{L(c, d)}</text>'
    for i, lab in enumerate(["git add", "git commit", "git push"]):
        s += arrow(xs[i] + 142, 62, xs[i + 1] - 2, 62, "ga", lab, dy=-40)
    s += f'<path d="M596,96 V130 H80 V98" fill="none" stroke="var(--dim)" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#arga)"/>'
    s += f'<text x="340" y="148" text-anchor="middle" style="font-family:var(--mono);font-size:11px">git pull</text>'
    s += f'<text x="340" y="164" text-anchor="middle" style="font-size:11px">{L("GitHub’daki yenilikleri çalışma klasörüne getirir", "brings changes from GitHub into your working folder")}</text>'
    return FIG(s, W, H,
        "Bir değişikliğin Git'teki yolu. <code>git status</code> her an hangi dosyanın hangi kutuda olduğunu söyler.",
        "The path a change takes in Git. <code>git status</code> tells you at any moment which file is in which box.", "ga")


def fig_git_branch():
    W, H = 600, 150
    s = f'<line x1="30" y1="50" x2="570" y2="50" stroke="var(--fig-a)" stroke-width="3"/>'
    s += f'<path d="M150,50 C190,50 190,110 230,110 L390,110 C430,110 430,50 470,50" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
    for x in (50, 150, 300, 470, 550):
        s += f'<circle cx="{x}" cy="50" r="9" fill="var(--surface)" stroke="var(--fig-a)" stroke-width="3"/>'
    for x in (250, 330):
        s += f'<circle cx="{x}" cy="110" r="9" fill="var(--surface)" stroke="{ORANGE}" stroke-width="3"/>'
    s += f'<text x="30" y="30" style="font-weight:600;fill:var(--text)">main</text>'
    s += f'<text x="250" y="138" style="font-weight:600;fill:{ORANGE}">{L("esik-3", "threshold-3")}</text>'
    s += f'<text x="150" y="28" text-anchor="middle" style="font-family:var(--mono);font-size:11px">git switch -c</text>'
    s += f'<text x="470" y="28" text-anchor="middle" style="font-family:var(--mono);font-size:11px">git merge</text>'
    s += f'<text x="300" y="28" text-anchor="middle" style="font-size:11px">{L("main ilerlemeye devam edebilir", "main can keep moving")}</text>'
    return FIG(s, W, H,
        "Bir dal ana çizgiden ayrılır, kendi commit'lerini toplar ve işi bitince <code>git merge</code> ile geri katılır. Daire başına bir commit.",
        "A branch leaves the main line, collects its own commits and joins back with <code>git merge</code> when the work is done. One circle per commit.", "gb")


# ------------------------------------------------------------------ Nextflow
def fig_nextflow():
    W, H = 660, 250
    s = ""
    for i in range(8):
        y = 14 + i * 27
        s += f'<rect x="10" y="{y}" width="104" height="20" rx="4" {BOX}/><text x="62" y="{y+14}" text-anchor="middle" style="font-family:var(--mono);font-size:10px;fill:var(--text)">S0{i+1}_R1.fastq.gz</text>'
        s += f'<line x1="114" y1="{y+10}" x2="160" y2="{y+10}" stroke="var(--line-2)"/>'
        s += f'<rect x="250" y="{y}" width="124" height="20" rx="4" fill="var(--fig-a)"/><text x="312" y="{y+14}" text-anchor="middle" style="fill:#fff;font-size:10.5px;font-weight:600">COUNT_READS (S0{i+1})</text>'
        s += f'<line x1="200" y1="{y+10}" x2="248" y2="{y+10}" stroke="var(--dim)" stroke-width="1.2" marker-end="url(#arnf)"/>'
        s += f'<path d="M374,{y+10} C410,{y+10} 410,124 444,124" fill="none" stroke="var(--line-2)"/>'
    s += f'<rect x="160" y="10" width="40" height="222" rx="20" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += f'<text x="180" y="246" text-anchor="middle" style="font-size:11px;fill:{ORANGE}">reads_ch</text>'
    s += f'<text x="426" y="114" text-anchor="middle" style="font-family:var(--mono);font-size:10.5px">collect()</text>'
    s += arrow(444, 124, 470, 124, "nf")
    s += box(472, 102, 92, 44, "SUMMARY", "SUMMARY", fill="var(--fig-a)", bold=True)
    s += arrow(564, 124, 586, 124, "nf")
    s += box(588, 102, 64, 44, "results/", "results/")
    return FIG(s, W, H,
        "<code>count_reads.nf</code> çalışınca olanlar. Kanal (turuncu) eşleşen 8 dosyayı taşır; <code>COUNT_READS</code> her dosya için bir görev başlatır ve görevler birbirini beklemeden paralel çalışır. <code>collect()</code> 8 çıktıyı toplar; <code>SUMMARY</code> bir kez çalışır ve sonucu <code>results/</code>'a kopyalar.",
        "What happens when <code>count_reads.nf</code> runs. The channel (orange) carries the 8 matching files; <code>COUNT_READS</code> starts one task per file, and tasks run in parallel without waiting for one another. <code>collect()</code> gathers the 8 outputs; <code>SUMMARY</code> runs once and copies the result to <code>results/</code>.", "nf")


# ------------------------------------------------------------------ 16S and shotgun overviews
def fig_16s():
    return flow([
        ("Ham okumalar", "Raw reads", "R1 + R2 FASTQ", "R1 + R2 FASTQ"),
        ("Kalite kontrol", "Quality control", "FastQC, MultiQC", "FastQC, MultiQC"),
        ("Primer kesimi", "Primer removal", "cutadapt", "cutadapt"),
        ("Filtre ve kesim", "Filter and trim", "truncLen, maxEE", "truncLen, maxEE"),
        ("Hata modeli", "Error model", "learnErrors", "learnErrors"),
        ("Denoising", "Denoising", "dada (R1, R2 ayrı)", "dada (R1, R2 separately)"),
        ("Birleştirme", "Merging", "mergePairs", "mergePairs"),
        ("Kimera temizliği", "Chimera removal", "removeBimeraDenovo", "removeBimeraDenovo"),
        ("Taksonomi", "Taxonomy", "SILVA, GTDB…", "SILVA, GTDB…"),
        ("Temizlik", "Clean-up", "mitokondri, kloroplast", "mitochondria, chloroplast"),
        ("ASV tablosu", "ASV table", "örnek × ASV", "sample × ASV"),
        ("İstatistik", "Statistics", "çeşitlilik, PERMANOVA", "diversity, PERMANOVA")],
        "s16", "16S analizinin adımları, DADA2 ile. nf-core/ampliseq ve QIIME 2 de aynı adımlardan geçer; yalnızca adımları kimin çalıştırdığı değişir.",
        "The steps of a 16S analysis with DADA2. nf-core/ampliseq and QIIME 2 go through the same steps; only who runs them changes.")


def fig_shotgun():
    W, H = 660, 236
    mid = "sg"
    s = box(10, 92, 110, 50, "Ham okumalar", "Raw reads", bold=True)
    s += arrow(120, 117, 140, 117, mid)
    s += box(142, 92, 110, 50, "QC ve kesim", "QC and trimming", bold=True)
    s += f'<text x="197" y="158" text-anchor="middle" style="font-size:11px">fastp, Trimmomatic</text>'
    s += arrow(252, 117, 272, 117, mid)
    s += box(274, 92, 110, 50, "Host temizleme", "Host removal", bold=True)
    s += f'<text x="329" y="158" text-anchor="middle" style="font-size:11px">Bowtie2</text>'
    lanes = [(18, "Taksonomik profil", "Taxonomic profile", "Kraken2 + Bracken, MetaPhlAn", "Kraken2 + Bracken, MetaPhlAn"),
             (92, "Fonksiyonel profil", "Functional profile", "HUMAnN", "HUMAnN"),
             (166, "Assembly → binning → MAG", "Assembly → binning → MAG", "MEGAHIT, MetaBAT2, CheckM2", "MEGAHIT, MetaBAT2, CheckM2")]
    for y, a, b, c, d in lanes:
        s += f'<path d="M384,117 C410,117 410,{y+25} 436,{y+25}" fill="none" stroke="var(--dim)" stroke-width="1.4" marker-end="url(#ar{mid})"/>'
        s += f'<rect x="438" y="{y}" width="212" height="50" rx="9" {BOX}/>'
        s += f'<text x="544" y="{y+21}" text-anchor="middle" style="fill:var(--text);font-weight:600">{L(a, b)}</text>'
        s += f'<text x="544" y="{y+38}" text-anchor="middle" style="font-size:11px">{L(c, d)}</text>'
    return FIG(s, W, H,
        "Shotgun analizinin ana yolları. İlk üç adım her yolda ortaktır; sonra soruya göre bir ya da birkaç dal seçilir. nf-core/taxprofiler üst iki dalı, nf-core/mag alttaki dalı çalıştırır.",
        "The main routes of a shotgun analysis. The first three steps are shared; then you pick one or more branches depending on the question. nf-core/taxprofiler runs the top two branches, nf-core/mag the bottom one.", mid)


# ------------------------------------------------------------------ real images
def IMG(src, cap_tr, cap_en, alt="", w=None):
    st = f' style="max-width:{w}px"' if w else ""
    return (f'<figure class="fig shotfig"><img src="img/{src}" alt="{alt}" loading="lazy"{st}>'
            f'<figcaption>{T(cap_tr, cap_en)}</figcaption></figure>')


def IMG2(a, b, la, lb, cap_tr, cap_en):
    def one(src, lab):
        return f'<div><div class="pairlab">{T(*lab)}</div><img src="img/{src}" alt="" loading="lazy"></div>'
    return (f'<figure class="fig shotfig"><div class="pair">{one(a, la)}{one(b, lb)}</div>'
            f'<figcaption>{T(cap_tr, cap_en)}</figcaption></figure>')


def fig_rstudio_real():
    pins = [(1, 30, 40), (2, 30, 88), (3, 84, 30), (4, 84, 74)]
    p = "".join(f'<span class="pin" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y in pins)
    return (f'<figure class="fig shotfig"><div class="shot"><img src="img/rstudio.png" alt="RStudio" loading="lazy">{p}</div>'
            f'<figcaption>{T("RStudio ilk açıldığında. <b>1 Kaynak (Source):</b> betik dosyalarını yazdığın editör; satırı ya da seçimi <kbd>Ctrl</kbd>+<kbd>Enter</kbd> ile ya da sağ üstteki <em>Run</em> düğmesiyle çalıştırırsın. Bu bölme ilk açılışta görünmeyebilir; <em>File → New File → R Script</em> açar. <b>2 Konsol (Console):</b> kodun çalıştığı ve sonuçların yazıldığı yer; üstünde R sürümü ve çalışma klasörü (<code>~/</code>) yazar. <b>3 Ortam (Environment):</b> o an bellekte duran nesneler; bir tabloya tıklarsan açılır. <b>4 Dosyalar, grafikler, paketler, yardım:</b> proje klasörü, çizdiğin grafikler, kurulu paketler ve <code>?vegdist</code> gibi yardım sayfaları burada açılır. Sağ üstteki <em>Project: (None)</em> henüz bir proje açılmadığını gösterir.", "RStudio when first opened. <b>1 Source:</b> the editor where you write script files; run a line or a selection with <kbd>Ctrl</kbd>+<kbd>Enter</kbd> or the <em>Run</em> button at the top right. This pane may not show on first launch; <em>File → New File → R Script</em> opens it. <b>2 Console:</b> where code runs and results are printed; its header shows the R version and the working folder (<code>~/</code>). <b>3 Environment:</b> the objects currently in memory; click a table to open it. <b>4 Files, Plots, Packages, Help:</b> the project folder, the plots you draw, installed packages and help pages such as <code>?vegdist</code> open here. <em>Project: (None)</em> at the top right means no project is open yet.")}</figcaption></figure>')


def fig_heat_real():
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    d = json.load(open(os.path.join(here, "srna_status.json")))
    short = ["Basic stats", "Seq quality", "Read quality", "Seq content", "GC content", "N content", "Length dist.", "Duplication", "Overrep. seqs", "Adapters"]
    col = {1: "#5bb764", 0.5: "#e6b545", 0.25: "#e0605a"}
    cw, rh, x0, y0 = 50, 3.2, 20, 84
    z = d["z"]
    W, H = x0 + cw * len(short) + 20, y0 + rh * len(z) + 34
    s = ""
    for j, m in enumerate(short):
        s += f'<text transform="translate({x0+j*cw+cw/2+4},{y0-6}) rotate(-45)" style="font-size:10.5px">{m}</text>'
    for i, row in enumerate(z):
        for j, v in enumerate(row):
            s += f'<rect x="{x0+j*cw+1}" y="{y0+i*rh:.1f}" width="{cw-2}" height="{rh+0.3:.1f}" fill="{col.get(v, "#999")}"/>'
    for k, (lab, v) in enumerate([("pass", 1), ("warn", 0.5), ("fail", 0.25)]):
        s += f'<rect x="{x0+k*70}" y="{H-22}" width="12" height="12" fill="{col[v]}"/><text x="{x0+k*70+17}" y="{H-12}">{lab}</text>'
    return FIG(s, W, H,
        "Gerçek bir koşunun MultiQC <em>Status Checks</em> tablosu: 106 dosya, her satır bir dosya (örnek adları gizlendi). Bu bir mikrobiyom koşusu değil: aşırı temsil edilen diziler tRNA parçalarına benziyor, yani küçük RNA kütüphanesi. Okuma uzunluğu 150 baz, DNA parçaları ise 20–35 baz civarında; bu yüzden hemen her okumada adaptör var ve <em>Adapter Content</em> bütün satırlarda kırmızı. Bu kütüphane türü için beklenen bir durum; 16S ya da shotgun verisinde aynı tablo ciddi bir sorun olurdu.",
        "The MultiQC <em>Status Checks</em> table of a real run: 106 files, one row per file (sample names hidden). This isn't a microbiome run: the overrepresented sequences look like tRNA fragments, i.e. a small-RNA library. Reads are 150 bases but the DNA fragments are around 20–35 bases, so almost every read contains adapter and <em>Adapter Content</em> is red in every row. That's expected for this library type; in 16S or shotgun data the same table would mean a serious problem.", "hr")
