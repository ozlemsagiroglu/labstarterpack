"""HTML üretici yardımcıları / HTML builder helpers for the starter pack."""
import html as _h
import re
from i18n_code import tr2en

def esc(s):
    return _h.escape(s, quote=False)

def T(tr, en, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}><span class="tr">{tr}</span><span class="en">{en}</span></{tag}>'

def P(tr, en):
    return f'<p class="tr">{tr}</p><p class="en">{en}</p>'

def B(tr, en):
    """Blok içerik (liste, birden çok paragraf) / block content"""
    return f'<div class="tr">{tr}</div><div class="en">{en}</div>'

def UL(items):
    """items: [(tr, en), ...]"""
    tr = "".join(f"<li>{a}</li>" for a, b in items)
    en = "".join(f"<li>{b}</li>" for a, b in items)
    return f'<ul class="tr">{tr}</ul><ul class="en">{en}</ul>'

def OL(items):
    tr = "".join(f"<li>{a}</li>" for a, b in items)
    en = "".join(f"<li>{b}</li>" for a, b in items)
    return f'<ol class="tr">{tr}</ol><ol class="en">{en}</ol>'

def _code_one(text, cls=""):
    out = []
    for line in text.split("\n"):
        e = esc(line)
        if line.lstrip().startswith("#") and not line.lstrip().startswith("#!") and not line.lstrip().startswith("#SBATCH"):
            e = f'<span class="c">{e}</span>'
        elif line.lstrip().startswith("//"):
            e = f'<span class="c">{e}</span>'
        else:
            m = re.match(r"^(.*?\S)(\s{2,}(?:#|//)\s.*)$", line)
            if m and "'" not in m.group(2) and '"' not in m.group(2):
                e = esc(m.group(1)) + f'<span class="c">{esc(m.group(2))}</span>'
        out.append(e)
    body = "\n".join(out).replace("{{REPO}}", '<span data-repo></span>').replace("{{DATA_ZIP}}", '<span data-zip>{{DATA_ZIP}}</span>')
    return f'<div class="code{(" " + cls) if cls else ""}"><pre>{body}</pre></div>'

def CODE(text, en=None):
    """Kod bloğu. en verilirse İngilizce modda o gösterilir; verilmezse çeviri tablosu kullanılır."""
    text = text.strip("\n")
    en = en.strip("\n") if en is not None else tr2en(text)
    if en == text:
        return _code_one(text)
    return _code_one(text, "tr") + _code_one(en, "en")

def TBL(head_tr, head_en, rows):
    """rows: [(cmd, tr, en)]"""
    h_tr = "".join(f"<th>{x}</th>" for x in head_tr)
    h_en = "".join(f"<th>{x}</th>" for x in head_en)
    r_tr = "".join(f"<tr><td>{esc(r[0])}</td><td>{r[1]}</td></tr>" for r in rows)
    r_en = "".join(f"<tr><td>{esc(r[3] if len(r) > 3 else tr2en(r[0]))}</td><td>{r[2]}</td></tr>" for r in rows)
    return (f'<div class="tbl tr"><table><thead><tr>{h_tr}</tr></thead><tbody>{r_tr}</tbody></table></div>'
            f'<div class="tbl en"><table><thead><tr>{h_en}</tr></thead><tbody>{r_en}</tbody></table></div>')

CMD = (["Komut", "Ne yapar"], ["Command", "What it does"])

def CT(rows):
    return TBL(CMD[0], CMD[1], rows)

def NOTE(tr, en, icon="💡", kind=""):
    return f'<div class="note {kind}"><span class="i">{icon}</span><span><span class="tr">{tr}</span><span class="en">{en}</span></span></div>'

def MINIS(items):
    """items: [(title_tr, title_en, body_tr, body_en)]"""
    s = '<div class="grid2">'
    for a, b, c, d in items:
        s += f'<div class="mini"><b>{T(a, b)}</b><span>{T(c, d)}</span></div>'
    return s + "</div>"

def H4(tr, en):
    return T(tr, en, "h4")


def _abil(phrase):
    """'... çevirmek' -> '... çevirebilmek' (Türkçe ünlü uyumu)"""
    words = phrase.split(" ")
    w = words[-1]
    m = re.match(r"^(.*?)(mek|mak)$", w)
    if not m:
        return phrase
    stem = m.group(1)
    if stem.endswith("et") and w.endswith("etmek"):
        stem = stem[:-1] + "d"
    vowels = [c for c in stem if c in "aeıioöuüâ"]
    back = vowels and vowels[-1] in "aıouâ"
    buf = "y" if stem[-1] in "aeıioöuüâ" else ""
    words[-1] = stem + buf + ("abilmek" if back else "ebilmek")
    return " ".join(words)

def _cap(s):
    return s[:1].upper() + s[1:] if s else s

def LESSON(id_, tr, en, body):
    return f'<div class="lesson" id="{id_}"><h3>{T(tr, en)}</h3>{body}</div>'


# Alıştırma başına ek gereksinimler (veri paketi hepsinde gerekli)
NEEDS = {
    "l3_seqkit":   ("seqkit (conda ile kurulur)", "seqkit (installed with conda)"),
    "l3_apptainer":("Apptainer (Linux ya da WSL)", "Apptainer (Linux or WSL)"),
    "l5_nf_total": ("Nextflow ve Java (conda ile kurulur)", "Nextflow and Java (installed with conda)"),
    "l6_shannon":  ("Python ve pandas", "Python and pandas"),
    "l7_min_depth":("Python ve pandas", "Python and pandas"),
    "l7_top_genus_treat": ("Python ve pandas", "Python and pandas"),
    "l6_bray":     ("R ve vegan paketi", "R and the vegan package"),
    "p_age":       ("Python", "Python"),
    "p_filter":    ("Python ve pandas", "Python and pandas"),
    "r_bmi":       ("R", "R"),
    "g_status":    ("git", "git"),
    "g_ignore":    ("git", "git"),
    "g_merge":     ("git", "git"),
}
DEFAULT_NEED = ("yalnızca terminal", "a terminal only")

WHERE = {
    "local": ("💻 kendi terminalin", "💻 your terminal"),
    "linux": ("🐧 Linux / WSL", "🐧 Linux / WSL"),
    "python": ("🐍 Python", "🐍 Python"),
    "r": ("📊 R", "📊 R"),
    "read": ("👀 çıktıyı oku", "👀 read the output"),
}

def ALT_RUN(tr, en):
    return (f'<details class="alt-run"><summary>{T("Kendi bilgisayarında çalıştıramıyor musun?", "Can't run it on your own computer?")}</summary>'
            f'{B(tr, en)}</details>')

def EX(id_, title_tr, title_en, q_tr, q_en, hint_tr, hint_en, sol_code, where="local",
       ph=("cevap", "answer"), sol_note=("", ""), alt=None):
    w = WHERE[where]
    sol_extra = P(*sol_note) if sol_note[0] else ""
    alt_html = ALT_RUN(*alt) if alt else ""
    return f'''<div class="ex" id="{id_}">
  <div class="bhead"><span class="badge b-ex">{T("Alıştırma", "Exercise")}</span><span class="badge where">{T(*w)}</span><a class="badge b-data" href="#l0-clone">{T("📦 alıştırma verisi", "📦 exercise data")}</a><span class="state"></span><h4>{T(title_tr, title_en)}</h4></div>
  <p class="needs">{T("Gerekenler: alıştırma verisi + " + NEEDS.get(id_, DEFAULT_NEED)[0], "You need: the exercise data + " + NEEDS.get(id_, DEFAULT_NEED)[1])}</p>
  <p class="q">{T(q_tr, q_en)}</p>
  <div class="ans-row"><input class="pill-input" autocomplete="off" spellcheck="false" data-ph-tr="{ph[0]}" data-ph-en="{ph[1]}"><button class="btn check">{T("Kontrol et", "Check")}</button></div>
  <div class="fb"></div>
  <div class="hint"><div class="lbl">{T("İpucu", "Hint")}</div><div class="hint-text">{T(hint_tr, hint_en)}</div></div>
  <div class="sol"><div class="lbl">{T("Çözüm yolu (cevabın kendisi değil, onu bulduran komut)", "Solution path (the command that finds it, not the answer itself)")}</div>{CODE(sol_code)}{sol_extra}</div>
  {alt_html}
</div>'''

QUIZ_DATA = {}

def QUIZ(id_, title_tr, title_en, qs):
    """qs: [(q_tr, q_en, [(tr,en),...], correct_index, why_tr, why_en)]"""
    QUIZ_DATA[id_] = qs
    s = f'<div class="quiz" id="{id_}"><div class="bhead"><span class="badge b-qz">{T("Kısa sınav", "Quiz")}</span><span class="badge where">{T("geçmek için %75", "75% to pass")}</span><span class="state"></span><h4>{T(title_tr, title_en)}</h4></div>'
    for q_tr, q_en, opts, ci, w_tr, w_en in qs:
        keys = "abcdef"
        s += f'<div class="qq" data-a="{keys[ci]}"><p>{T(q_tr, q_en)}</p><div class="opts">'
        for k, (a, b) in zip(keys, opts):
            s += f'<button class="opt" data-k="{k}">{T(a, b)}</button>'
        s += f'</div><div class="why">{T(w_tr, w_en)}</div></div>'
    return s + "</div>"

def REPLAY(id_, title_tr, title_en, intro_tr, intro_en, steps, term="bash", where="read", alt=None):
    """steps: [(cmd, output, note_tr, note_en)] veya (cmd, output, note_tr, note_en, prompt)
    Çıktıda [[...]] işaretli yerler vurgulanır."""
    s = f'<div class="replay" id="{id_}" data-term="{_h.escape(term, quote=True)}" data-term-en="{_h.escape(tr2en(term), quote=True)}"><div class="bhead"><span class="badge b-rp">{T("Terminal tekrarı", "Terminal replay")}</span><span class="badge where">{T("çalıştırma yok · örnek çıktı", "nothing to run · example output")}</span><span class="state"></span><h4>{T(title_tr, title_en)}</h4></div>'
    s += f'<p class="q" style="color:var(--dim);margin:0 0 12px">{T(intro_tr, intro_en)}</p><div class="rp-src">'
    for st in steps:
        cmd, out, ntr, nen = st[:4]
        prompt = st[4] if len(st) > 4 else "$"
        s += (f'<div class="step" data-cmd="{_h.escape(cmd, quote=True)}" data-cmd-en="{_h.escape(tr2en(cmd), quote=True)}" data-prompt="{_h.escape(prompt, quote=True)}">'
              f'<pre class="o-tr">{esc(out)}</pre><pre class="o-en">{esc(tr2en(out))}</pre><div class="tr">{ntr}</div><div class="en">{nen}</div></div>')
    s += "</div>"
    if alt:
        s += ALT_RUN(*alt)
    return s + "</div>"

def LEVEL(n, id_, *args):
    """Eski seviye tanımları artık yalnızca parça havuzu: son argüman parça listesi."""
    return args[-1]

def COURSE(id_, icon, cat, title_tr, title_en, short_tr, short_en, goal_tr, goal_en,
           time_tr, time_en, level, outcomes, parts, prereq=()):
    """Bağımsız kurs. level: 1 başlangıç, 2 orta, 3 ileri. prereq: [(course_id, tr, en)]"""
    lv = {1: ("Başlangıç", "Beginner"), 2: ("Orta", "Intermediate"), 3: ("İleri", "Advanced")}[level]
    pre = ""
    if prereq:
        links = ", ".join(f'<a href="#{c}">{T(a, b)}</a>' for c, a, b in prereq)
        pre = f'<p class="prereq">{T("Önerilen ön bilgi:", "Suggested background:")} {links}</p>'
    else:
        pre = f'<p class="prereq">{T("Ön bilgi gerekmez.", "No background needed.")}</p>'
    oc = UL([(_cap(_abil(a)), _cap(b)) for a, b in outcomes])
    n_ex = sum(p.count('<div class="ex" id=') for p in parts)
    if n_ex:
        pre += (f'<div class="data-box"><span class="i">📦</span><div><b>{T("Önce alıştırma verisini indir", "Download the exercise data first")}</b>'
                f'<span>{T((f"Bu kurstaki {n_ex} alıştırma, kendi terminalinde çözülüyor ve alıştırma verisini kullanıyor." if n_ex > 1 else "Bu kurstaki alıştırma, kendi terminalinde çözülüyor ve alıştırma verisini kullanıyor."), (f"The {n_ex} exercises in this course are solved in your own terminal and use the exercise data." if n_ex > 1 else "The exercise in this course is solved in your own terminal and uses the exercise data."))}</span></div>'
                f'<div class="data-actions"><a class="btn small" href="starterpack-data.zip" download>{T("Veriyi indir (zip)", "Download data (zip)")}</a><a class="linkbtn" href="#l0-clone">{T("Nasıl açılır?", "How to unpack it")}</a></div></div>')
    return f'''<section class="level" id="{id_}" data-cat="{cat}" data-level="{level}" data-icon="{icon}">
  <div class="lv-head">
    <div class="k"><span class="kicon">{icon}</span> {T("KURS", "COURSE")} · <span class="hcount"></span></div>
    <h2>{T(title_tr, title_en)}</h2>
    <div class="short" hidden>{T(short_tr, short_en)}</div>
    <p class="goal">{T(goal_tr, goal_en)}</p>
    <div class="facts"><span class="tag">⏱ {T(time_tr, time_en)}</span><span class="tag lvl lvl{level}">{T(*lv)}</span></div>
    {pre}
    <div class="outcomes"><b>{T("Kazanımlar", "Learning outcomes")}</b>{oc}</div>
    <div class="pbar"><i></i></div>
  </div>
  {"".join(parts)}
  <div class="lv-done"><b>{T("🎉 Kurs tamamlandı!", "🎉 Course complete!")}</b><p style="margin:6px 0 0;color:var(--dim)">{T("İstediğin başka bir kursa geçebilirsin. Mentoruna rapor göndermek için sağ üstteki ilerleme halkasına tıkla.", "Pick any other course you like. To send your mentor a report, click the progress ring at the top right.")}</p></div>
</section>'''
