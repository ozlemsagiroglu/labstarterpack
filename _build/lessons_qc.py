# -*- coding: utf-8 -*-
"""Ham veri ve kalite kontrolü kursu: FASTQ, FastQC, MultiQC."""
from helpers import T, P, UL, OL, CODE, TBL, NOTE, MINIS, H4, LESSON, EX, esc


def TBL3(head_tr, head_en, rows):
    """rows: [(c1_tr, c1_en, c2_tr, c2_en, c3_tr, c3_en)]"""
    def one(head, idx):
        h = "".join(f"<th>{x}</th>" for x in head)
        b = "".join("<tr>" + "".join(f"<td>{r[i]}</td>" for i in idx) + "</tr>" for r in rows)
        return f"<table class='t3'><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"
    return (f'<div class="tbl tr">{one(head_tr, (0, 2, 4))}</div>'
            f'<div class="tbl en">{one(head_en, (1, 3, 5))}</div>')


def L(tr, en):
    return f'<tspan class="tr">{tr}</tspan><tspan class="en">{en}</tspan>'


# ----------------------------------------------------------------- figures
def _qual_fig():
    W, H, x0, y0, pw, ph = 560, 250, 46, 14, 490, 190
    X = lambda p: x0 + pw * p / 300
    Y = lambda q: y0 + ph * (1 - q / 40)
    bands = (f'<rect x="{x0}" y="{Y(40)}" width="{pw}" height="{Y(28)-Y(40)}" fill="#1f8a5b" opacity=".13"/>'
             f'<rect x="{x0}" y="{Y(28)}" width="{pw}" height="{Y(20)-Y(28)}" fill="#e8813a" opacity=".16"/>'
             f'<rect x="{x0}" y="{Y(20)}" width="{pw}" height="{Y(0)-Y(20)}" fill="#c2410c" opacity=".22"/>')
    def curve(f):
        return " ".join(f"{X(p):.1f},{Y(f(p)):.1f}" for p in range(1, 301, 5))
    r1 = lambda p: 37 - (max(0, p - 200) / 100) ** 2 * 5
    r2 = lambda p: 36 - (max(0, p - 120) / 180) ** 1.6 * 17
    ticks = "".join(f'<line x1="{X(p)}" y1="{Y(0)}" x2="{X(p)}" y2="{Y(0)+4}" stroke="var(--dim)"/>'
                    f'<text x="{X(p)}" y="{Y(0)+16}" text-anchor="middle">{p}</text>' for p in (1, 50, 100, 150, 200, 250, 300))
    yt = "".join(f'<text x="{x0-8}" y="{Y(q)+4}" text-anchor="end">{q}</text>' for q in (0, 10, 20, 30, 40))
    return f'''<figure class="fig"><svg viewBox="0 0 {W} {H-6}" role="img" style="font:11px var(--sans);fill:var(--dim)">
{bands}{ticks}{yt}
<polyline points="{curve(r1)}" fill="none" stroke="var(--fig-a)" stroke-width="2.5"/>
<polyline points="{curve(r2)}" fill="none" stroke="var(--orange)" stroke-width="2.5"/>
<text x="{X(60)}" y="{Y(37)-8}" style="fill:var(--fig-a);font-weight:600">R1</text>
<text x="{X(268)}" y="{Y(r2(268))+20}" style="fill:var(--orange);font-weight:600">R2</text>
<text x="{x0+pw/2}" y="{Y(0)+34}" text-anchor="middle">{L("Okumadaki konum (baz)", "Position in read (bp)")}</text>
<text x="12" y="{y0+ph/2}" transform="rotate(-90 12 {y0+ph/2})" text-anchor="middle">{L("Ortanca kalite (Q)", "Median quality (Q)")}</text>
</svg><figcaption>{T("Bir MiSeq 2×300 koşusunda tipik görünüm (çizim, gerçek veri değil). Kalite her iki okumada da sona doğru düşer; R2 daha erken düşer. Yeşil, turuncu ve kırmızı bantlar FastQC'nin kullandığı Q28 ve Q20 sınırlarıdır.", "Typical look of a MiSeq 2×300 run (a sketch, not real data). Quality falls toward the end of both reads; R2 falls earlier. The green, orange and red bands are the Q28 and Q20 limits FastQC uses.")}</figcaption></figure>'''


def _content_fig():
    W, H = 560, 200
    pw, ph = 240, 140

    def panel(ox, title, amplicon):
        X = lambda p: ox + pw * p / 60
        Y = lambda v: 24 + ph * (1 - v / 100)
        import random
        r = random.Random(3 if amplicon else 5)
        cols = ["#2b6cb0", "#e8813a", "#1f8a5b", "#c2410c"]
        lines = []
        if amplicon:
            fixed = "GTGCCAGCMGCCGCGGTAA"   # 515F primer
            data = {b: [] for b in "ACGT"}
            for p in range(60):
                if p < len(fixed) and fixed[p] in "ACGT":
                    for b in "ACGT":
                        data[b].append(97 if b == fixed[p] else 1)
                else:
                    tpl = [r.choice("ACGT") for _ in range(5)]
                    wts = (40, 25, 15, 12, 8)
                    for b in "ACGT":
                        data[b].append(sum(wv for t, wv in zip(tpl, wts) if t == b))
        else:
            data = {b: [] for b in "ACGT"}
            for p in range(60):
                amp = 9 if p < 10 else 1.2
                v = [25 + r.uniform(-amp, amp) for _ in range(4)]
                s = sum(v)
                for b, x in zip("ACGT", v):
                    data[b].append(100 * x / s)
        for (b, ys), c in zip(data.items(), cols):
            pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(ys))
            lines.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="1.6"/>')
        axis = (f'<line x1="{ox}" y1="{Y(0)}" x2="{ox+pw}" y2="{Y(0)}" stroke="var(--line-2)"/>'
                f'<line x1="{ox}" y1="{Y(0)}" x2="{ox}" y2="{Y(100)}" stroke="var(--line-2)"/>'
                f'<text x="{ox-6}" y="{Y(100)+4}" text-anchor="end">100%</text><text x="{ox-6}" y="{Y(0)+4}" text-anchor="end">0</text>'
                f'<text x="{ox+pw/2}" y="14" text-anchor="middle" style="font-weight:600;fill:var(--text)">{title}</text>')
        return axis + "".join(lines)
    legend = "".join(f'<rect x="{180+i*55}" y="{H-12}" width="10" height="10" fill="{c}"/><text x="{194+i*55}" y="{H-3}">{b}</text>'
                     for i, (b, c) in enumerate(zip("ACGT", ["#2b6cb0", "#e8813a", "#1f8a5b", "#c2410c"])))
    return f'''<figure class="fig"><svg viewBox="0 0 {W} {H}" role="img" style="font:11px var(--sans);fill:var(--dim)">
{panel(40, L("16S amplikon", "16S amplicon"), True)}{panel(310, "Shotgun", False)}{legend}
<text x="{40+pw/2}" y="{24+ph+16}" text-anchor="middle">{L("ilk 60 baz", "first 60 bases")}</text><text x="{310+pw/2}" y="{24+ph+16}" text-anchor="middle">{L("ilk 60 baz", "first 60 bases")}</text>
</svg><figcaption>{T("<em>Per base sequence content</em> grafiğinin iki veri türündeki görünümü (çizim). Amplikonda bütün okumalar aynı primerle başladığı için her konumda tek bir baz baskındır; FastQC bunu FAIL olarak işaretler ama beklenen budur. Shotgun'da ilk 10 bazdaki dalgalanma kütüphane hazırlığından gelir ve normaldir; sonrasında dört çizgi düz ve birbirine yakın olmalıdır.", "How the <em>Per base sequence content</em> plot looks for the two data types (a sketch). In amplicon data every read starts with the same primer, so one base dominates each position; FastQC flags this as FAIL, but it's expected. In shotgun data the wobble over the first 10 bases comes from library preparation and is normal; after that the four lines should be flat and close together.")}</figcaption></figure>'''


# ----------------------------------------------------------------- lessons
QC_FASTQ = LESSON("qc-fastq", "FASTQ dosyasını yakından tanımak", "Getting to know the FASTQ file",
    P("Sekanslama merkezinden gelen ham veri FASTQ dosyalarıdır. Terminal temelleri kursunda her okumanın dört satır olduğunu gördün; burada bu satırların taşıdığı bilgiye ve dosyaların birbirleriyle ilişkisine bakacağız.",
      "The raw data you get from a sequencing facility are FASTQ files. In Terminal basics you saw that each read is four lines; here we look at the information those lines carry and how the files relate to one another.") +
    CODE("cd ~/projects/starterpack-data\nzcat data/16s/reads/S01_R1.fastq.gz | head -4") +
    H4("Başlık satırı", "The header line") +
    P("Alıştırma verisindeki ilk okumanın başlığı: <code>@M05412:118:000000000-LBX7K:1:1101:16992:8623 1:N:0:1</code>. Illumina cihazları bu satırı hep aynı düzende yazar:",
      "The header of the first read in the exercise data: <code>@M05412:118:000000000-LBX7K:1:1101:16992:8623 1:N:0:1</code>. Illumina instruments always write this line in the same layout:") +
    TBL(["Parça", "Anlamı"], ["Part", "Meaning"], [
        ("M05412", "Cihaz kimliği (M ile başlıyorsa MiSeq)", "Instrument ID (starting with M means MiSeq)"),
        ("118", "Koşu numarası", "Run number"),
        ("000000000-LBX7K", "Flow cell kimliği", "Flow cell ID"),
        ("1", "Lane (şerit)", "Lane"),
        ("1101", "Tile: flow cell üzerindeki küçük bölge", "Tile: a small region of the flow cell"),
        ("16992:8623", "Kümenin tile içindeki x:y konumu", "x:y position of the cluster within the tile"),
        ("1", "Okuma: 1 = R1 (ileri), 2 = R2 (geri)", "Read: 1 = R1 (forward), 2 = R2 (reverse)"),
        ("N", "Cihazın filtresinden geçti mi: N geçti, Y elendi", "Did it pass the instrument's filter: N passed, Y failed"),
        ("0", "Kontrol bitleri; genelde 0", "Control bits; usually 0"),
        ("1", "İndeks: örnek numarası ya da indeks dizisi (ör. <code>ACGTACGT+TTGCAGGA</code>)", "Index: a sample number or the index sequence (e.g. <code>ACGTACGT+TTGCAGGA</code>)")]) +
    H4("R1 ve R2 eşleşmeli", "R1 and R2 must match") +
    P("Eşli okumalarda R1 ve R2 dosyalarındaki okumalar <strong>aynı sırada ve aynı sayıdadır</strong>: R1'deki 100. okumanın eşi R2'deki 100. okumadır. Başlıkları da yalnızca okuma numarasında (1 ya da 2) farklıdır. Araçlar bu sıraya güvenir; dosyalardan biri yarım inmiş ya da bozulmuşsa eşleşme kayar ve analiz ya hata verir ya da sessizce yanlış sonuç üretir. Bu yüzden indirdikten sonra iki şeyi kontrol et: md5 toplamları ve okuma sayıları.",
      "In paired data the reads in the R1 and R2 files come <strong>in the same order and in the same number</strong>: the mate of read 100 in R1 is read 100 in R2. Their headers differ only in the read number (1 or 2). Tools rely on this order; if one file downloaded only partly or got corrupted, the pairing shifts and the analysis either fails or silently gives wrong results. So after downloading, check two things: the md5 checksums and the read counts.") +
    CODE("zcat data/16s/reads/S01_R1.fastq.gz | head -1\nzcat data/16s/reads/S01_R2.fastq.gz | head -1     # aynı başlık, yalnızca 1 yerine 2\necho $(( $(zcat data/16s/reads/S01_R1.fastq.gz | wc -l) / 4 ))\necho $(( $(zcat data/16s/reads/S01_R2.fastq.gz | wc -l) / 4 ))   # iki sayı aynı olmalı",
         "zcat data/16s/reads/S01_R1.fastq.gz | head -1\nzcat data/16s/reads/S01_R2.fastq.gz | head -1     # same header, only 2 instead of 1\necho $(( $(zcat data/16s/reads/S01_R1.fastq.gz | wc -l) / 4 ))\necho $(( $(zcat data/16s/reads/S01_R2.fastq.gz | wc -l) / 4 ))   # the two numbers must match") +
    H4("Kalite karakterleri", "Quality characters") +
    P("Dördüncü satırdaki her karakter bir sayıyı temsil eder: karakterin ASCII kodundan 33 çıkarınca Phred skoru (Q) bulunur. Q = 30, bazın yanlış olma olasılığının binde bir olduğu anlamına gelir. Yeni Illumina cihazları kaliteyi birkaç sabit değere yuvarlar (<em>binning</em>); bu yüzden alıştırma verisinde yalnızca dört karakter görürsün. Bir okumanın baştan sona <code>F</code> olması şüpheli değil, normaldir.",
      "Each character on line four stands for a number: subtract 33 from the character's ASCII code to get the Phred score (Q). Q = 30 means a one-in-a-thousand chance that the base is wrong. Newer Illumina instruments round qualities to a few fixed values (<em>binning</em>), which is why the exercise data contain only four characters. A read that is <code>F</code> from end to end isn't suspicious; it's normal.") +
    TBL(["Karakter", "Q ve hata olasılığı"], ["Character", "Q and error probability"], [
        ("F", "Q37: yaklaşık 5000'de 1", "Q37: about 1 in 5,000"),
        (":", "Q25: yaklaşık 300'de 1", "Q25: about 1 in 300"),
        (",", "Q11: yaklaşık 13'te 1", "Q11: about 1 in 13"),
        ("#", "Q2: bu baz neredeyse bilgi taşımaz", "Q2: this base carries almost no information")]) +
    CODE("printf '%d\\n' \"'F\"        # F'nin ASCII kodu: 70, yani Q = 70 - 33 = 37\nzcat data/16s/reads/S01_R1.fastq.gz | awk 'NR % 4 == 0' | fold -w1 | sort | uniq -c   # dosyada hangi kalite karakterinden kaç tane var",
         "printf '%d\\n' \"'F\"        # ASCII code of F: 70, so Q = 70 - 33 = 37\nzcat data/16s/reads/S01_R1.fastq.gz | awk 'NR % 4 == 0' | fold -w1 | sort | uniq -c   # how many of each quality character the file has") +
    P("<code>fold -w1</code> satırı tek karakterlik parçalara böler; geri kalanını Metin işleme kursundan tanıyorsun.", "<code>fold -w1</code> splits each line into one-character pieces; you know the rest from the Text processing course.") +
    H4("Dosya adları ve eksik bilgiler", "File names and what's missing") +
    P("Illumina'nın standart adı <code>P01_S1_L001_R1_001.fastq.gz</code> şöyle okunur: örnek adı, örnek tablosundaki sıra (S1), lane (L001), okuma (R1) ve parça numarası (001). <code>I1</code>/<code>I2</code> dosyaları indeks okumalarıdır. <code>Undetermined</code> adlı dosya, indeksi hiçbir örnekle eşleşmeyen okumaları içerir; birkaç yüzde normaldir, çok büyükse örnek tablosunda bir hata olabilir ve sekanslama merkezine sorulmalıdır.",
      "Illumina's standard name <code>P01_S1_L001_R1_001.fastq.gz</code> reads as: sample name, position in the sample sheet (S1), lane (L001), read (R1) and chunk number (001). <code>I1</code>/<code>I2</code> files are the index reads. A file called <code>Undetermined</code> holds reads whose index matched no sample; a few percent is normal, a large share may mean an error in the sample sheet and is worth asking the facility about.") +
    NOTE("FASTQ dosyası hangi primerin kullanıldığını, okumaların kesilip kesilmediğini ya da örneğin hangi gruba ait olduğunu söylemez. Sekanslama merkezinin raporunu, örnek tablosunu ve md5 dosyasını verinin yanında sakla.",
         "A FASTQ file doesn't tell you which primers were used, whether reads were already trimmed, or which group a sample belongs to. Keep the facility's report, the sample sheet and the md5 file next to the data.", "📁"))

QC_RUN = LESSON("qc-run", "FastQC ve MultiQC'yi çalıştırmak", "Running FastQC and MultiQC",
    P("<strong>FastQC</strong> her FASTQ dosyası için bir kalite raporu üretir. <strong>MultiQC</strong> bu raporları (ve fastp, cutadapt, Kraken2 gibi birçok aracın çıktısını) toplayıp bütün örnekleri yan yana gösteren tek bir sayfa yapar. İkisi de conda ile kurulur:",
      "<strong>FastQC</strong> makes a quality report for each FASTQ file. <strong>MultiQC</strong> collects those reports (and the output of many other tools such as fastp, cutadapt and Kraken2) into a single page that shows all samples side by side. Both install with conda:") +
    CODE("conda create -n qc -c conda-forge -c bioconda fastqc multiqc -y\nconda activate qc\ncd ~/projects/starterpack-data\nmkdir -p qc_raw\nfastqc -t 2 -o qc_raw data/16s/reads/*.fastq.gz    # -t: aynı anda 2 dosya\nmultiqc qc_raw -o qc_raw                           # qc_raw içindeki raporları topla\nls qc_raw",
         "conda create -n qc -c conda-forge -c bioconda fastqc multiqc -y\nconda activate qc\ncd ~/projects/starterpack-data\nmkdir -p qc_raw\nfastqc -t 2 -o qc_raw data/16s/reads/*.fastq.gz    # -t: 2 files at a time\nmultiqc qc_raw -o qc_raw                           # collect the reports in qc_raw\nls qc_raw") +
    TBL(["Çıktı", "Ne işe yarar"], ["Output", "What it's for"], [
        ("S01_R1_fastqc.html", "Tek dosyanın raporu; tarayıcıda açılır", "The report for one file; opens in a browser"),
        ("S01_R1_fastqc.zip", "Aynı raporun ham sayıları; MultiQC bunları okur", "The raw numbers behind the report; MultiQC reads these"),
        ("multiqc_report.html", "Bütün örneklerin birlikte gösterildiği rapor", "The report showing all samples together"),
        ("multiqc_data/", "Rapordaki tabloların düz metin hâli. <code>multiqc_fastqc.txt</code> her dosyanın modül sonuçlarını içerir; alıştırmalarda bunun bir örneğini kullanacağız", "Plain-text versions of the report's tables. <code>multiqc_fastqc.txt</code> holds each file's module results; the exercises use an example of it")]) +
    P("HTML raporu açmak için: WSL'de <code>explorer.exe qc_raw</code> klasörü Windows'ta açar, macOS'ta <code>open qc_raw/multiqc_report.html</code>, Linux'ta <code>xdg-open qc_raw/multiqc_report.html</code>. Raporu bir kümede ürettiysen dosyayı <code>rsync</code> ile kendi bilgisayarına çek ya da Open OnDemand'ın dosya tarayıcısından indir.",
      "To open an HTML report: in WSL <code>explorer.exe qc_raw</code> opens the folder in Windows, on macOS <code>open qc_raw/multiqc_report.html</code>, on Linux <code>xdg-open qc_raw/multiqc_report.html</code>. If you made the report on a cluster, pull the file to your computer with <code>rsync</code> or download it from the Open OnDemand file browser.") +
    NOTE("Alıştırma okumaları rastgele üretilmiş diziler olduğu için bu raporlar gerçek bir 16S raporuna benzemez. Raporu okumayı aşağıdaki şekiller ve <code>data/qc/</code> klasöründeki örnek tablolarla öğreneceğiz.",
         "Because the exercise reads are randomly generated sequences, these reports won't look like a real 16S report. You'll learn to read reports from the figures below and the example tables in <code>data/qc/</code>.", "🧪"))

QC_MODULES = LESSON("qc-modules", "FastQC raporunu okumak: neyin normal olduğu veri türüne bağlı", "Reading a FastQC report: what's normal depends on the data type",
    P("FastQC her modül için yeşil (PASS), turuncu (WARN) ya da kırmızı (FAIL) bir işaret koyar. Bu sınırlar, bir genomdan rastgele parçalanmış DNA için belirlenmiştir. Amplikon verisi bu varsayıma hiç uymaz, mikrobiyal topluluktan gelen shotgun verisi de tam uymaz. FastQC'nin kendi belgeleri de bir FAIL'in mutlaka sorun demek olmadığını söyler. Bu yüzden işaretlerin rengine değil, grafiğin neden öyle göründüğüne bakılır.",
      "FastQC gives each module a green (PASS), orange (WARN) or red (FAIL) mark. Those limits were set for DNA randomly fragmented from one genome. Amplicon data don't fit this assumption at all, and shotgun data from a microbial community don't fit it fully either. FastQC's own documentation says a FAIL doesn't necessarily mean a problem. So you look at why a plot looks the way it does, not at the colour of the mark.") +
    _qual_fig() +
    _content_fig() +
    TBL3(["Modül", "16S amplikon", "Shotgun"], ["Module", "16S amplicon", "Shotgun"], [
        ("Basic Statistics", "Basic Statistics",
         "Okuma sayısı, okuma uzunluğu, %GC. R1 ve R2'deki okuma sayısı aynı olmalı.", "Read count, read length, %GC. R1 and R2 must have the same read count.",
         "Aynısı.", "Same."),
        ("Per base sequence quality", "Per base sequence quality",
         "Kalitenin okumanın sonuna doğru düşmesi normaldir; R2'nin daha erken düşmesi de. Önemli olan nerede düştüğü: DADA2'de okumaları nereden keseceğine (truncLen) buna bakarak karar verirsin. Kesimden sonra R1 ve R2'nin hâlâ örtüşmesi gerekir.", "Quality falling toward the end of the read is normal, and so is R2 falling earlier. What matters is where it falls: it's how you decide where to cut reads in DADA2 (truncLen). After cutting, R1 and R2 must still overlap.",
         "Aynı düşüş normaldir; kalite kesimi (fastp, Trimmomatic) sonu temizler. Bütün okuma boyunca düşük kalite ya da tek bir koşudaki bütün örneklerde ani düşüş sekanslama sorunudur.", "The same drop is normal; quality trimming (fastp, Trimmomatic) cleans the ends. Low quality along the whole read, or a sudden drop in all samples of one run, is a sequencing problem."),
        ("Per tile sequence quality", "Per tile sequence quality",
         "Flow cell'in bazı bölgelerinde (hava kabarcığı vb.) kalite düşebilir. Sen bir şey yapamazsın; ağır bir durumsa sekanslama merkezine bildir.", "Quality can drop in some regions of the flow cell (air bubbles etc.). You can't fix it; report it to the facility if it's severe.",
         "Aynısı.", "Same."),
        ("Per sequence quality scores", "Per sequence quality scores",
         "Okumaların çoğu yüksek ortalama kalitede toplanmalı. İkinci bir düşük tepe, kötü okumalardan oluşan bir grup olduğunu gösterir.", "Most reads should pile up at high mean quality. A second, low peak means a group of bad reads.",
         "Aynısı.", "Same."),
        ("Per base sequence content", "Per base sequence content",
         "<strong>FAIL normaldir.</strong> Bütün okumalar aynı primerle başladığı için her konumda tek bir baz baskındır (yukarıdaki şekil).", "<strong>FAIL is normal.</strong> All reads start with the same primer, so one base dominates each position (figure above).",
         "İlk ~10 bazdaki dalgalanma kütüphane hazırlığından gelir, normaldir. Sonrasında çizgiler düz olmalıdır.", "The wobble over the first ~10 bases comes from library prep and is normal. After that the lines should be flat."),
        ("Per sequence GC content", "Per sequence GC content",
         "Sivri ve birkaç tepeli bir dağılım normaldir: az sayıda farklı dizi var ve her birinin GC oranı sabit.", "A spiky distribution with several peaks is normal: there are few distinct sequences, each with a fixed GC content.",
         "Topluluk karışık olduğu için geniş ya da çok tepeli olabilir. %40 civarında ayrı bir tepe insan (host) DNA'sına işaret edebilir. Tek bir örnekte dar ve sivri bir tepe kontaminasyon ya da adaptör dimeri olabilir.", "Can be broad or multi-peaked because the community is mixed. A separate peak around 40% can point to human (host) DNA. A narrow spike in a single sample can be contamination or adapter dimers."),
        ("Per base N content", "Per base N content",
         "Sıfıra yakın olmalı. Belirli bir konumda ani yükselme, o döngüde cihazın baz okuyamadığını gösterir.", "Should be close to zero. A spike at one position means the instrument couldn't call bases in that cycle.",
         "Aynısı.", "Same."),
        ("Sequence length distribution", "Sequence length distribution",
         "Ham okumalar genelde aynı uzunluktadır. Kesimden sonra uzunlukların değişmesi ve WARN normaldir.", "Raw reads usually have one length. After trimming, varied lengths and a WARN are normal.",
         "Aynısı.", "Same."),
        ("Sequence duplication levels", "Sequence duplication levels",
         "<strong>Çok yüksek tekrar (FAIL) normaldir:</strong> aynı bakteriden gelen amplikonlar birebir aynıdır.", "<strong>Very high duplication (FAIL) is normal:</strong> amplicons from the same bacterium are identical.",
         "Bol türler yüzünden bir miktar tekrar beklenir. Örneklerin çoğundan belirgin biçimde yüksekse az DNA ile hazırlanmış, fazla PCR döngüsü görmüş bir kütüphaneye işaret eder.", "Some duplication is expected from abundant species. If it's clearly higher than in most samples, it points to a library made from little DNA with many PCR cycles."),
        ("Overrepresented sequences", "Overrepresented sequences",
         "Baskın bakterilerin dizileri burada görünür, normaldir. <em>Possible Source</em> sütununda adaptör ya da primer görüyorsan dimer var demektir; PhiX görüyorsan sekanslama merkezinin eklediği kontrol DNA'sıdır.", "Sequences of dominant bacteria show up here; that's normal. If the <em>Possible Source</em> column says adapter or primer, there are dimers; if it says PhiX, it's control DNA the facility added.",
         "Normalde az olmalı. Adaptör dizileri kısa DNA parçalarına işaret eder; kesilmeleri gerekir.", "Should normally be rare. Adapter sequences point to short DNA fragments; they need trimming."),
        ("Adapter content", "Adapter content",
         "Amplikon okuma uzunluğundan kısaysa (ör. V4 ~250 baz, 2×300 okuma) okumanın sonunda adaptör görünmesi beklenir ve kesilmelidir. Amplikon uzunsa (V3–V4) adaptör görünmemeli; görünüyorsa primer dimerleri olabilir.", "If the amplicon is shorter than the read (e.g. V4 ~250 bp with 2×300 reads), adapter at the end of reads is expected and must be trimmed. With a longer amplicon (V3–V4) there should be no adapter; if there is, it may be primer dimers.",
         "Okumanın sonuna doğru yükselen bir eğri, DNA parçalarının okumadan kısa olduğunu gösterir. Sık görülür; fastp ya da Trimmomatic ile kesilir. Kesimden sonra tekrar FastQC çalıştırıp eğrinin kaybolduğunu kontrol et.", "A curve rising toward the end of the read means DNA fragments are shorter than the read. Common; trim with fastp or Trimmomatic. Run FastQC again after trimming and check that the curve is gone.")]))

QC_MULTIQC = LESSON("qc-multiqc", "MultiQC ile örnekleri karşılaştırmak", "Comparing samples with MultiQC",
    P("Tek bir FastQC raporu \"bu dosya nasıl?\" sorusunu cevaplar; MultiQC ise \"hangi örnek diğerlerinden farklı?\" sorusunu. Mikrobiyom verisinde asıl önemli olan ikincisidir: bütün örneklerde aynı FAIL varsa büyük ihtimalle yöntemden kaynaklanır, tek bir örnek farklıysa o örneğe bakmak gerekir.",
      "A single FastQC report answers \"how is this file?\"; MultiQC answers \"which sample is different from the others?\". In microbiome data the second question matters most: if every sample has the same FAIL it most likely comes from the method, while a single sample that differs needs a closer look.") +
    P("Raporda ilk bakılacak yerler:", "Where to look first in the report:") +
    UL([("<strong>General Statistics</strong> tablosu: her dosya için okuma sayısı (<em>M Seqs</em>), %GC, tekrar oranı. Sütun başlığına tıklayarak sıralayabilirsin.", "The <strong>General Statistics</strong> table: read count (<em>M Seqs</em>), %GC and duplication for each file. Click a column header to sort."),
        ("<strong>Sequence Counts</strong> grafiği: örneklerin okuma sayılarını yan yana gösterir; çok düşük örnekler hemen göze çarpar.", "The <strong>Sequence Counts</strong> plot: shows read counts side by side; very low samples stand out at once."),
        ("<strong>Status Checks</strong> ısı haritası: her dosyanın her modüldeki PASS/WARN/FAIL durumu. Bütün satırı kırmızı olan bir modül (16S'te sequence content ve duplication gibi) genelde yöntemden gelir; tek bir hücrenin farklı olması dikkat ister.", "The <strong>Status Checks</strong> heatmap: each file's PASS/WARN/FAIL for each module. A module that is red across all rows (like sequence content and duplication in 16S) usually comes from the method; a single different cell deserves attention.")]) +
    TBL(["Gördüğün", "Ne anlama gelebilir, ne yapmalı"], ["What you see", "What it may mean, what to do"], [
        ("Bir örnekte çok az okuma", "Kütüphane hazırlığı ya da DNA miktarı sorunlu olabilir. Analizden çıkarmak gerekebilir; seyreltme derinliğini seçerken de etkiler. Kararı ve nedenini kaydet.", "Library prep or the amount of DNA may have been a problem. The sample may need to be dropped; it also affects your choice of rarefaction depth. Record the decision and why.", "A sample with very few reads"),
        ("R1 ve R2 okuma sayıları farklı", "Dosyalardan biri eksik inmiş ya da bozulmuş. md5 toplamlarını kontrol et ve dosyayı yeniden indir. Bu dosyalarla analize devam etme.", "One of the files downloaded incompletely or got corrupted. Check the md5 checksums and download it again. Don't continue the analysis with these files.", "R1 and R2 read counts differ"),
        ("Negatif kontrolde (ekstraksiyon ya da PCR boş örneği) az okuma", "Beklenen durum. Bu okumalar kontaminasyonun ne olduğunu gösterir; analizde kontrol olarak kullanılır (ör. R'daki <code>decontam</code> paketi).", "Expected. These reads show what the contamination looks like; they're used as controls in the analysis (e.g. the <code>decontam</code> R package).", "Few reads in a negative control (extraction or PCR blank)"),
        ("Negatif kontrolde örnekler kadar okuma", "Ciddi kontaminasyon ya da örnekler arası karışma olabilir. Silip geçme; mentorunla ve sekanslama merkeziyle konuş.", "Possibly serious contamination or cross-talk between samples. Don't just delete it; talk to your mentor and the facility.", "As many reads in a negative control as in samples"),
        ("Bir örneğin %GC'si diğerlerinden farklı", "Shotgun'da host DNA'sı ya da kontaminasyon olabilir; Kraken2 raporuyla karşılaştır. 16S'te o örneğin topluluğu gerçekten farklı olabilir ya da örnekler karışmış olabilir.", "In shotgun it may be host DNA or contamination; compare with the Kraken2 report. In 16S that sample's community may really be different, or samples may have been swapped.", "One sample's %GC differs from the rest")]) +
    H4("Aynı tabloyu terminalde okumak", "Reading the same table in the terminal") +
    P("MultiQC'nin <code>multiqc_data/multiqc_fastqc.txt</code> dosyası sekmeli bir tablodur. Alıştırma verisindeki <code>data/qc/16s_multiqc_fastqc.txt</code>, 10 örnek ve 2 negatif kontrol içeren bir MiSeq 2×300 V3–V4 koşusundan böyle bir tablodur (sentetik). Önce hangi sütunda ne olduğunu bul:",
      "MultiQC's <code>multiqc_data/multiqc_fastqc.txt</code> is a tab-separated table. In the exercise data, <code>data/qc/16s_multiqc_fastqc.txt</code> is such a table from a MiSeq 2×300 V3–V4 run with 10 samples and 2 negative controls (synthetic). First find out what each column holds:") +
    CODE("cd ~/projects/starterpack-data\nhead -1 data/qc/16s_multiqc_fastqc.txt | tr '\\t' '\\n' | cat -n     # sütun numaraları ve adları\ncut -f 1,5 data/qc/16s_multiqc_fastqc.txt | head                      # dosya adı ve okuma sayısı\nawk -F'\\t' '$15 == \"fail\"' data/qc/16s_multiqc_fastqc.txt | wc -l    # per_base_sequence_content kaç dosyada FAIL",
         "cd ~/projects/starterpack-data\nhead -1 data/qc/16s_multiqc_fastqc.txt | tr '\\t' '\\n' | cat -n     # column numbers and names\ncut -f 1,5 data/qc/16s_multiqc_fastqc.txt | head                      # file name and read count\nawk -F'\\t' '$15 == \"fail\"' data/qc/16s_multiqc_fastqc.txt | wc -l    # how many files FAIL per_base_sequence_content") +
    P("Son komut 24 dosyanın hepsini sayar: bu modül bir amplikon koşusunda her dosyada FAIL verir. Böyle bir sonuçla karşılaşınca hiçbir örneği çıkarmaman gerekir.",
      "The last command counts all 24 files: in an amplicon run this module fails for every file. When you see a result like this, you shouldn't drop any sample."))

QC_AFTER = LESSON("qc-after", "Kalite kontrolünden sonra", "After quality control",
    P("Kalite kontrolü tek başına veriyi değiştirmez; sonraki adımlardaki kararlar için bilgi verir:", "Quality control doesn't change the data by itself; it informs the decisions in the next steps:") +
    UL([("<strong>16S:</strong> Primerler cutadapt ile kesilir. Kalite grafiklerine (DADA2'nin <code>plotQualityProfile</code> çıktısı da aynı bilgiyi verir) bakıp <code>truncLen</code> seçilir; R1 ve R2 kesildikten sonra en az ~20 baz örtüşmelidir. Ayrıntılar 16S kursunda.", "<strong>16S:</strong> Primers are removed with cutadapt. Looking at the quality plots (DADA2's <code>plotQualityProfile</code> shows the same thing), you choose <code>truncLen</code>; R1 and R2 should still overlap by at least ~20 bases after cutting. Details in the 16S course."),
        ("<strong>Shotgun:</strong> Adaptör ve kalite kesimi (fastp ya da Trimmomatic) ve host temizleme yapılır. Ayrıntılar Shotgun kursunda.", "<strong>Shotgun:</strong> Adapter and quality trimming (fastp or Trimmomatic) and host removal. Details in the Shotgun course."),
        ("Kesimden sonra FastQC ve MultiQC'yi tekrar çalıştır ve önceki raporla karşılaştır. fastp kendi raporunu da üretir; MultiQC onu da okur.", "After trimming, run FastQC and MultiQC again and compare with the earlier report. fastp writes its own report too, and MultiQC reads it."),
        ("Örnek çıkarma kararlarını ve nedenlerini bir dosyaya yaz; raporları proje klasöründe sakla. Bir hakem ya da ekip arkadaşın bu kararları sorduğunda cevap orada olur.", "Write down any decision to drop a sample and why; keep the reports in the project folder. When a reviewer or teammate asks about those decisions, the answer is there.")]))

# ----------------------------------------------------------------- exercises
QC_EX_LOW = EX("qc_lowest", "En az okumalı örnek", "Sample with the fewest reads",
    "<code>data/qc/16s_multiqc_fastqc.txt</code> tablosunda negatif kontroller (<code>NEG1</code>, <code>PCRNEG</code>) hariç, R1 okuma sayısı en düşük örnek hangisi? Örnek adını <code>_R1</code> olmadan yaz (ör. P05).",
    "In <code>data/qc/16s_multiqc_fastqc.txt</code>, leaving out the negative controls (<code>NEG1</code>, <code>PCRNEG</code>), which sample has the lowest R1 read count? Give the sample name without <code>_R1</code> (e.g. P05).",
    "Okuma sayısı 5. sütunda. Önce <code>_R1</code> satırlarını seç, kontrolleri <code>grep -v</code> ile çıkar, sonra 5. sütuna göre sayısal sırala.",
    "The read count is in column 5. Select the <code>_R1</code> rows, remove the controls with <code>grep -v</code>, then sort numerically by column 5.",
    "grep _R1 data/qc/16s_multiqc_fastqc.txt | grep -v NEG | cut -f 1,5 | sort -t$'\\t' -k2,2n | head -3",
    ph=("örnek adı", "sample name"),
    sol_note=("Bu örnekte diğerlerinin yaklaşık onda biri kadar okuma var. Kütüphane hazırlığında bir sorun olabilir; DADA2'den sonra kaç okumasının kaldığına bakıp analize alıp almayacağına karar vermek gerekir.",
              "This sample has about a tenth of the reads of the others. Something may have gone wrong in library prep; check how many reads it keeps after DADA2 and then decide whether to include it."))

QC_EX_PAIR = EX("qc_mismatch", "Eşleşmeyen dosyalar", "Mismatched files",
    "Aynı tabloda R1 ve R2 okuma sayıları birbirini tutmayan örnek hangisi?",
    "In the same table, which sample's R1 and R2 read counts don't match?",
    "<code>cut -f 1,5</code> ile dosya adını ve okuma sayısını yazdır. Her örneğin R1 ve R2 satırı alt alta gelir; 24 satırı gözle de karşılaştırabilirsin.",
    "Print the file name and read count with <code>cut -f 1,5</code>. Each sample's R1 and R2 rows come one under the other; you can compare the 24 lines by eye.",
    "tail -n +2 data/qc/16s_multiqc_fastqc.txt | cut -f 1,5 | sed 's/_R[12]//' | sort -u | cut -f 1 | uniq -d",
    ph=("örnek adı", "sample name"),
    sol_note=("<code>sed 's/_R[12]//'</code> adlardaki <code>_R1</code> ya da <code>_R2</code> ekini siler. <code>sort -u</code> aynı satırları teke indirir: sayıları eşit olan örnekler tek satır kalır, farklı olan iki satır kalır. <code>uniq -d</code> iki kez geçen adları yazar. Bu örneğin R2 dosyası büyük ihtimalle yarım inmiş; md5'i kontrol edip yeniden indirmek gerekir.",
              "<code>sed 's/_R[12]//'</code> removes the <code>_R1</code> or <code>_R2</code> suffix. <code>sort -u</code> collapses identical lines: samples with equal counts become one line, those that differ stay as two. <code>uniq -d</code> prints the names that appear twice. This sample's R2 file most likely downloaded only partly; check the md5 and download it again."))

QC_EX_ADAPT = EX("qc_adapter", "Adaptör uyarısı", "Adapter warning",
    "Aynı tabloda <code>adapter_content</code> modülü kaç dosyada <code>fail</code>?",
    "In the same table, in how many files is the <code>adapter_content</code> module <code>fail</code>?",
    "Önce <code>head -1 ... | tr '\\t' '\\n' | cat -n</code> ile <code>adapter_content</code>'in kaçıncı sütun olduğunu bul.",
    "First find which column <code>adapter_content</code> is with <code>head -1 ... | tr '\\t' '\\n' | cat -n</code>.",
    "head -1 data/qc/16s_multiqc_fastqc.txt | tr '\\t' '\\n' | cat -n | grep adapter\nawk -F'\\t' '$21 == \"fail\" {print $1}' data/qc/16s_multiqc_fastqc.txt",
    ph=("sayı", "number"),
    sol_note=("Hepsi negatif kontrollerin dosyaları. Kontrollerde çok az hedef DNA olduğu için primerler birbirine yapışıp çok kısa ürünler (dimer) oluşturur; okuma bu kısa parçayı geçip adaptöre ulaşır. Kontroller için beklenen bir durum.",
              "They're all negative control files. With very little target DNA in the controls, primers stick to each other and form very short products (dimers); the read runs past the short piece into the adapter. Expected for controls."))

QC_EX_GC = EX("qc_gc", "Farklı GC dağılımı", "An unusual GC distribution",
    "<code>data/qc/shotgun_multiqc_fastqc.txt</code> tablosunda <code>per_sequence_gc_content</code> modülü hangi örnekte <code>fail</code>? Örnek adını <code>_R1</code>/<code>_R2</code> olmadan yaz.",
    "In <code>data/qc/shotgun_multiqc_fastqc.txt</code>, in which sample is <code>per_sequence_gc_content</code> <code>fail</code>? Give the sample name without <code>_R1</code>/<code>_R2</code>.",
    "Sütun numarasını önceki alıştırmadaki yöntemle bul; tablo aynı düzende.",
    "Find the column number as in the previous exercise; the table has the same layout.",
    "head -1 data/qc/shotgun_multiqc_fastqc.txt | tr '\\t' '\\n' | cat -n | grep gc\nawk -F'\\t' '$16 == \"fail\" {print $1}' data/qc/shotgun_multiqc_fastqc.txt",
    ph=("örnek adı", "sample name"),
    sol_note=("Shotgun kursundaki Kraken2 alıştırmalarına dönersen bu örnekte okumaların yaklaşık %18'inin insana atandığını görürsün. GC dağılımındaki ikinci tepe bu insan DNA'sından geliyor: farklı iki rapor aynı soruna işaret ediyor.",
              "If you go back to the Kraken2 exercises in the Shotgun course, you'll see that about 18% of this sample's reads were assigned to human. The second peak in the GC distribution comes from that human DNA: two different reports point to the same problem."))

QC_QUIZ_Q = [
    ("16S verisinin FastQC raporunda <em>Per base sequence content</em> bütün örneklerde FAIL. Ne yapmalısın?", "In the FastQC report for 16S data, <em>Per base sequence content</em> fails for every sample. What should you do?",
     [("Bütün örnekleri yeniden sekanslatmak", "Resequence all samples"), ("Hiçbir şey: bütün okumalar aynı primerle başladığı için beklenen bir durum", "Nothing: it's expected because every read starts with the same primer"), ("FAIL olan örnekleri analizden çıkarmak", "Drop the failing samples")], 1,
     "FastQC'nin sınırları rastgele parçalanmış DNA için belirlenmiştir; amplikonda bu modül her zaman FAIL verir.", "FastQC's limits were set for randomly fragmented DNA; in amplicon data this module always fails."),
    ("16S raporunda <em>Sequence duplication levels</em> çok yüksek. Bu ne anlama gelir?", "In a 16S report <em>Sequence duplication levels</em> is very high. What does it mean?",
     [("Aynı bakteriden gelen amplikonlar birebir aynı olduğu için normal", "It's normal because amplicons from the same bacterium are identical"), ("PCR kontaminasyonu var", "There's PCR contamination"), ("Okumalar yanlış eşleşmiş", "The reads are mispaired")], 0,
     "Amplikon verisinde aynı dizinin binlerce kopyası beklenir.", "In amplicon data thousands of copies of the same sequence are expected."),
    ("Shotgun örneklerinde <em>Adapter content</em> okumanın sonuna doğru yükseliyor. En doğru adım?", "In shotgun samples <em>Adapter content</em> rises toward the end of the read. Best next step?",
     [("Örnekleri atmak", "Discard the samples"), ("Adaptörleri fastp ya da Trimmomatic ile kesip FastQC'yi tekrar çalıştırmak", "Trim adapters with fastp or Trimmomatic and run FastQC again"), ("Görmezden gelmek; Kraken2 adaptörleri tanır", "Ignore it; Kraken2 recognises adapters")], 1,
     "DNA parçaları okumadan kısaysa okuma adaptöre ulaşır; bu diziler kesilmeden analize girmemeli.", "If DNA fragments are shorter than the read, the read reaches the adapter; those sequences shouldn't go into the analysis untrimmed."),
    ("Ekstraksiyon negatif kontrolünde, örneklerdeki kadar okuma var. Ne yapmalısın?", "The extraction negative control has as many reads as the samples. What should you do?",
     [("Kontrolü silip analize devam etmek", "Delete the control and carry on"), ("Kontaminasyon ya da örnekler arası karışma olabileceği için mentorunla ve sekanslama merkeziyle konuşmak", "Talk to your mentor and the facility, since it may be contamination or cross-talk between samples"), ("Normaldir, kontroller her zaman çok okuma verir", "It's normal; controls always give many reads")], 1,
     "Negatif kontrolde az okuma beklenir. Çok okuma, örneklerin de aynı kaynaktan etkilenmiş olabileceği anlamına gelir.", "Few reads are expected in a negative control. Many reads mean the samples may have been affected by the same source."),
    ("MiSeq 2×300 bir 16S koşusunda R2'nin kalitesi 200. bazdan sonra düşüyor, R1 iyi. En doğru yorum?", "In a MiSeq 2×300 16S run, R2 quality drops after base 200 while R1 is fine. Best interpretation?",
     [("Koşu başarısız", "The run failed"), ("Normal; R2'yi daha kısa keserek truncLen seç, ama R1 ile örtüşmeyi koru", "Normal; pick a shorter truncLen for R2, but keep the overlap with R1"), ("R2'yi tamamen kullanmamak gerekir", "R2 must not be used at all")], 1,
     "R2'nin daha erken düşmesi Illumina'da olağandır; kesim noktasını okumaların hâlâ birleşebileceği şekilde seçersin.", "R2 dropping earlier is usual on Illumina; you pick cut points so the reads can still be merged."),
]


# ----------------------------------------------------------------- public archives (SRA / ENA)
from figs import fig_layouts

QC_PUBLIC = LESSON("qc-public", "Herkese açık veri: NCBI SRA ve ENA'dan indirilen dosyalar", "Public data: files downloaded from NCBI SRA and ENA",
    P("Yayınlanmış çalışmaların ham verisi NCBI SRA'da ve Avrupa'daki eşi ENA'da durur; ikisi aynı veriyi paylaşır. Bir projenin numarası <code>PRJNA…</code> ya da <code>PRJEB…</code>, örneklerin <code>SAMN…</code>/<code>SAMEA…</code>, tek tek sekanslama koşularınınki <code>SRR…</code>/<code>ERR…</code> ile başlar. İndirdiğin şey koşudur (run), örnek değil; bu ayrım aşağıdaki durumların çoğunu açıklar.",
      "The raw data of published studies live in NCBI SRA and its European twin ENA; the two share the same data. A project number starts with <code>PRJNA…</code> or <code>PRJEB…</code>, samples with <code>SAMN…</code>/<code>SAMEA…</code>, and individual sequencing runs with <code>SRR…</code>/<code>ERR…</code>. What you download is a run, not a sample; this distinction explains most of the cases below.") +
    fig_layouts() +
    H4("Önce koşu bilgisine bak", "Look at the run info first") +
    P("İndirmeden önce projenin koşu tablosunu al. ENA'da bunun için bir adres var; tarayıcıda da açılır, <code>curl</code> ile de indirilir. <code>library_layout</code> PAIRED mı SINGLE mı, <code>read_count</code> ve <code>base_count</code> ne kadar, aynı <code>sample_alias</code> birden fazla koşuda geçiyor mu: hepsini bu tablodan görürsün.",
      "Before downloading, get the project's run table. ENA has an address for this; it opens in a browser or downloads with <code>curl</code>. Whether <code>library_layout</code> is PAIRED or SINGLE, how big <code>read_count</code> and <code>base_count</code> are, whether the same <code>sample_alias</code> appears in several runs: you see it all in this table.") +
    CODE("# PRJEB12345 yerine incelediğin projenin numarasını yaz\ncurl -s \"https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJEB12345&result=read_run&fields=run_accession,sample_alias,library_layout,read_count,base_count,fastq_ftp,fastq_md5\" > runinfo.tsv\ncut -f 1-5 runinfo.tsv | column -t",
         "# replace PRJEB12345 with the project you're looking at\ncurl -s \"https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJEB12345&result=read_run&fields=run_accession,sample_alias,library_layout,read_count,base_count,fastq_ftp,fastq_md5\" > runinfo.tsv\ncut -f 1-5 runinfo.tsv | column -t") +
    P("<code>base_count / read_count</code> bir okumanın (eşli veride bir çiftin) ortalama uzunluğunu verir. 2×250 bir koşuda bu 500 civarındadır. Dosyadaki okumalar 250 baz ise iki dosya beklersin; tek dosyada 500 bazlık okumalar görürsen eşler birbirine yapışmış demektir (şekildeki C).",
      "<code>base_count / read_count</code> gives the average length of a read (of a pair, in paired data). For a 2×250 run it's around 500. If the reads in the files are 250 bases you'd expect two files; if you see 500-base reads in a single file, the mates are glued together (C in the figure).") +
    H4("İndirmenin iki yolu", "Two ways to download") +
    UL([("<strong>ENA:</strong> <code>fastq_ftp</code> sütunundaki adresler hazır <code>.fastq.gz</code> dosyalarıdır; <code>wget</code> ile indirilir ve <code>fastq_md5</code> sütunuyla kontrol edilir. Eşli veride <code>_1</code> ve <code>_2</code> dosyaları gelir; bazen eşi olmayan okumalar için ekli olmayan üçüncü bir dosya da olur.", "<strong>ENA:</strong> the addresses in the <code>fastq_ftp</code> column are ready-made <code>.fastq.gz</code> files; download them with <code>wget</code> and check them against the <code>fastq_md5</code> column. Paired data come as <code>_1</code> and <code>_2</code> files; sometimes there's a third file without a suffix for reads that lost their mate."),
        ("<strong>NCBI:</strong> SRA Toolkit (<code>conda install -c bioconda sra-tools</code>) ile önce <code>prefetch</code>, sonra <code>fasterq-dump</code>. <code>fasterq-dump</code> varsayılan olarak eşli veriyi <code>_1</code>/<code>_2</code> dosyalarına ayırır ve eşi olmayan okumaları üçüncü bir dosyaya yazar.", "<strong>NCBI:</strong> with the SRA Toolkit (<code>conda install -c bioconda sra-tools</code>), first <code>prefetch</code>, then <code>fasterq-dump</code>. By default <code>fasterq-dump</code> splits paired data into <code>_1</code>/<code>_2</code> files and writes reads without a mate to a third file.")]) +
    CODE("RUN=SRR1234567                                         # indireceğin koşunun numarası\nprefetch $RUN                                          # koşuyu indir\nfasterq-dump --split-3 --threads 4 --outdir fastq $RUN  # FASTQ'ya çevir\ngzip fastq/*.fastq                                          # sıkıştır",
         "RUN=SRR1234567                                         # the run you want to download\nprefetch $RUN                                          # download the run\nfasterq-dump --split-3 --threads 4 --outdir fastq $RUN  # convert to FASTQ\ngzip fastq/*.fastq                                          # compress") +
    H4("Karşına çıkabilecek durumlar", "Cases you may run into") +
    TBL(["Durum", "Nasıl anlarsın, ne yaparsın"], ["Case", "How to tell, what to do"], [
        ("Bir örnek, birkaç koşu (D)", "Aynı <code>sample_alias</code> birden çok <code>SRR</code>'de geçer; ya da sekanslama merkezinden <code>L001</code>…<code>L004</code> gibi lane dosyaları gelir. Aynı örneğin dosyalarını <code>cat</code> ile birleştir: R1'leri bir dosyaya, R2'leri aynı sırayla başka bir dosyaya. <code>.gz</code> dosyaları açmadan birleştirilebilir.", "The same <code>sample_alias</code> appears in several <code>SRR</code>s, or the facility sends lane files such as <code>L001</code>…<code>L004</code>. Join one sample's files with <code>cat</code>: the R1s into one file and the R2s, in the same order, into another. <code>.gz</code> files can be joined without unpacking.", "One sample, several runs (D)"),
        ("Eşler sırayla tek dosyada (B, interleaved)", "Dosyada okumalar çift sayıdadır ve art arda gelen iki kaydın adı aynıdır. Dosyayı iki dosyaya ayır (aşağıda).", "The file has an even number of reads, and each two consecutive records share a name. Split it into two files (below).", "Mates alternating in one file (B, interleaved)"),
        ("Eşler yapışık (C, concatenated)", "Okumalar beklenenin iki katı uzunluktadır. Genelde eski <code>fastq-dump</code> bölme seçeneği verilmeden çalıştırıldığında olur. En iyisi <code>fasterq-dump</code> ile yeniden indirmek; olmuyorsa okumayı ortadan bölmek.", "Reads are twice the expected length. It usually happens when the old <code>fastq-dump</code> is run without a split option. Best to download again with <code>fasterq-dump</code>; if you can't, cut the reads in the middle.", "Mates glued (C, concatenated)"),
        ("Eşli olduğu hâlde tek dosya", "Bazı çalışmalar eşli veriyi yanlışlıkla SINGLE olarak ya da R1 ve R2'yi ayrı koşular olarak yüklemiştir. Okuma adlarına ve sayılarına bak; R1 ve R2 ayrı koşulardaysa sayıları aynı olmalıdır.", "Some studies uploaded paired data as SINGLE by mistake, or R1 and R2 as separate runs. Look at the read names and counts; if R1 and R2 are separate runs, their counts must match.", "Paired data in a single file"),
        ("Başlıklar değişmiş", "SRA, Illumina başlığını <code>@SRR0000002.1 1 length=250</code> gibi kendi adıyla değiştirir. Cihaz, lane ve tile bilgisi kaybolur; R1/R2 ayrımını dosya adından (<code>_1</code>/<code>_2</code>) yaparsın.", "SRA replaces the Illumina header with its own name, such as <code>@SRR0000002.1 1 length=250</code>. Instrument, lane and tile information is lost; you tell R1 from R2 by the file name (<code>_1</code>/<code>_2</code>).", "Headers have changed"),
        ("Kalite skorları sadeleştirilmiş (SRA Lite)", "NCBI bazı veriyi kalite skorları sadeleştirilmiş olarak da sunar: bir okumanın her bazı ya Q30 (<code>?</code>) ya da Q3 (<code>$</code>) olur. Bu dosyalarla DADA2'nin hata modeli ve kaliteye göre kesim anlamını yitirir. Kalite karakterlerine bak; yalnızca <code>?</code> ve <code>$</code> varsa tam kaliteli veriyi (SRA Normalized ya da ENA) indir.", "NCBI also serves some data with simplified quality scores: every base of a read is either Q30 (<code>?</code>) or Q3 (<code>$</code>). With such files DADA2's error model and quality-based trimming lose their meaning. Check the quality characters; if there's only <code>?</code> and <code>$</code>, download the full-quality data (SRA Normalized or ENA).", "Simplified quality scores (SRA Lite)")]) +
    H4("Dosyaları düzeltmek", "Fixing the files") +
    P("Alıştırma verisindeki <code>data/public/</code> klasöründe bu durumlardan ikisinin küçük örnekleri var. Önce birleştirme:", "The <code>data/public/</code> folder of the exercise data has small examples of two of these cases. First, joining:") +
    CODE("cat orn_L001_R1.fastq.gz orn_L002_R1.fastq.gz > orn_R1.fastq.gz     # R1'ler\ncat orn_L001_R2.fastq.gz orn_L002_R2.fastq.gz > orn_R2.fastq.gz     # R2'ler, aynı sırayla",
         "cat smp_L001_R1.fastq.gz smp_L002_R1.fastq.gz > smp_R1.fastq.gz     # the R1s\ncat smp_L001_R2.fastq.gz smp_L002_R2.fastq.gz > smp_R2.fastq.gz     # the R2s, in the same order") +
    P("Sırayla dizilmiş (interleaved) bir dosyayı ayırmak için <code>paste - - - - - - - -</code> her 8 satırı (bir çift) tek satırda sekmeyle yan yana koyar. İlk 4 alan R1, son 4 alan R2'dir; <code>tr</code> sekmeleri yeniden satır sonuna çevirir:",
      "To split an interleaved file, <code>paste - - - - - - - -</code> puts every 8 lines (one pair) side by side on one line, separated by tabs. The first 4 fields are R1 and the last 4 are R2; <code>tr</code> turns the tabs back into line breaks:") +
    CODE("cd ~/projects/starterpack-data\nzcat data/public/SRR0000002.fastq.gz | paste - - - - - - - - | cut -f 1-4 | tr '\\t' '\\n' | gzip > SRR0000002_1.fastq.gz\nzcat data/public/SRR0000002.fastq.gz | paste - - - - - - - - | cut -f 5-8 | tr '\\t' '\\n' | gzip > SRR0000002_2.fastq.gz") +
    P("Yapışık okumaları bölmek için her okumanın uzunluğunu bilmen gerekir (koşu tablosundan ya da yayından). awk'taki <code>substr(metin, başlangıç, uzunluk)</code> metnin bir parçasını alır. Dizi ve kalite satırları (2. ve 4. satırlar, yani çift numaralı satırlar) kesilir, diğerleri olduğu gibi yazılır:",
      "To cut glued reads you need to know each read's length (from the run table or the paper). In awk, <code>substr(text, start, length)</code> takes a piece of the text. The sequence and quality lines (lines 2 and 4, i.e. the even-numbered lines) are cut and the others are written as they are:") +
    CODE("zcat data/public/SRR0000001.fastq.gz | awk 'NR % 2 == 0 {print substr($0, 1, 250); next} {print}' | gzip > SRR0000001_1.fastq.gz\nzcat data/public/SRR0000001.fastq.gz | awk 'NR % 2 == 0 {print substr($0, 251); next} {print}' | gzip > SRR0000001_2.fastq.gz") +
    NOTE("Düzeltmeden sonra iki şeyi kontrol et: R1 ve R2'deki okuma sayıları eşit mi, ve iki dosyanın ilk okumalarının adları aynı mı. Sonra FastQC'yi düzeltilmiş dosyalar üzerinde çalıştır.",
         "After fixing, check two things: are the read counts in R1 and R2 equal, and do the first reads of both files have the same name? Then run FastQC on the fixed files.", "✅"))

QC_EX_SRA_LEN = EX("sra_len", "Yapışık mı?", "Glued together?",
    "<code>data/public/SRR0000001.fastq.gz</code> dosyasındaki okumalar kaç baz uzunluğunda? <code>data/public/runinfo.tsv</code>'deki bilgilerle karşılaştır.",
    "How many bases long are the reads in <code>data/public/SRR0000001.fastq.gz</code>? Compare with the information in <code>data/public/runinfo.tsv</code>.",
    "Dizi satırları her 4 satırın 2.'sidir; awk'ta <code>length($0)</code> satırın uzunluğunu verir.",
    "Sequence lines are the 2nd of every 4 lines; in awk <code>length($0)</code> gives the length of the line.",
    "zcat data/public/SRR0000001.fastq.gz | awk 'NR % 4 == 2 {print length($0)}' | sort | uniq -c\ncat data/public/runinfo.tsv",
    ph=("baz sayısı", "number of bases"),
    sol_note=("Koşu tablosu bu koşunun PAIRED olduğunu söylüyor ve <code>base_count / read_count</code> = 500. Eşli bir koşuda tek dosyada 500 bazlık okumalar, R1 ve R2'nin uç uca yapıştığını gösterir.",
              "The run table says this run is PAIRED and <code>base_count / read_count</code> = 500. In a paired run, 500-base reads in one file show that R1 and R2 were glued end to end."))

QC_EX_SRA_PAIRS = EX("sra_pairs", "Sırayla dizilmiş eşler", "Interleaved mates",
    "<code>data/public/SRR0000002.fastq.gz</code> dosyasında R1 ve R2 sırayla tek dosyada. Dosyada kaç okuma <strong>çifti</strong> var?",
    "In <code>data/public/SRR0000002.fastq.gz</code>, R1 and R2 alternate in one file. How many read <strong>pairs</strong> are in the file?",
    "Bir çift 8 satırdır.", "One pair is 8 lines.",
    "echo $(( $(zcat data/public/SRR0000002.fastq.gz | wc -l) / 8 ))",
    ph=("sayı", "number"))

QC_EX_SRA_QUAL = EX("sra_qual", "Sadeleştirilmiş kalite", "Simplified quality",
    "Aynı dosyanın kalite satırlarında kaç <strong>farklı</strong> karakter var?",
    "How many <strong>different</strong> characters appear on the quality lines of the same file?",
    "Kalite satırları her 4 satırın 4.'südür. Terminalde <code>fold -w1</code> satırları tek karakterlere böler.",
    "Quality lines are the 4th of every 4 lines. <code>fold -w1</code> splits lines into single characters.",
    "zcat data/public/SRR0000002.fastq.gz | awk 'NR % 4 == 0' | fold -w1 | sort | uniq -c",
    ph=("sayı", "number"),
    sol_note=("Yalnızca <code>?</code> (Q30) ve <code>$</code> (Q3) var: bu bir SRA Lite dosyası. Her okumanın bütün bazları aynı kaliteyi taşıyor. Kaliteye dayanan adımlar için tam kaliteli dosyayı indirmen gerekir.",
              "Only <code>?</code> (Q30) and <code>$</code> (Q3): this is an SRA Lite file. Every base of a read carries the same quality. For quality-based steps you need to download the full-quality file."))


# ----------------------------------------------------------------- real reports
from figs import IMG, IMG2, fig_heat_real

_RET = [(163343549, 20057839), (61996783, 13851338), (236310694, 40811148), (202381859, 8699346), (263548396, 24117523),
        (222350648, 6467429), (208280140, 84895986), (325027108, 36957333), (61423987, 6588608)]

def _ret_table():
    rows = ""
    for i, (a, b) in enumerate(sorted(_RET, key=lambda x: x[1] / x[0]), 1):
        rows += f"<tr><td>{i}</td><td>{a/1e6:.1f} M</td><td>{b/1e6:.1f} M</td><td>%{100*b/a:.0f}</td></tr>"
    head_tr = "<tr><th>Örnek</th><th>Ham (çift)</th><th>Kesimden sonra</th><th>Kalan</th></tr>"
    head_en = "<tr><th>Sample</th><th>Raw (pairs)</th><th>After trimming</th><th>Kept</th></tr>"
    rows_en = "".join(f"<tr><td>{i}</td><td>{a/1e6:.1f} M</td><td>{b/1e6:.1f} M</td><td>{100*b/a:.0f}%</td></tr>"
                      for i, (a, b) in enumerate(sorted(_RET, key=lambda x: x[1] / x[0]), 1))
    return (f'<div class="tbl tr"><table class="t3"><thead>{head_tr}</thead><tbody>{rows}</tbody></table></div>'
            f'<div class="tbl en"><table class="t3"><thead>{head_en}</thead><tbody>{rows_en}</tbody></table></div>')


QC_REAL = LESSON("qc-real", "Gerçek raporlardan örnekler", "Examples from real reports",
    P("Şimdiye kadarki şekiller çizimdi. Bu derste gerçek FastQC ve MultiQC raporlarından alınmış grafiklerle aynı soruları soracağız: hangi uyarı beklenen bir durum, hangisi bir şey yapmayı gerektiriyor?",
      "The figures so far were sketches. In this lesson we ask the same questions of plots taken from real FastQC and MultiQC reports: which warning is expected, and which one calls for action?") +
    H4("1. Bir 16S örneği (V3–V4, MiSeq 2×251)", "1. A 16S sample (V3–V4, MiSeq 2×251)") +
    P("NCBI SRA'dan indirilmiş, herkese açık bir örnek (<code>SRR22805386</code>). Her iki dosyada 138.350 okuma var; FastQC özeti şöyle: sequence content, GC content, duplication ve overrepresented sequences FAIL, geri kalanı PASS.",
      "A public sample downloaded from NCBI SRA (<code>SRR22805386</code>). Both files hold 138,350 reads; FastQC's summary: sequence content, GC content, duplication and overrepresented sequences FAIL, the rest PASS.") +
    IMG2("16s_r1_quality.png", "16s_r2_quality.png", ("R1", "R1"), ("R2", "R2"),
         "Baz başına kalite. R1'de ortalama kalite (mavi çizgi) okumanın sonuna kadar Q30'un üstünde; R2'de 180. bazdan sonra kutular aşağı uzanıyor. Bu bir 2×251 MiSeq koşusu için iyi bir görüntü. İlk ~9 bazda kutuların farklı görünmesinin nedeni, bütün okumaların aynı primerle başlaması: çeşitliliğin düşük olduğu bu bölgede cihaz bazları daha zor ayırt eder.",
         "Per-base quality. In R1 the mean quality (blue line) stays above Q30 to the end of the read; in R2 the boxes reach down after base 180. For a 2×251 MiSeq run this is a good picture. The first ~9 bases look different because every read starts with the same primer: in this low-diversity stretch the instrument has a harder time telling bases apart.") +
    P("Kesim noktasını seçerken bu grafiğe ve amplikon uzunluğuna birlikte bakılır. 341F–805R primerleriyle üretilen V3–V4 amplikonu primerler çıkarıldıktan sonra yaklaşık 425 baz; primerler kesilince okumalar ~234 (R1) ve ~230 (R2) baz kalır. Toplam ~464 baz, yani örtüşme yalnızca ~35–40 baz. DADA2 birleştirme için en az 12 baz örtüşme ister; bu yüzden iki okumadan toplam ~25 bazdan fazla kesemezsin. R2'nin kalitesi düşük görünse de onu kısa kesmek bu örnekte okumaların birleşmemesine yol açar.",
      "When choosing cut points you look at this plot together with the amplicon length. The V3–V4 amplicon made with the 341F–805R primers is about 425 bases once primers are removed; after primer removal the reads are ~234 (R1) and ~230 (R2) bases. That's ~464 bases in total, so the overlap is only ~35–40 bases. DADA2 needs at least 12 bases of overlap to merge, so you can't cut more than ~25 bases in total from the two reads. Even though R2's quality looks lower, cutting it short here would stop the reads from merging.") +
    IMG2("16s_r1_content.png", "16s_r1_gc.png", ("Per base sequence content (R1)", "Per base sequence content (R1)"), ("Per sequence GC content (R1)", "Per sequence GC content (R1)"),
         "Solda: ilk 8 konumda tek bir baz %100. Bu, okumaların başında duran primer: <code>CCTACGGG</code>. 9. konumda dört baz birden görünüyor, çünkü primerin o konumu dejenere (<code>N</code>). Primer okumada durduğuna göre analizden önce cutadapt ile kesilmesi gerekir. Sağda: GC dağılımı sivri ve teorik eğriden (mavi) dar. Az sayıda farklı dizi olduğu için amplikon verisinde beklenen bir durum.",
         "Left: a single base is 100% at the first 8 positions. That's the primer at the start of the reads: <code>CCTACGGG</code>. At position 9 all four bases appear, because that position of the primer is degenerate (<code>N</code>). Since the primer is in the reads, it has to be removed with cutadapt before analysis. Right: the GC distribution is spiky and narrower than the theoretical curve (blue). Expected in amplicon data, since there are few distinct sequences.") +
    IMG2("16s_r1_dup.png", "16s_r1_adapter.png", ("Sequence duplication levels", "Sequence duplication levels"), ("Adapter content", "Adapter content"),
         "Solda: tekrarlar ayıklansa okumaların yalnızca %7'si kalırdı; okumaların çoğu yüzlerce ya da binlerce kez tekrarlanıyor. Amplikonda beklenen budur. Sağda: adaptör yok, çünkü amplikon (~465 baz) okumadan (251 baz) uzun. Aşırı temsil edilen dizilerin hepsi de <code>CCTACGGG…</code> ile başlıyor ve kaynağı <em>No Hit</em>: bunlar baskın bakterilerin dizileri. Bir de bu raporda <em>Per tile sequence quality</em> modülü yok: SRA başlıkları değiştirdiği için FastQC tile bilgisini bulamamış.",
         "Left: if duplicates were removed only 7% of reads would remain; most reads repeat hundreds or thousands of times. That's what amplicon data look like. Right: no adapter, because the amplicon (~465 bases) is longer than the read (251 bases). The overrepresented sequences all start with <code>CCTACGGG…</code> and their source is <em>No Hit</em>: they're the sequences of dominant bacteria. Also, this report has no <em>Per tile sequence quality</em> module: SRA replaced the headers, so FastQC found no tile information.") +
    H4("2. Aynı modül, farklı anlam: küçük RNA kütüphanesi", "2. Same module, different meaning: a small-RNA library") +
    fig_heat_real() +
    IMG("srna_adapter.png", "Aynı koşunun <em>Adapter Content</em> grafiği: okumaların yarısından fazlasında adaptör daha 15.–25. bazda başlıyor ve okumanın sonunda oran %90'ın üstünde. DNA parçaları okumadan çok kısa olduğu için okuma kısa sürede adaptöre ulaşıyor. Bir shotgun ya da 16S koşusunda bu görüntü, kütüphanenin çoğunun adaptör dimeri olduğu anlamına gelirdi.",
        "The <em>Adapter Content</em> plot of the same run: in more than half of the reads the adapter already starts at base 15–25, and by the end of the read the share is above 90%. The DNA fragments are much shorter than the read, so the read reaches the adapter quickly. In a shotgun or 16S run this picture would mean most of the library is adapter dimers.") +
    H4("3. Shotgun: ham ve kesilmiş veri", "3. Shotgun: raw and trimmed data") +
    P("Bir shotgun projesinden 9 örneğin ham ve kesilmiş FastQC raporları. Kesim Trimmomatic ile yapılmış ve kesilmiş dosyalarda en kısa okuma 100 baz; buradan <code>MINLEN:100</code> kullanıldığı anlaşılıyor. Okumalar 2×151; aşağıdaki poly-G kuyrukları iki renkli bir Illumina cihazına işaret ediyor. Ham dosyalarda okuma uzunluğu 35–151 arasında; yani sekanslama merkezi adaptörleri zaten kesmiş ve 35 bazdan kısa kalan okumaları <code>N</code> ile doldurmuş (aşırı temsil edilen dizi olarak <code>NNNN…</code> görünüyor).",
      "FastQC reports for 9 samples of a shotgun project, raw and trimmed. Trimming was done with Trimmomatic and the shortest read in the trimmed files is 100 bases, which suggests <code>MINLEN:100</code>. Reads are 2×151; the poly-G tails below point to a two-colour Illumina instrument. In the raw files read length is 35–151, so the sequencing facility already trimmed adapters and filled reads that became shorter than 35 bases with <code>N</code> (they show up as an overrepresented <code>NNNN…</code> sequence).") +
    _ret_table() +
    P("Kesimden sonra kalan çiftlerin oranı %3 ile %41 arasında. Bu kadar büyük bir kayıp, kalite kontrolünün asıl yakalaması gereken şeydir. İki örneğin grafiklerine bakınca neden olduğu anlaşılıyor:",
      "The share of pairs kept after trimming ranges from 3% to 41%. A loss this large is exactly what quality control should catch. The plots of two samples show why:") +
    IMG2("sg_a_length.png", "sg_b_length.png", ("Örnek A (en çok okuma kalan)", "Sample A (most reads kept)"), ("Örnek B (en az okuma kalan)", "Sample B (fewest reads kept)"),
         "Ham verideki okuma uzunluğu dağılımı. A'da en büyük grup tam boy (151 baz) okumalar ve okumaların önemli bir kısmı 100 bazın üstünde; B'de ise okumaların çoğu 35–45 baz. Sekanslama merkezi adaptörü kestiği için okuma uzunluğu burada DNA parçasının uzunluğunu gösteriyor: B'nin kütüphanesi çok kısa parçalardan oluşuyor. <code>MINLEN:100</code> 100 bazdan kısa okumaları attığı için B'nin okumalarının neredeyse tamamı gitti.",
         "Read length distribution in the raw data. In A the largest group is full-length (151-base) reads and a good share of reads is above 100 bases; in B most reads are 35–45 bases. Since the facility trimmed the adapter, read length here reflects the length of the DNA fragment: B's library is made of very short fragments. <code>MINLEN:100</code> drops reads shorter than 100 bases, so almost all of B's reads were lost.") +
    IMG2("sg_b_content_raw.png", "sg_b_content_trim.png", ("Örnek B, ham", "Sample B, raw"), ("Örnek B, kesimden sonra", "Sample B, after trimming"),
         "B'de G oranı okumanın sonuna doğru %80'e çıkıyor. İki renkli cihazlarda sinyal olmayan konumlar G olarak okunur; DNA parçası bitip okuma boşluğa devam edince okumanın sonu <code>GGGG…</code> ile dolar (poly-G). Trimmomatic'in poly-G kesme seçeneği olmadığı için bu kuyruklar kesimden sonra da duruyor (sağda). Kesilmiş dosyada en çok tekrarlanan diziler de adaptör kalıntısı ve ardından gelen <code>GGGGGGG</code>. Karşılaştırma için A'nın grafiği düz.",
         "In B the share of G climbs to 80% toward the end of the read. On two-colour instruments positions with no signal are read as G; when the DNA fragment ends and the read runs on into nothing, the end of the read fills with <code>GGGG…</code> (poly-G). Trimmomatic has no poly-G trimming option, so these tails are still there after trimming (right). The most repeated sequences in the trimmed file are adapter remnants followed by <code>GGGGGGG</code>. For comparison, A's plot is flat.") +
    IMG("sg_a_content.png", "Örnek A, ham veri: ilk ~10 bazdaki dalgalanmadan sonra dört çizgi düz ve birbirine yakın. Shotgun verisinde görmek istediğin budur.",
        "Sample A, raw data: after the wobble over the first ~10 bases the four lines are flat and close together. This is what you want to see in shotgun data.", w=520) +
    P("Bu örnekten çıkan dersler:", "Lessons from this example:") +
    UL([("Kesimden sonra kaç okuma kaldığına mutlaka bak. Ham ve kesilmiş dosyaların okuma sayılarını yan yana koyan bir tablo, MultiQC'de iki raporu birlikte açarak ya da <code>Total Sequences</code> satırlarından hemen çıkarılabilir.", "Always check how many reads survive trimming. A table of read counts for raw and trimmed files is easy to get by opening both reports together in MultiQC, or from the <code>Total Sequences</code> lines."),
        ("<code>MINLEN</code> gibi eşikleri verinin okuma uzunluğu dağılımına bakarak seç. Kısa parçalı kütüphanelerde 100 baz çok yüksek olabilir; 50 gibi bir değer çok daha fazla veriyi tutar. Ama 35–45 bazlık okumaların sınıflandırmadaki değeri de sınırlıdır; bu bir denge kararıdır.", "Choose thresholds like <code>MINLEN</code> by looking at the read length distribution. For short-fragment libraries 100 bases can be too high; a value like 50 keeps much more data. But 35–45-base reads have limited value for classification too; it's a trade-off."),
        ("İki renkli cihazlardan (NovaSeq, NextSeq) gelen veride poly-G kuyruklarını kes: fastp bunu bu cihazların verisinde kendiliğinden yapar (<code>--trim_poly_g</code>).", "Trim poly-G tails in data from two-colour instruments (NovaSeq, NextSeq): fastp does this by default for these instruments (<code>--trim_poly_g</code>)."),
        ("Kesimden sonra FastQC'yi yeniden çalıştır. Burada olduğu gibi, kesilmiş veride ham veride görünmeyen bir sorun (adaptör kalıntısı + poly-G) öne çıkabilir: geriye az okuma kaldığında küçük bir grubun oranı büyür.", "Run FastQC again after trimming. As here, a problem that wasn't visible in the raw data (adapter remnants + poly-G) can come forward in the trimmed data: when few reads remain, a small group's share grows.")]))
