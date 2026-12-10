#!/usr/bin/env python3
"""Starter pack derleyicisi / builder.
İçerik modüllerini şablona yerleştirir, cevapları hash'ler, logoyu gömer.
Kullanım: python3 build.py  →  repo/index.html
"""
import base64, datetime, hashlib, json, os, re, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
# _build/ içinden çalışıyorsa çıktı repo köküne, değilse ./repo altına yazılır
OUT_DIR = os.path.join(HERE, "..") if os.path.basename(HERE) == "_build" else os.path.join(HERE, "repo")
from courses import COURSES, CATS, PATHS, RESOURCES, UNUSED

REPO_URL = "https://github.com/umuraslan/lab-starterpack.git"
SITE_URL = "https://ozlemsagiroglu.github.io/labstarterpack/"
DATA_ZIP = SITE_URL + "starterpack-data.zip"

# Cevaplar: t = "num" (d ondalık) ya da "text"; birden çok kabul edilen değer olabilir.
ANS = {
    "l0_secret":         ("text", ["microbiome-ready"]),
    "l1_nfiles":         ("num", 0, [16]),
    "l1_meta_rows":      ("num", 0, [8]),
    "l1_treat":          ("num", 0, [4]),
    "l1_s01reads":       ("num", 0, [2140]),
    "l1_header":         ("text", ["@M05412:118:000000000-LBX7K:1:1101:15360:8452 2:N:0:3", "M05412:118:000000000-LBX7K:1:1101:15360:8452 2:N:0:3"]),
    "l1_bacteroides":    ("num", 0, [3]),
    "l2_total_reads":    ("num", 0, [16117]),
    "l2_min_sample":     ("text", ["S04"]),
    "l2_md5":            ("text", ["S06_R2.fastq.gz", "S06_R2", "S06_R2.fastq.gz: FAILED"]),
    "l2_phyla":          ("num", 0, [6]),
    "l2_short":          ("num", 0, [229]),
    "l2_sum_s02":        ("num", 0, [15233]),
    "l3_seqkit":         ("num", 0, [558100]),
    "l3_apptainer":      ("num", 0, [1724]),
    "l4_array":          ("text", ["S03"]),
    "l4_pending_ayse":   ("num", 0, [4]),
    "l4_exit":           ("num", 0, [137]),
    "l5_nf_total":       ("num", 0, [14875]),
    "l6_shannon":        ("num", 2, [2.535158]),
    "l6_bray":           ("num", 3, [0.4539879]),
    "l7_filtered_asvs":  ("num", 0, [46]),
    "l7_min_depth":      ("num", 0, [9755]),
    "l7_top_genus_treat":("text", ["Streptococcus", "g__Streptococcus"]),
    "l7_host_m02":       ("num", 2, [18.40]),
    "l7_top_species_m03":("text", ["Segatella copri", "Segatella_copri", "s__Segatella_copri", "Prevotella copri"]),
    "l7_akk_m04":        ("num", 0, [90731]),
    "qc_lowest":         ("text", ["p07"]),
    "qc_mismatch":       ("text", ["p09"]),
    "qc_adapter":        ("num", 0, [4]),
    "qc_gc":             ("text", ["m02"]),
    "sra_len":           ("num", 0, [500]),
    "sra_pairs":         ("num", 0, [300]),
    "sra_qual":          ("num", 0, [2]),
    "g_status":          ("text", ["M"]),
    "p_age":             ("num", 0, [4]),
    "p_filter":          ("num", 0, [2]),
    "r_bmi":             ("num", 2, [26.95]),
    "g_ignore":          ("num", 0, [18]),
    "g_merge":           ("num", 0, [3]),
    "h_module":          ("text", ["1.21", "apps/samtools/1.21", "samtools/1.21"]),
}

def norm_text(s):
    s = s.strip().lower()
    s = re.sub(r'^["\'`]+|["\'`]+$', "", s)
    return re.sub(r"\s+", " ", s)

def spec(id_, a):
    if a[0] == "num":
        _, d, vals = a
        norms = [f"{v:.{d}f}" for v in vals]
        return {"t": "num", "d": d, "s": id_, "h": [hashlib.sha256(f"{id_}|{n}".encode()).hexdigest() for n in norms]}
    _, vals = a
    return {"t": "text", "s": id_, "h": [hashlib.sha256(f"{id_}|{norm_text(v)}".encode()).hexdigest() for v in vals]}

def main():
    print("kullanılmayan parçalar / unused parts:", UNUSED)
    content = "\n".join(COURSES) + "\n" + RESOURCES
    ex_ids = re.findall(r'<div class="ex" id="([^"]+)"', content)
    missing = [i for i in ex_ids if i not in ANS]
    extra = [i for i in ANS if i not in ex_ids]
    assert not missing and not extra, (missing, extra)
    ids = re.findall(r'class="(?:lesson|ex|replay|quiz)" id="([^"]+)"', content)
    assert len(ids) == len(set(ids)), "duplicate ids"
    answers = {i: spec(i, ANS[i]) for i in ex_ids}
    logo = base64.b64encode(open(os.path.join(HERE, "logo_symbol_small.png"), "rb").read()).decode()
    t = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    t = (t.replace("{{CONTENT}}", content)
          .replace("{{ANSWERS}}", json.dumps(answers, separators=(",", ":")))
          .replace("{{LOGO_SYMBOL}}", logo)
          .replace("{{REPO_SSH}}", REPO_URL)
          .replace("{{SITE_URL}}", SITE_URL)
          .replace("{{DATA_ZIP}}", DATA_ZIP)
          .replace("{{REPO_PAGE}}", REPO_URL[:-4])
          .replace("{{CATS}}", json.dumps([{"id": c, "tr": a, "en": e} for c, a, e in CATS], ensure_ascii=False))
          .replace("{{PATHS}}", json.dumps(PATHS, ensure_ascii=False))
          .replace("{{BUILD_DATE}}", datetime.date.today().strftime("%Y-%m")))
    assert "{{" not in t.replace("${", ""), re.findall(r"\{\{[A-Z_]+\}\}", t)
    open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8").write(t)
    import shutil
    src_img = os.path.join(HERE, "img")
    if os.path.isdir(src_img):
        shutil.copytree(src_img, os.path.join(OUT_DIR, "img"), dirs_exist_ok=True)
    print(f"index.html: {len(t)/1024:.0f} KB, {len(ids)} parts, {len(ex_ids)} exercises")

def make_zip():
    """Alıştırma paketi: data/, workflows/, envs/ → starterpack-data.zip (sabit zaman damgalı, tekrarlanabilir)."""
    path = os.path.join(OUT_DIR, "starterpack-data.zip")
    files = []
    for top in ("data", "workflows", "envs"):
        for root, _, names in os.walk(os.path.join(OUT_DIR, top)):
            for n in names:
                files.append(os.path.relpath(os.path.join(root, n), OUT_DIR))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in sorted(files):
            info = zipfile.ZipInfo("starterpack-data/" + rel.replace(os.sep, "/"), date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, open(os.path.join(OUT_DIR, rel), "rb").read())
    print(f"starterpack-data.zip: {len(files)} files, {os.path.getsize(path)/1024:.0f} KB")

if __name__ == "__main__":
    main()
    make_zip()
