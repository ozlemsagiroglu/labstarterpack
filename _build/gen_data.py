#!/usr/bin/env python3
"""Generate the small synthetic exercise dataset for the Arıkan Lab starter pack.

Everything here is SYNTHETIC: sequences are random, counts are simulated.
Formats mimic the real files (FASTQ, ASV table, Kraken2 report, Slurm log).
Run:  python3 gen_data.py <outdir>
"""
import gzip, hashlib, os, random, sys
import numpy as np

OUT = sys.argv[1]
rng = random.Random(42)
np_rng = np.random.default_rng(42)

def w(path, text):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)

# ---------------------------------------------------------------- metadata
samples = [f"S{i:02d}" for i in range(1, 9)]
groups = {"S01": "Control", "S02": "Treatment", "S03": "Treatment", "S04": "Control",
          "S05": "Control", "S06": "Treatment", "S07": "Control", "S08": "Treatment"}
sex = {"S01": "F", "S02": "M", "S03": "F", "S04": "M", "S05": "M", "S06": "F", "S07": "F", "S08": "M"}
age = {"S01": 34, "S02": 41, "S03": 29, "S04": 52, "S05": 47, "S06": 38, "S07": 25, "S08": 56}
bmi = {"S01": 22.4, "S02": 27.9, "S03": 24.1, "S04": 30.2, "S05": 23.7, "S06": 26.5, "S07": 21.8, "S08": 29.3}
abx = {"S01": "no", "S02": "yes", "S03": "no", "S04": "no", "S05": "yes", "S06": "no", "S07": "no", "S08": "yes"}
run = {s: ("run1" if i < 4 else "run2") for i, s in enumerate(samples)}
meta = "sample_id\tgroup\tsex\tage\tbmi\tantibiotics_6mo\tseq_run\n"
for s in samples:
    meta += f"{s}\t{groups[s]}\t{sex[s]}\t{age[s]}\t{bmi[s]}\t{abx[s]}\t{run[s]}\n"
w("16s/metadata.tsv", meta)

# ---------------------------------------------------------------- 16S reads
templates = ["".join(rng.choice("ACGT") for _ in range(253)) for _ in range(12)]
read_counts = {"S01": 2140, "S02": 1876, "S03": 2532, "S04": 1203, "S05": 2987, "S06": 1650, "S07": 2311, "S08": 1418}
QHI = "FFFFFFFFF:FFFFFFFF:FFFF,FFFFFFFFFF"

def mutate(seq, rate=0.01):
    s = list(seq)
    for i in range(len(s)):
        if rng.random() < rate:
            s[i] = rng.choice("ACGT")
    return "".join(s)

def revcomp(s):
    return s[::-1].translate(str.maketrans("ACGT", "TGCA"))

def qual(n, bad=False):
    q = []
    for i in range(n):
        if bad:
            c = rng.choice("#,:F") if i > n * 0.4 else rng.choice(":F")
        else:
            c = "F" if rng.random() > 0.08 + i / n * 0.25 else rng.choice(",:")
        q.append(c)
    return "".join(q)

for s in samples:
    for r in ("R1", "R2"):
        lines = []
        rr = random.Random(f"{s}")  # same tiles/coords for R1 and R2
        for k in range(read_counts[s]):
            t = templates[rr.randrange(len(templates))]
            x, y = rr.randrange(1000, 29000), rr.randrange(1000, 29000)
            seq = mutate(t)[:250] if r == "R1" else mutate(revcomp(t))[:250]
            # some reads are shorter (already adapter-trimmed by the sequencer)
            if rng.random() < 0.12:
                seq = seq[: rng.randrange(120, 249)]
            bad = rng.random() < 0.05
            lines.append(f"@M05412:118:000000000-LBX7K:1:{1101 + k // 900}:{x}:{y} {1 if r=='R1' else 2}:N:0:{int(s[1:])}\n{seq}\n+\n{qual(len(seq), bad)}\n")
        p = os.path.join(OUT, "16s/reads", f"{s}_{r}.fastq.gz")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with gzip.GzipFile(p, "wb", mtime=0) as f:
            f.write("".join(lines).encode())

# checksums: one entry deliberately wrong (simulated corrupted transfer)
md5 = []
for fn in sorted(os.listdir(os.path.join(OUT, "16s/reads"))):
    h = hashlib.md5(open(os.path.join(OUT, "16s/reads", fn), "rb").read()).hexdigest()
    if fn == "S06_R2.fastq.gz":
        h = h[:-6] + "0badc0"
    md5.append(f"{h}  {fn}")
w("16s/reads/checksums.md5", "\n".join(md5) + "\n")

# ---------------------------------------------------------------- ASV table + taxonomy
tax = [
    ("Bacteroidota", "Bacteroidia", "Bacteroidales", "Bacteroidaceae", "Bacteroides"),
    ("Bacteroidota", "Bacteroidia", "Bacteroidales", "Bacteroidaceae", "Phocaeicola"),
    ("Bacteroidota", "Bacteroidia", "Bacteroidales", "Prevotellaceae", "Prevotella"),
    ("Bacteroidota", "Bacteroidia", "Bacteroidales", "Rikenellaceae", "Alistipes"),
    ("Bacteroidota", "Bacteroidia", "Bacteroidales", "Tannerellaceae", "Parabacteroides"),
    ("Bacillota", "Clostridia", "Oscillospirales", "Ruminococcaceae", "Faecalibacterium"),
    ("Bacillota", "Clostridia", "Lachnospirales", "Lachnospiraceae", "Blautia"),
    ("Bacillota", "Clostridia", "Lachnospirales", "Lachnospiraceae", "Roseburia"),
    ("Bacillota", "Clostridia", "Oscillospirales", "Ruminococcaceae", "Subdoligranulum"),
    ("Bacillota", "Bacilli", "Lactobacillales", "Streptococcaceae", "Streptococcus"),
    ("Bacillota", "Bacilli", "Lactobacillales", "Enterococcaceae", "Enterococcus"),
    ("Bacillota", "Negativicutes", "Veillonellales-Selenomonadales", "Veillonellaceae", "Veillonella"),
    ("Pseudomonadota", "Gammaproteobacteria", "Enterobacterales", "Enterobacteriaceae", "Escherichia-Shigella"),
    ("Pseudomonadota", "Gammaproteobacteria", "Enterobacterales", "Enterobacteriaceae", "Klebsiella"),
    ("Actinomycetota", "Actinobacteria", "Bifidobacteriales", "Bifidobacteriaceae", "Bifidobacterium"),
    ("Actinomycetota", "Coriobacteriia", "Coriobacteriales", "Coriobacteriaceae", "Collinsella"),
    ("Verrucomicrobiota", "Verrucomicrobiae", "Verrucomicrobiales", "Akkermansiaceae", "Akkermansia"),
]
asvs = []
# 2-3 ASVs per genus, plus unassigned-genus ASVs and contaminants
for t in tax:
    for _ in range(rng.choice([2, 2, 3])):
        asvs.append(list(t))
asvs.append(["Bacillota", "Clostridia", "Lachnospirales", "Lachnospiraceae", "NA"])
asvs.append(["Bacillota", "Clostridia", "Oscillospirales", "NA", "NA"])
asvs.append(["Bacteroidota", "Bacteroidia", "Bacteroidales", "NA", "NA"])
asvs.append(["Cyanobacteriota", "Cyanobacteriia", "Chloroplast", "NA", "NA"])
asvs.append(["Pseudomonadota", "Alphaproteobacteria", "Rickettsiales", "Mitochondria", "NA"])
asvs.append(["Pseudomonadota", "Alphaproteobacteria", "Rickettsiales", "Mitochondria", "NA"])
rng.shuffle(asvs)
ids = [f"ASV_{i:03d}" for i in range(1, len(asvs) + 1)]

depth = {"S01": 18420, "S02": 15233, "S03": 21007, "S04": 9874, "S05": 24510, "S06": 13762, "S07": 19985, "S08": 11236}
base = np_rng.gamma(0.6, 1.0, len(asvs))
counts = {}
for s in samples:
    p = base.copy()
    for i, a in enumerate(asvs):
        g = a[4]
        if groups[s] == "Treatment":
            if g in ("Escherichia-Shigella", "Klebsiella", "Enterococcus", "Streptococcus"):
                p[i] *= 6
            if g in ("Faecalibacterium", "Roseburia", "Akkermansia", "Bifidobacterium"):
                p[i] *= 0.2
        if a[3] in ("Chloroplast", "Mitochondria") or a[2] == "Chloroplast":
            p[i] *= 0.15
    p = np_rng.dirichlet(p * 8 + 0.01)
    counts[s] = np_rng.multinomial(depth[s], p)

tbl = "ASV_ID\t" + "\t".join(samples) + "\n"
for i, a in enumerate(ids):
    tbl += a + "\t" + "\t".join(str(counts[s][i]) for s in samples) + "\n"
w("16s/asv_table.tsv", tbl)
tx = "ASV_ID\tKingdom\tPhylum\tClass\tOrder\tFamily\tGenus\tConfidence\n"
for i, a in enumerate(ids):
    conf = round(rng.uniform(0.71, 1.0), 3)
    tx += f"{a}\tBacteria\t" + "\t".join(asvs[i]) + f"\t{conf}\n"
w("16s/taxonomy.tsv", tx)

# ---------------------------------------------------------------- Kraken2 reports (shotgun)
# simplified tree: D -> P -> G -> S (real reports also contain C/O/F levels)
tree = {
    "Bacteroidota": (976, {"Bacteroides": (816, {"Bacteroides fragilis": 817, "Bacteroides uniformis": 820}),
                           "Phocaeicola": (909656, {"Phocaeicola vulgatus": 821}),
                           "Segatella": (2974251, {"Segatella copri": 165179})}),
    "Bacillota": (1239, {"Faecalibacterium": (216851, {"Faecalibacterium prausnitzii": 853}),
                         "Roseburia": (841, {"Roseburia intestinalis": 166486}),
                         "Enterococcus": (1350, {"Enterococcus faecalis": 1351})}),
    "Pseudomonadota": (1224, {"Escherichia": (561, {"Escherichia coli": 562}),
                              "Klebsiella": (570, {"Klebsiella pneumoniae": 573})}),
    "Actinomycetota": (201174, {"Bifidobacterium": (1678, {"Bifidobacterium longum": 216816, "Bifidobacterium adolescentis": 1680})}),
    "Verrucomicrobiota": (74201, {"Akkermansia": (239934, {"Akkermansia muciniphila": 239935})}),
}
mg = {"M01": dict(total=1_250_000, uncl=0.31, host=0.021, boost={}),
      "M02": dict(total=980_000, uncl=0.27, host=0.184, boost={"Escherichia coli": 8, "Klebsiella pneumoniae": 5}),
      "M03": dict(total=1_540_000, uncl=0.35, host=0.008, boost={"Segatella copri": 9}),
      "M04": dict(total=1_105_000, uncl=0.29, host=0.046, boost={"Akkermansia muciniphila": 7, "Bifidobacterium longum": 3})}

def kreport(name, cfg):
    r = random.Random(name)
    total = cfg["total"]
    uncl = int(total * cfg["uncl"])
    classified = total - uncl
    host = int(total * cfg["host"])
    bact_total = classified - host - int(classified * 0.004)  # small 'root/cellular organisms' direct
    # species weights
    sp = []
    for ph, (ptid, gens) in tree.items():
        for g, (gtid, sps) in gens.items():
            for s_, stid in sps.items():
                wgt = r.uniform(0.5, 3) * cfg["boost"].get(s_, 1)
                sp.append((ph, g, s_, wgt))
    tw = sum(x[3] for x in sp)
    # allocate: 55% of bacterial reads assigned to species, rest at genus/phylum/domain level
    sp_reads = {x[2]: int(bact_total * 0.62 * x[3] / tw) for x in sp}
    rows = []
    def line(clade, direct, rank, tid, nm, depth):
        rows.append((clade, direct, rank, tid, "  " * depth + nm))
    root_direct = classified - host - bact_total
    # compute clades
    gen_direct, ph_direct = {}, {}
    ph_clade = {}
    gen_clade = {}
    for ph, (ptid, gens) in tree.items():
        pc = 0
        for g, (gtid, sps) in gens.items():
            sc = sum(sp_reads[s_] for s_ in sps)
            gd = int(sc * r.uniform(0.15, 0.35))
            gen_direct[g] = gd
            gen_clade[g] = sc + gd
            pc += sc + gd
        pd_ = int(pc * r.uniform(0.05, 0.12))
        ph_direct[ph] = pd_
        ph_clade[ph] = pc + pd_
    bact_direct = bact_total - sum(ph_clade.values())
    euk = host
    line(uncl, uncl, "U", 0, "unclassified", 0)
    line(classified, root_direct, "R", 1, "root", 0)
    line(classified - root_direct, 0, "R1", 131567, "cellular organisms", 1)
    line(bact_total, bact_direct, "D", 2, "Bacteria", 2)
    for ph, (ptid, gens) in sorted(tree.items(), key=lambda x: -ph_clade[x[0]]):
        line(ph_clade[ph], ph_direct[ph], "P", ptid, ph, 3)
        for g, (gtid, sps) in sorted(gens.items(), key=lambda x: -gen_clade[x[0]]):
            line(gen_clade[g], gen_direct[g], "G", gtid, g, 4)
            for s_, stid in sorted(sps.items(), key=lambda x: -sp_reads[x[0]]):
                line(sp_reads[s_], sp_reads[s_], "S", stid, s_, 5)
    line(euk, 0, "D", 2759, "Eukaryota", 2)
    line(euk, 0, "P", 7711, "Chordata", 3)
    line(euk, 0, "G", 9605, "Homo", 4)
    line(euk, euk, "S", 9606, "Homo sapiens", 5)
    out = ""
    for clade, direct, rank, tid, nm in rows:
        out += f"{100*clade/total:6.2f}\t{clade}\t{direct}\t{rank}\t{tid}\t{nm}\n"
    return out

for m, cfg in mg.items():
    w(f"shotgun/kraken2/{m}.kreport", kreport(m, cfg))
w("shotgun/samples.tsv", "sample_id\tgroup\tsequencer\n" + "".join(
    f"{m}\t{g}\tNovaSeq6000\n" for m, g in zip(mg, ["Control", "Treatment", "Control", "Treatment"])))

# ---------------------------------------------------------------- HPC files
order = ["S05", "S02", "S08", "S01", "S07", "S03", "S06", "S04"]
w("hpc/samples.txt", "\n".join(order) + "\n")
w("hpc/squeue_snapshot.txt", """             JOBID PARTITION     NAME     USER ST       TIME  NODES NODELIST(REASON)
           4821950     orfoz   ampliq     ayse PD       0:00      1 (Priority)
           4821951     orfoz   ampliq     ayse PD       0:00      1 (Priority)
           4821937     orfoz  kraken2     ayse  R    2:14:51      1 orfoz042
           4821944     orfoz  metaphl    mehmet  R      47:03      1 orfoz117
           4821946     debug   testjob   mehmet  R       3:12      1 orfoz003
           4821952     orfoz   megahit     ayse PD       0:00      1 (Resources)
           4821953     orfoz  humann3    zeynep PD       0:00      1 (QOSMaxCpuPerUserLimit)
           4821940     orfoz   fastp_1   zeynep  R    1:02:44      1 orfoz201
           4821941     orfoz   fastp_2   zeynep  R    1:02:40      1 orfoz202
           4821955     hamsi   nfcore     ayse PD       0:00      1 (Priority)
           4821956  barbun-cuda  gtdbtk   mehmet PD       0:00      1 (Resources)
""")
w("hpc/slurm-4821937.out", """==== job 4821937 started on orfoz042 at Tue Dec  1 09:12:04 +03 2026 ====
Loading kraken2 database from /arf/scratch/ayse/db/k2_standard ...
Loading database information... done.
1250000 sequences (187.50 Mbp) processed in 41.233s (1819.0 Kseq/m, 272.83 Mbp/m).
  862500 sequences classified (69.00%)
  387500 sequences unclassified (31.00%)
[M01] kraken2 finished OK
Loading kraken2 database from /arf/scratch/ayse/db/k2_standard ...
Loading database information... done.
980000 sequences (147.00 Mbp) processed in 33.871s (1736.0 Kseq/m, 260.39 Mbp/m).
  715400 sequences classified (73.00%)
  264600 sequences unclassified (27.00%)
[M02] kraken2 finished OK
Loading kraken2 database from /arf/scratch/ayse/db/k2_standard ...
slurmstepd: error: Detected 1 oom_kill event in StepId=4821937.batch. Some of the step tasks have been OOM Killed.
srun: error: orfoz042: task 0: Out Of Memory
==== job 4821937 ended at Tue Dec  1 11:27:55 +03 2026 (exit code 137) ====
""")

w("hpc/module_avail.txt", """apps/bowtie2/2.4.5
apps/bowtie2/2.5.4
apps/fastqc/0.12.1
apps/gromacs/2024.1-oneapi2024
apps/kraken2/2.1.3
apps/python/3.11
apps/samtools/1.17
apps/samtools/1.21
apps/samtools/1.9
apptainer/1.3.4
comp/gcc/12.2.0
lib/openmpi/4.1.5
""")


# ---------------------------------------------------------------- QC tables (MultiQC general FastQC table)
QC_COLS = ["Sample", "Filename", "File type", "Encoding", "Total Sequences", "Sequences flagged as poor quality",
           "Sequence length", "%GC", "total_deduplicated_percentage", "avg_sequence_length",
           "basic_statistics", "per_base_sequence_quality", "per_tile_sequence_quality", "per_sequence_quality_scores",
           "per_base_sequence_content", "per_sequence_gc_content", "per_base_n_content", "sequence_length_distribution",
           "sequence_duplication_levels", "overrepresented_sequences", "adapter_content"]
def qc_row(sample, fname, n, length, gc, dedup, st):
    keys = QC_COLS[10:]
    return [sample, fname, "Conventional base calls", "Sanger / Illumina 1.9", str(n), "0", length, str(gc),
            f"{dedup:.2f}", length.split("-")[-1]] + [st.get(k, "pass") for k in keys]

qrng = random.Random(7)
amp = {"P01": 48213, "P02": 61877, "P03": 39504, "P04": 72190, "P05": 55031, "P06": 44768,
       "P07": 3214, "P08": 58902, "P09": 50377, "P10": 46655, "NEG1": 1045, "PCRNEG": 212}
rows = []
for smp, n in amp.items():
    for r in ("R1", "R2"):
        st = {"per_base_sequence_content": "fail", "sequence_duplication_levels": "fail",
              "overrepresented_sequences": "fail", "per_sequence_gc_content": qrng.choice(["warn", "fail"])}
        if r == "R2":
            st["per_base_sequence_quality"] = "warn" if smp not in ("P04",) else "fail"
        nn = n
        if smp == "P09" and r == "R2":
            nn = 31840                       # truncated / incomplete R2 file
        length = "35-301"
        if smp in ("NEG1", "PCRNEG"):
            st["adapter_content"] = "fail"   # primer/adapter dimers: very short inserts
            st["per_sequence_gc_content"] = "fail"
            dedup = qrng.uniform(1.5, 4.0)
        else:
            dedup = qrng.uniform(3.0, 9.0)
        gc = qrng.randint(52, 55) if smp not in ("NEG1", "PCRNEG") else qrng.randint(47, 50)
        rows.append(qc_row(f"{smp}_{r}", f"{smp}_S{list(amp).index(smp)+1}_L001_{r}_001.fastq.gz", nn, length, gc, dedup, st))
w("qc/16s_multiqc_fastqc.txt", "\t".join(QC_COLS) + "\n" + "".join("\t".join(x) + "\n" for x in rows))

shot = {"M01": (1250000, 46), "M02": (980000, 43), "M03": (1540000, 47), "M04": (1105000, 45)}
rows = []
for smp, (n, gc) in shot.items():
    for r in ("R1", "R2"):
        st = {"per_base_sequence_content": "warn", "sequence_duplication_levels": "warn" if smp != "M03" else "pass",
              "adapter_content": "warn" if smp == "M04" else "pass"}
        if smp == "M02":
            st["per_sequence_gc_content"] = "fail"   # second peak around 41 % (human DNA)
        if r == "R2":
            st["per_base_sequence_quality"] = "warn" if smp == "M04" else "pass"
        rows.append(qc_row(f"{smp}_{r}", f"{smp}_{r}.fastq.gz", n, "151", gc + (0 if r == "R1" else qrng.choice([0, 1])),
                           qrng.uniform(78, 92), st))
w("qc/shotgun_multiqc_fastqc.txt", "\t".join(QC_COLS) + "\n" + "".join("\t".join(x) + "\n" for x in rows))


# ---------------------------------------------------------------- public-archive style files (SRA/ENA)
srng = random.Random(11)
def sra_gz(path, text):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with gzip.GzipFile(p, "wb", mtime=0) as f:
        f.write(text.encode())
def rseq(n):
    return "".join(srng.choice("ACGT") for _ in range(n))
def rqual(n):
    return "".join("F" if srng.random() > 0.12 else srng.choice(",:") for _ in range(n))
# 1) R1 and R2 glued together into one 500 bp "spot" (old fastq-dump without --split-*)
out = []
for i in range(1, 301):
    out.append(f"@SRR0000001.{i} {i} length=500\n{rseq(500)}\n+SRR0000001.{i} {i} length=500\n{rqual(250) + rqual(250)}\n")
sra_gz("public/SRR0000001.fastq.gz", "".join(out))
# 2) interleaved mates in one file, SRA Lite qualities (? = Q30 pass, $ = Q3 reject)
out = []
for i in range(1, 301):
    q = "?" if srng.random() > 0.06 else "$"
    for m in (1, 2):
        out.append(f"@SRR0000002.{i} {i} length=250\n{rseq(250)}\n+SRR0000002.{i} {i} length=250\n{q * 250}\n")
sra_gz("public/SRR0000002.fastq.gz", "".join(out))
w("public/runinfo.tsv", "run_accession\tsample_alias\tlibrary_layout\tread_count\tbase_count\n"
  "SRR0000001\tstool_A\tPAIRED\t300\t150000\n"
  "SRR0000002\tstool_B\tPAIRED\t300\t150000\n")

# ---------------------------------------------------------------- first-step file
w("README_FIRST.txt", """Hoş geldin! / Welcome!

Bu klasör Arıkan Lab starter pack alıştırma verisidir. Tüm veriler SENTETİKTİR.
This folder holds the Arıkan Lab starter pack exercise data. All data are SYNTHETIC.

Gizli kelime / secret word:  microbiome-ready
""")
print("done")
