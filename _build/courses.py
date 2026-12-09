"""Bağımsız kurslar / independent courses.
Eski seviye içerikleri (content_a/b/c) parça havuzu olarak kullanılır; burada kurslara bölünür.
"""
import re
from helpers import *
from content_a import LEVELS_A
from content_b import LEVELS_B
from content_c import LEVELS_C
from helpers import QUIZ_DATA

POOL = {}
for lv in LEVELS_A + LEVELS_B + LEVELS_C:
    for p in lv:
        POOL[re.search(r'id="([^"]+)"', p).group(1)] = p

def take(*ids):
    return [POOL[i] for i in ids]

def Q(qid, i):
    return QUIZ_DATA[qid][i]

# ---------------------------------------------------------------- yeni dersler / new lessons
TEXT_MANY = LESSON("t-many", "Çok dosyaya tek komut", "One command, many files",
    P("Birçok araç birden çok dosyayı aynı anda alır. 24 dosyayı tek tek yazmak yerine joker karakter kullan; yazım hatası riski de ortadan kalkar:",
      "Many tools accept several files at once. Instead of typing 24 file names, use a wildcard; it also removes the risk of typos:") +
    CODE("mkdir -p fastqc_reports\nfastqc -t 8 -o fastqc_reports raw/*.fastq.gz      # -t: aynı anda 8 dosya\nmultiqc fastqc_reports -o fastqc_reports           # hepsini tek raporda topla") +
    P("Araç tek dosya alıyorsa döngü kur. Eşleşmesi gereken dosyalar varsa (R1/R2), eksik olanı yakalayan bir kontrol ekle:",
      "If a tool takes one file at a time, loop. When files come in pairs (R1/R2), add a check that catches a missing mate:") +
    CODE('for R1 in raw/*_1.fastq.gz; do\n    s=$(basename "$R1" _1.fastq.gz)\n    R2="raw/${s}_2.fastq.gz"\n    [[ -f "$R2" ]] || { echo "UYARI: $R2 yok, $s atlanıyor" >&2; continue; }\n    echo "işleniyor: $s"\n    # arac "$R1" "$R2" ...\ndone') +
    P("Örnekler birbirinden bağımsızsa döngüyü paralel çalıştırabilirsin. <code>xargs -P 4</code> aynı anda 4 örnek işler:",
      "When samples are independent you can run the loop in parallel. <code>xargs -P 4</code> processes 4 samples at a time:") +
    CODE("ls raw/*_1.fastq.gz | xargs -P 4 -I {} bash -c 's=$(basename {} _1.fastq.gz); echo \"başladı: $s\"; sleep 2'") +
    NOTE("Paralellik × araç başına iş parçacığı, makinedeki çekirdek sayısını (<code>nproc</code>) aşmasın. 4 örnek × 8 iş parçacığı = 32 çekirdek.",
         "Parallel jobs × threads per tool should not exceed the machine's cores (<code>nproc</code>). 4 samples × 8 threads = 32 cores.", "🧮"))

GIT_EX = EX("g_lsfiles", "Git neyi izliyor?", "What is Git tracking?",
    "Bu repo klasöründe Git'in <code>data/16s/</code> altında izlediği (takip ettiği) kaç dosya var?",
    "In this repo, how many files under <code>data/16s/</code> does Git track?",
    "<code>git ls-files</code> Git'in bildiği dosyaları listeler; bir klasör adı verebilirsin.", "<code>git ls-files</code> lists the files Git knows about; you can give it a folder.",
    "git ls-files data/16s | wc -l", ph=("sayı", "number"))

CONDA_SCRIPTS = LESSON("c-scripts", "conda'yı betiklerde ve Slurm işlerinde kullanmak", "Using conda in scripts and Slurm jobs",
    P("Terminalde <code>conda activate</code> çalışır, ama bir betiğin ya da Slurm işinin içinde çoğu zaman <em>\"conda init yapılmamış\"</em> hatası verir. Bunun nedeni betiklerin etkileşimsiz bir kabukta çalışması. Üç güvenilir yol var:",
      "<code>conda activate</code> works in your terminal but often fails inside a script or Slurm job with <em>\"conda not initialised\"</em>, because scripts run in a non-interactive shell. Three reliable options:") +
    CODE('# 1) conda\'nın kabuk fonksiyonunu yükle, sonra activate (önerilen)\nsource "$(conda info --base)/etc/profile.d/conda.sh"\nconda activate emapper\n\n# 2) Etkinleştirmeden, tek komut için\nconda run -n emapper emapper.py --version\n\n# 3) Ortamın tam yolunu kullan\n/arf/scratch/$USER/miniforge3/envs/emapper/bin/emapper.py --version') +
    UL([("Ortamın <code>bin/</code> klasörünü <code>PATH</code>'e eklemek (<code>export PATH=$ENV/bin:$PATH</code>) çoğunlukla çalışır, ama ortamın etkinleştirme betiklerini atlar. Bazı paketler (ör. Java ya da R tabanlılar) bu betiklerle ortam değişkeni ayarlar; tuhaf hatalar görürsen 1. yola geç.", "Prepending the env's <code>bin/</code> to <code>PATH</code> (<code>export PATH=$ENV/bin:$PATH</code>) usually works, but skips the env's activation scripts. Some packages (e.g. Java- or R-based ones) set environment variables there; if you see odd errors, switch to option 1."),
        ("Betiğin başında <code>which arac</code> ve <code>arac --version</code> yazdır. Log'da hangi sürümün çalıştığı kayıt altına girer.", "Print <code>which tool</code> and <code>tool --version</code> at the top of the script. The log then records which version ran."),
        ("Makinende zaten <strong>Miniconda</strong> varsa yeniden kurmak zorunda değilsin, ama Anaconda'nın <code>defaults</code> kanalını kaldır: <code>conda config --remove channels defaults</code>. Yeni kurulumlarda Miniforge3 kullan.", "If you already have <strong>Miniconda</strong> you don't have to reinstall, but remove Anaconda's <code>defaults</code> channel: <code>conda config --remove channels defaults</code>. Use Miniforge3 for new installs."),
        ("TRUBA'da ortamları ev dizini yerine scratch altına kurmak dosya sayısı kotasını (inode) korur: conda ortamları on binlerce küçük dosya içerir.", "On TRUBA, installing envs under scratch rather than home protects your file-count (inode) quota: conda envs contain tens of thousands of small files.")]))

HPC_PACK = LESSON("h-pack", "Bir düğümü dolu kullanmak: çok sayıda küçük iş", "Filling a node: many small tasks",
    P("TRUBA'da en az kaynak isteği büyük (yarım ya da tam düğüm). Yüzlerce küçük dosyan varsa (ör. her biri birkaç dakika süren protein dosyaları) her biri için ayrı iş göndermek hem kuyrukta bekletir hem kaynağı boşa harcar. Bunun yerine <strong>tek bir iş içinde</strong> düğümü paralel görevlerle doldur:",
      "On TRUBA the minimum request is large (half or a full node). With hundreds of small files (e.g. protein files that take a few minutes each), one job per file wastes resources and queue time. Instead, fill the node with parallel tasks <strong>inside one job</strong>:") +
    CODE('#!/bin/bash\n#SBATCH -J paket_is\n#SBATCH -p hamsi\n#SBATCH -A kullanici_adi\n#SBATCH -N 1\n#SBATCH -n 1\n#SBATCH -c 56\n#SBATCH --mem=180G\n#SBATCH --time=10:00:00\n#SBATCH -o logs/%x_%j.out\n\nset -uo pipefail          # -e bilerek yok: bir görev çökerse diğerleri sürsün\n\nPAR=7                                     # aynı anda 7 görev\nCPU_PER=$(( SLURM_CPUS_PER_TASK / PAR ))   # her göreve 8 çekirdek\nexport CPU_PER\n\n# Düğümün yerel diski hızlıdır: geçici dosyaları oraya yaz\nexport TMPDIR=${SLURM_TMPDIR:-/tmp}/$SLURM_JOB_ID\nmkdir -p "$TMPDIR"\n\nrun_one() {\n    local f="$1" bn; bn=$(basename "$f" .faa)\n    [[ -s "results/${bn}.done" ]] && return 0          # biteni atla: iş yeniden başlatılabilir\n    if arac --cpu "$CPU_PER" -i "$f" -o "results/${bn}" > "logs/${bn}.log" 2>&1; then\n        touch "results/${bn}.done"\n    else\n        echo "HATA: $bn" >&2\n    fi\n}\nexport -f run_one\n\nmkdir -p results logs\nfind protein/ -name "*.faa" | sort | xargs -P "$PAR" -I {} bash -c \'run_one "$1"\' _ {}') +
    UL([("<strong>PAR × CPU_PER = istenen çekirdek.</strong> Bellek de paylaşılır: 7 görev × görev başı bellek, <code>--mem</code>'i aşmasın.", "<strong>PAR × CPU_PER = requested cores.</strong> Memory is shared too: 7 tasks × per-task memory must stay under <code>--mem</code>."),
        ("Bitmiş çıktıyı atlayan kontrol, iş süre sınırına takılırsa aynı betiği yeniden göndermeni sağlar; kaldığı yerden devam eder.", "Skipping finished outputs means that if the job hits its time limit you just resubmit the same script and it continues where it stopped."),
        ("<strong><code>set -e</code> yokken</strong> hatayı sen yakalamalısın: yukarıdaki <code>if ... else</code> her görevin sonucunu ayrı ayrı kontrol ediyor. Hata kontrolü olmadan <code>-e</code>'yi kaldırmak, hataların sessizce geçmesine yol açar.", "<strong>Without <code>set -e</code></strong> you must catch errors yourself: the <code>if ... else</code> above checks each task's result. Dropping <code>-e</code> without such checks lets failures pass silently."),
        ("Çok küçük dosyalar varsa onları gruplar hâlinde birleştirip araca toplu ver (ör. 20 dosya bir çağrıda); araç başlatma maliyeti azalır. Çıktıyı sonra dosya adı önekiyle geri ayırırsın.", "With very small files, merge them into batches (e.g. 20 files per call) to cut tool start-up cost, then split the output back by a file-name prefix.")]) +
    NOTE("Bu kalıp Nextflow'un düğüm içinde yaptığının elle yazılmış hâlidir. Adım sayısı artıp akış karmaşıklaşırsa Nextflow'a geçmeyi düşün.",
         "This pattern is a hand-written version of what Nextflow does inside a node. Once the steps multiply and the flow gets complex, consider moving to Nextflow.", "🔀", "lab"))

PY_SETUP = LESSON("p-setup", "Ortam ve editör", "Environment and editor",
    P("Python'u bir conda ortamında tut; paket sürümleri projeye bağlı kalır.", "Keep Python in a conda env so package versions stay tied to the project.") +
    CODE("conda create -n pydata -c conda-forge python=3.12 pandas numpy matplotlib seaborn jupyterlab -y\nconda activate pydata\njupyter lab        # ya da VS Code") +
    UL([("<strong>VS Code</strong> WSL'e ve uzak sunucuya (Remote-SSH) bağlanabilir; uzak sunucudaki (ör. TRUBA) dosyaları kendi bilgisayarındaymış gibi düzenlersin.", "<strong>VS Code</strong> connects to WSL and remote servers (Remote-SSH), so you edit files on a remote server (e.g. TRUBA) as if they were local."),
        ("<strong>JupyterLab</strong> keşif için uygun; bulduğun şeyi sonunda bir <code>.py</code> betiğine taşı.", "<strong>JupyterLab</strong> suits exploration; move what you find into a <code>.py</code> script eventually.")]) +
    NOTE("Alfa ve beta çeşitlilik kavramları <a href='#course-r'>R kursunda</a> anlatılıyor. Bu kursta Python'u tabloları okumak, dönüştürmek ve hızlı hesaplamalar için kullanıyoruz.",
         "Alpha and beta diversity concepts are explained in the <a href='#course-r'>R course</a>. Here we use Python to read, reshape and quickly compute on tables.", "🔗"))

R_SETUP = LESSON("r-setup", "R ortamı ve iyi alışkanlıklar", "The R environment and good habits",
    P("Mikrobiyom istatistiği ve grafikleri için R'da yaygın kullanılan paketler: <strong>DADA2</strong>, <strong>phyloseq</strong>, <strong>vegan</strong>, <strong>microViz</strong> ve <strong>MaAsLin2</strong>. Hepsi conda ile kurulabilir:",
      "Widely used R packages for microbiome statistics and plots: <strong>DADA2</strong>, <strong>phyloseq</strong>, <strong>vegan</strong>, <strong>microViz</strong> and <strong>MaAsLin2</strong>. All install via conda:") +
    CODE("conda create -n rmicro -c conda-forge -c bioconda \\\n    r-base=4.4 r-tidyverse r-vegan bioconductor-phyloseq bioconductor-dada2 bioconductor-maaslin2 -y\n# microViz: R içinde\n# install.packages(\"microViz\", repos = c(davidbarnett = \"https://david-barnett.r-universe.dev\", getOption(\"repos\")))") +
    UL([("<strong>Yolları sabit yazma.</strong> <code>D:\\okul\\...</code> gibi bir yol yalnızca senin bilgisayarında çalışır. Betiğin başında tek bir <code>base_dir</code> tanımla ve onu komut satırından da verilebilir yap: <code>base_dir &lt;- if (length(args)) args[1] else \".\"</code>. Böylece aynı betik başka bir bilgisayarda ve TRUBA'da da çalışır.", "<strong>Don't hard-code paths.</strong> A path like <code>D:\\school\\...</code> works only on your machine. Define one <code>base_dir</code> at the top and let it come from the command line: <code>base_dir &lt;- if (length(args)) args[1] else \".\"</code>. Then the same script runs on another computer and on TRUBA."),
        ("Windows'ta R kullanmak sorun değil; ama DADA2 gibi ağır adımlarda <code>multithread=TRUE</code> Windows'ta çalışmaz. Ağır kısmı WSL'de ya da TRUBA'da, grafik kısmını istediğin yerde yap.", "R on Windows is fine, but <code>multithread=TRUE</code> doesn't work on Windows for heavy steps like DADA2. Run the heavy part in WSL or on TRUBA, and the plotting wherever you like."),
        ("Betiği <code>Rscript analiz.R /veri/yolu</code> ile çalıştırılabilir tut; sonuna <code>sessionInfo()</code> çıktısını bir dosyaya yaz. Paket sürümleri makale için gerekecek.", "Keep the script runnable as <code>Rscript analysis.R /data/path</code> and write <code>sessionInfo()</code> to a file at the end. You'll need package versions for the paper."),
        ("Rastgelelik içeren her adımdan önce (seyreltme, permütasyon testleri) <code>set.seed()</code> kullan.", "Call <code>set.seed()</code> before every step that involves randomness (rarefaction, permutation tests).")]))

S16_OPTIONS = LESSON("s-options", "16S için araç seçenekleri", "Tool options for 16S",
    P("Aynı veriyi farklı araçlarla işlemek mümkün. Aşağıdakilerin hepsi yaygın kullanılıyor; seçim, çalışmanın ihtiyacına ve senin rahat olduğun ortama bağlı. Hangisini kullanırsan kullan, sürümünü ve ayarlarını yöntemler bölümüne yaz.",
      "The same data can be processed with different tools. All of the options below are widely used; the choice depends on the study and on the environment you're comfortable in. Whichever you use, record its version and settings in your methods.") +
    TBL(["Araç", "Ne yapar, ne zaman uygun"], ["Tool", "What it does, when it fits"], [
        ("auto16s", "Nextflow pipeline'ı. Primerleri veriden tanıyıp keser, <code>truncLen</code>, <code>maxEE</code> ve seyreltme derinliğini veriden seçer, DADA2 → SILVA → phyloseq → çeşitlilik → MaAsLin 3 adımlarını çalıştırır ve yöntem metnini içeren bir HTML rapor üretir. Gruplar arası karşılaştırma yapılan standart bir çalışma için az ayarla çalışır.", "A Nextflow pipeline. It detects and removes primers, chooses <code>truncLen</code>, <code>maxEE</code> and rarefaction depth from the data, runs DADA2 → SILVA → phyloseq → diversity → MaAsLin 3, and writes an HTML report with a methods section. Suits a standard group-comparison study with little configuration."),
        ("nf-core/ampliseq", "Topluluk pipeline'ı. Çok sayıda referans veritabanı, 16S dışında 18S/ITS desteği ve QIIME 2 analizleri içerir. Parametre sayısı fazla; esnek ama daha çok ayar ister.", "A community pipeline with many reference databases, 18S/ITS support besides 16S, and QIIME 2 analyses. Many parameters: flexible, but needs more configuration."),
        ("QIIME 2", "Komut satırından adım adım çalışılan bir ekosistem. Denoising için DADA2 ya da Deblur eklentileri var; her çıktı (.qza) hangi komutla üretildiğinin kaydını taşır.", "A command-line ecosystem you run step by step. It offers DADA2 or Deblur for denoising, and every output (.qza) carries a record of the command that produced it."),
        ("DADA2 (R'da elle)", "Her adımı kendin yazarsın; en çok kontrolü verir ve yöntemi öğrenmek için iyidir. Aşağıdaki derste anlatılıyor.", "You write every step yourself; most control, and good for learning the method. Covered in the next lesson."),
        ("FastQC / MultiQC", "Ham okumaların kalite raporu. Hangi yolu seçersen seç ilk adım olarak çalıştırılır.", "Quality reports for raw reads. Run first whichever route you choose."),
        ("cutadapt", "Primer ve adaptörleri dizisine göre keser.", "Removes primers and adapters by sequence."),
        ("fastp", "Adaptör ve kalite kesimi yapar, eşli okumaları birleştirebilir, HTML rapor verir. Shotgun verisinde sık kullanılır. 16S'te DADA2 ile birlikte kullanılacaksa aşağıdaki notlara bak.", "Trims adapters and low-quality ends, can merge read pairs and writes an HTML report. Common for shotgun data. If you combine it with DADA2 for 16S, see the notes below.")])
)

S16_AUTO = LESSON("s-auto16s", "auto16s ile çalıştırmak", "Running auto16s",
    P("<a href='https://github.com/ozlemsagiroglu/auto16s' target='_blank'>auto16s</a> eşli uçlu (paired-end) 16S okumalarını alıp çeşitlilik istatistiklerine, diferansiyel bolluk sonuçlarına ve bir rapora kadar götürür. Tek zorunlu girdi bir örnek tablosu (samplesheet). Nextflow (25.04 ya da üstü) ve Docker, Apptainer/Singularity ya da conda'dan biri gerekiyor.",
      "<a href='https://github.com/ozlemsagiroglu/auto16s' target='_blank'>auto16s</a> takes paired-end 16S reads to diversity statistics, differential abundance results and a report. The only required input is a samplesheet. It needs Nextflow (25.04 or later) and one of Docker, Apptainer/Singularity or conda.") +
    CODE("# 1) Kurulumu küçük test verisiyle dene (birkaç dakika)\nnextflow run ozlemsagiroglu/auto16s -profile test,docker        # ya da test,singularity / test,conda\n\n# 2) FASTQ klasöründen örnek tablosunu oluştur, sonra group sütununu doldur\nnextflow run ozlemsagiroglu/auto16s --input raw/\n\n# 3) Asıl analiz\nnextflow run ozlemsagiroglu/auto16s -profile docker --input samplesheet.csv --outdir results\n\n# Belirli bir sürümle çalıştırmak ve kaldığı yerden devam etmek için\nnextflow run ozlemsagiroglu/auto16s -r v0.6.0 -profile docker --input samplesheet.csv -resume") +
    UL([("Örnek tablosu <code>sample,fastq_1,fastq_2,group</code> sütunlarını içerir; başka sütunlar (yaş, cinsiyet) phyloseq nesnesinde saklanır. Grup adları büyük/küçük harfe duyarlıdır: <code>Control</code> ile <code>control</code> iki ayrı grup sayılır.", "The samplesheet has the columns <code>sample,fastq_1,fastq_2,group</code>; extra columns (age, sex) are kept in the phyloseq object. Group names are case-sensitive: <code>Control</code> and <code>control</code> count as two groups."),
        ("TRUBA gibi Docker olmayan sistemlerde <code>-profile singularity</code> ya da <code>-profile apptainer</code> kullanılır.", "On systems without Docker, such as TRUBA, use <code>-profile singularity</code> or <code>-profile apptainer</code>."),
        ("Sonuçlar: <code>results/report/auto16s_report.html</code> (örnekler, yöntemler, bulgular) ve <code>results/multiqc/multiqc_report.html</code> (kalite kontrolü). Raporda önce \"DADA2 summary and warnings\" tablosuna bak.", "Results: <code>results/report/auto16s_report.html</code> (samples, methods, findings) and <code>results/multiqc/multiqc_report.html</code> (quality control). Check the \"DADA2 summary and warnings\" table first.")]) +
    NOTE("Ayrıntılı parametreler, istatistikler ve iki değişkenli tasarımlar (ör. hastalık ve cinsiyet) için reponun README dosyasına bak.",
         "For parameters, statistics and two-variable designs (e.g. disease and sex), see the repository README.", "📘"))

S16_LAB = LESSON("s-labflow", "DADA2'yi R'da adım adım çalıştırmak", "Running DADA2 step by step in R",
    P("Pipeline'ların içinde ne olduğunu anlamak için DADA2'yi bir kez elle çalıştırmak faydalı. Primerler cutadapt ile kesildikten sonra eşli okumalar ayrı ayrı filtrelenir ve denoise edilir; birleştirme bunlardan sonra yapılır.",
      "Running DADA2 by hand once helps you understand what the pipelines do. After primers are removed with cutadapt, the paired reads are filtered and denoised separately; merging comes afterwards.") +
    CODE('library(dada2); library(phyloseq)\nset.seed(123)\n\nfnFs <- sort(list.files(path, "_R1.fastq.gz$", full.names = TRUE))   # cutadapt çıktısı\nfnRs <- sort(list.files(path, "_R2.fastq.gz$", full.names = TRUE))\nsn   <- sub("_R1.fastq.gz$", "", basename(fnFs))\nfiltFs <- file.path(path, "filt", paste0(sn, "_F.fq.gz"))\nfiltRs <- file.path(path, "filt", paste0(sn, "_R.fq.gz"))\n\nplotQualityProfile(fnFs[1:2]); plotQualityProfile(fnRs[1:2])   # truncLen\'i buradan seç\nout <- filterAndTrim(fnFs, filtFs, fnRs, filtRs,\n                     truncLen = c(240, 160),   # örtüşme kalmalı\n                     maxEE = c(2, 2), truncQ = 2, maxN = 0,\n                     rm.phix = TRUE, compress = TRUE, multithread = TRUE)\n\nerrF <- learnErrors(filtFs, multithread = TRUE)\nerrR <- learnErrors(filtRs, multithread = TRUE)\ndadaFs <- dada(filtFs, err = errF, multithread = TRUE)\ndadaRs <- dada(filtRs, err = errR, multithread = TRUE)\nmergers <- mergePairs(dadaFs, filtFs, dadaRs, filtRs)\nseqtab  <- removeBimeraDenovo(makeSequenceTable(mergers), method = "consensus", multithread = TRUE)\ntaxa    <- assignTaxonomy(seqtab, "silva_nr99_v138.2_toGenus_trainset.fa.gz", multithread = TRUE)\n\nps <- phyloseq(otu_table(seqtab, taxa_are_rows = FALSE), tax_table(taxa), sample_data(meta))') +
    P("Sonraki adımlar phyloseq nesnesi üzerinden yürür: organel ve kontaminant filtresi, seyreltme eğrileri, alfa çeşitlilik, Bray-Curtis ile PERMANOVA ve <code>betadisper</code>, diferansiyel bolluk (ör. MaAsLin). Her adımda kaç okuma kaldığını bir <code>track</code> tablosunda raporla.",
      "Later steps run on the phyloseq object: organelle and contaminant filtering, rarefaction curves, alpha diversity, Bray-Curtis with PERMANOVA and <code>betadisper</code>, differential abundance (e.g. MaAsLin). Report how many reads remain at each step in a <code>track</code> table.") +
    NOTE("Primerlerin okumalarda kalıp kalmadığından emin değilsen ilk birkaç bin okumanın başına bak: primerin korunmuş kısmı (ör. 515F için <code>GCCGCGGTAA</code>) okumaların büyük çoğunluğunda geçiyorsa primerler hâlâ yerindedir.",
         "If you're unsure whether primers are still in the reads, look at the start of the first few thousand reads: if the primer's conserved part (e.g. <code>GCCGCGGTAA</code> for 515F) appears in most of them, the primers are still there.", "🔎"))

S16_PITFALLS = LESSON("s-pitfalls", "Ön işlemede dikkat edilecekler", "Things to watch in preprocessing",
    P("Aşağıdakiler kesin kurallar değil; bir analizi kurarken ya da eski bir analizi gözden geçirirken sorulacak sorular. Hangi kararı verirsen ver, gerekçesini yöntemlere yaz.",
      "These aren't hard rules; they're questions to ask when setting up an analysis or reviewing an old one. Whatever you decide, give the reason in your methods.") +
    TBL(["Konu", "Not"], ["Topic", "Note"], [
        ("Okumaları denoising'den önce birleştirmek", "DADA2 hata modelini kalite skorlarından öğrenir. FLASH, fastp ya da vsearch ile birleştirilen okumalarda örtüşen bölgenin kalite skorları yeniden hesaplanır ve DADA2 geliştiricileri bu durumda doğruluğun düştüğünü belirtiyor. DADA2 kullanılacaksa R1 ve R2'yi ayrı vermek ve <code>mergePairs</code> ile sonra birleştirmek önerilir. Birleştirilmiş okumalarla çalışmak gerekiyorsa QIIME 2'deki Deblur gibi kalite skorunu kullanmayan bir yöntem daha uygun olabilir.", "DADA2 learns its error model from quality scores. When reads are merged with FLASH, fastp or vsearch, the overlap's quality scores are recalculated, and the DADA2 developers report lower accuracy in that case. With DADA2, giving R1 and R2 separately and merging later with <code>mergePairs</code> is recommended. If you need to work with merged reads, a method that ignores quality scores, such as Deblur in QIIME 2, may fit better."),
        ("DADA2'den önce kalite kesimi", "Trimmomatic ya da fastp ile kalite kesimi okumaları farklı uzunluklara getirir. DADA2 bu işi kendi filtresiyle (<code>truncLen</code>, <code>maxEE</code>) yapar. Adaptör ve primer kesimi ise ayrı bir konu ve gereklidir.", "Quality trimming with Trimmomatic or fastp leaves reads at different lengths. DADA2 does this with its own filter (<code>truncLen</code>, <code>maxEE</code>). Adapter and primer removal is a separate matter and is needed."),
        ("Filtre ayarları", "<code>maxEE = Inf</code> ve <code>truncQ = 0</code> kalite filtresini fiilen kapatır. Sık kullanılan bir başlangıç değeri <code>maxEE = c(2, 2)</code>.", "<code>maxEE = Inf</code> and <code>truncQ = 0</code> effectively switch quality filtering off. A common starting point is <code>maxEE = c(2, 2)</code>."),
        ("Primer kesimi", "Başlangıçtan sabit sayıda baz kesmek (ör. <code>HEADCROP:5</code>) primerin tamamını çıkarmayabilir; çoğu 16S primeri 17–20 baz. Primerleri dizisine göre kesen bir araç (cutadapt, auto16s'in primer adımı) kullanıp sonucu kontrol et.", "Cutting a fixed number of bases from the start (e.g. <code>HEADCROP:5</code>) may not remove the whole primer; most 16S primers are 17–20 bases. Use a tool that removes primers by sequence (cutadapt, auto16s's primer step) and check the result."),
        ("Seyreltme derinliği", "Derinlik en düşük örneğe göre seçilirse tek bir zayıf örnek tüm veriyi o seviyeye indirir. Seyreltme eğrilerine bakıp bir eşik belirlemek ve dışarıda kalan örnekleri raporlamak bir seçenek.", "If depth is set by the smallest sample, one weak sample pulls all data down to its level. One option is to choose a threshold from the rarefaction curves and report the samples left out."),
        ("Diferansiyel bolluk", "Yöntemler (MaAsLin, ANCOM-BC2, ALDEx2) farklı sonuçlar verebilir. Önemli bulguları ikinci bir yöntemle kontrol etmek güveni artırır.", "Methods (MaAsLin, ANCOM-BC2, ALDEx2) can disagree. Checking key findings with a second method adds confidence.")]))

HPC_MODULES = LESSON("h-modules", "TRUBA'da yazılım: önce modüllere bak", "Software on TRUBA: check the modules first",
    P("Bir aracı kendin kurmadan önce kümede hazır kurulu olup olmadığına bak. Kümelerde yazılımlar <strong>modül</strong> olarak sunulur; modülü yüklemek, aracı o oturum için kullanılabilir hâle getirir. Modül adları kümeden kümeye değişir; TRUBA'da <code>apps/ARAÇ/SÜRÜM</code> biçimindeki adlar yaygın. Örneğin Nextflow'un ihtiyaç duyduğu Java için <code>module load apps/java/17</code>.",
      "Before installing a tool yourself, check whether the cluster already has it. Clusters offer software as <strong>modules</strong>; loading one makes the tool available for that session. Module names vary between clusters; on TRUBA names like <code>apps/TOOL/VERSION</code> are common, e.g. <code>module load apps/java/17</code> for the Java that Nextflow needs.") +
    CT([("module avail", "Tüm modüller (uzun liste)", "All modules (long list)"),
        ("module -t avail 2>&1 | grep -i samtools", "Adında samtools geçenler, satır başına bir tane", "Those containing samtools, one per line"),
        ("module spider samtools", "Ayrıntılı arama (yalnızca Lmod kullanan kümelerde)", "Detailed search (only on clusters using Lmod)"),
        ("module show apps/samtools/1.21", "Modül neleri değiştiriyor? (PATH, ortam değişkenleri)", "What does the module change? (PATH, environment variables)"),
        ("module load apps/samtools/1.21", "Modülü yükle", "Load the module"),
        ("module list", "Yüklü modüller", "Loaded modules"),
        ("module purge", "Hepsini boşalt", "Unload everything")]) +
    P("<code>module avail</code> çıktısını <code>2>&1</code> ile yönlendirmek gerekebilir, çünkü bazı sistemler listeyi hata akışına (stderr) yazar. Sürümleri sıralarken <code>sort -V</code> kullan: düz <code>sort</code> 1.9'u 1.21'den sonra koyar.",
      "You may need to redirect <code>module avail</code> with <code>2>&1</code>, because some systems print the list to stderr. When sorting versions use <code>sort -V</code>: plain <code>sort</code> puts 1.9 after 1.21.") +
    H4("Betikte kontrol", "Checking in a script") +
    P("Slurm betiğinde modülü yükledikten sonra aracın gerçekten bulunduğunu kontrol et. Modül yoksa iş saatlerce kuyrukta bekledikten sonra ilk satırda çökmesin, hemen anlaşılır bir mesajla dursun:",
      "In a Slurm script, check that the tool is really available after loading the module. If the module is missing, the job should stop at once with a clear message rather than crash on its first line after hours in the queue:") +
    CODE('module purge\nmodule load apps/samtools/1.21 || { echo "HATA: samtools modülü yüklenemedi" >&2; exit 1; }\ncommand -v samtools >/dev/null || { echo "HATA: samtools bulunamadı" >&2; exit 1; }\nsamtools --version | head -1      # log\'a sürümü yaz') +
    P("Modül yoksa ya da sürümü uygun değilse sırayla şunlara bak: BioContainers'tan bir Apptainer imajı (Konteynerler kursu), o da olmazsa scratch altına kurulmuş bir conda ortamı (conda kursu). Örnek Slurm betikleri için <code>/arf/sw/scripts</code> dizinine de bakabilirsin.",
      "If there's no module, or not the right version, try in order: an Apptainer image from BioContainers (Containers course), then a conda environment installed under scratch (conda course). Example Slurm scripts are also available under <code>/arf/sw/scripts</code>."))

HPC_MOD_EX = EX("h_module", "En yeni sürüm hangisi?", "Which is the newest version?",
    "<code>data/hpc/module_avail.txt</code> bir kümedeki <code>module -t avail</code> çıktısından bir örnek. Listede samtools'un <strong>en yeni</strong> sürümü hangisi? Yalnızca sürüm numarasını yaz (ör. <code>1.10</code>).",
    "<code>data/hpc/module_avail.txt</code> is a sample of <code>module -t avail</code> output from a cluster. What is the <strong>newest</strong> samtools version in it? Give only the version number (e.g. <code>1.10</code>).",
    "Düz <code>sort</code> sürüm numaralarını yanlış sıralar. <code>sort</code>'un sürüm sıralaması yapan bir seçeneği var.", "Plain <code>sort</code> orders version numbers wrongly. <code>sort</code> has an option for version sorting.",
    "grep samtools data/hpc/module_avail.txt | sort -V | tail -n 1", ph=("sürüm", "version"))

SHOT_OPTIONS = LESSON("sh-options", "Shotgun için araç seçenekleri", "Tool options for shotgun",
    P("Shotgun analizinde de aynı adım için birden fazla yaygın araç var. Hangi pipeline'ı ya da aracı seçersen seç, sürümlerini ve kullandığın veritabanlarının sürümlerini yöntemlere yaz.",
      "Shotgun analysis also has several common tools for each step. Whichever pipeline or tool you choose, record its version and the versions of the databases you used in your methods.") +
    TBL(["Araç", "Ne yapar, ne zaman uygun"], ["Tool", "What it does, when it fits"], [
        ("autoshotgun", "Nextflow pipeline'ı. Trimmomatic → minimap2 ile host temizleme → MetaPhlAn 4 ve HUMAnN 3 → metaSPAdes → MetaBAT2, MaxBin2, CONCOCT ve DAS Tool ile binning → CheckM2, GTDB-Tk, dRep, CoverM → AMRFinderPlus, CARD ve geNomad. TRUBA için hazır bir profili var. Gruplar arası istatistik yapmaz; tabloları üretir.", "A Nextflow pipeline: Trimmomatic → host removal with minimap2 → MetaPhlAn 4 and HUMAnN 3 → metaSPAdes → binning with MetaBAT2, MaxBin2, CONCOCT and DAS Tool → CheckM2, GTDB-Tk, dRep, CoverM → AMRFinderPlus, CARD and geNomad. It has a ready TRUBA profile. It produces tables but no between-group statistics."),
        ("nf-core/taxprofiler", "Taksonomik profillemeye odaklanır; Kraken2/Bracken, MetaPhlAn ve başka araçları aynı veride paralel çalıştırıp tabloları ortak bir biçime getirir.", "Focuses on taxonomic profiling; runs Kraken2/Bracken, MetaPhlAn and other tools on the same data in parallel and brings the tables into a common format."),
        ("nf-core/mag", "Assembly, binning ve MAG kalite/sınıflandırma adımlarına odaklanır.", "Focuses on assembly, binning and MAG quality/classification."),
        ("MetaPhlAn + HUMAnN (bioBakery)", "Okuma tabanlı tür ve fonksiyon profili. Ayrı ayrı da çalıştırılabilir; iki aracın veritabanı sürümlerinin birbiriyle uyumlu olması gerekir.", "Read-based species and functional profiles. Can be run on their own; the database versions of the two tools must match."),
        ("Kraken2 + Bracken", "k-mer tabanlı hızlı sınıflandırma ve tür düzeyinde bolluk tahmini. Veritabanı boyutu kadar bellek ister.", "Fast k-mer classification and species-level abundance estimates. Needs as much memory as the database size."),
        ("fastp / Trimmomatic", "Adaptör ve kalite kesimi. Shotgun verisinde ikisi de yaygın.", "Adapter and quality trimming. Both are common for shotgun data."),
        ("Bowtie2 / minimap2", "Host okumalarını referans genoma hizalayıp ayırmak için. minimap2 insan genomu gibi büyük referanslarda daha hızlıdır.", "Align reads to the host genome to separate host reads. minimap2 is faster on large references such as the human genome."),
        ("MEGAHIT / metaSPAdes", "Assembly. MEGAHIT daha az bellek ister; metaSPAdes genelde daha uzun contig verir ama bellek ihtiyacı örnek karmaşıklığıyla artar.", "Assembly. MEGAHIT needs less memory; metaSPAdes usually gives longer contigs but its memory use grows with sample complexity.")]))

SHOT_AUTO = LESSON("sh-autoshotgun", "autoshotgun ile çalıştırmak", "Running autoshotgun",
    P("<a href='https://github.com/gulfenelifbagci/autoshotgun' target='_blank'>autoshotgun</a> eşli uçlu Illumina okumalarından tür ve fonksiyon profillerine, kalitesi kontrol edilmiş MAG'lere ve antimikrobiyal direnç genlerine kadar gider. Girdi olarak bir örnek tablosu ve veritabanı yolları verilir; yolu verilmeyen veritabanının adımı atlanır.",
      "<a href='https://github.com/gulfenelifbagci/autoshotgun' target='_blank'>autoshotgun</a> goes from paired-end Illumina reads to species and functional profiles, quality-checked MAGs and antimicrobial resistance genes. You give it a samplesheet and database paths; a step whose database isn't given is skipped.") +
    CODE("git clone https://github.com/gulfenelifbagci/autoshotgun.git\ncd autoshotgun\n\n# 1) FASTQ klasöründen örnek tablosu taslağı (R1/R2'yi adlarından eşler, samplesheet.csv yazar ve durur)\nnextflow run main.nf --input /yol/fastq/\n\n# 2) Tabloyu kontrol et; aynı örneğin farklı koşuları aynı sample adını almalı. Sonra:\nnextflow run main.nf -profile singularity \\\n    --input samplesheet.csv --outdir results \\\n    --host_fasta db/GRCh38.fa.gz \\\n    --metaphlan_db db/metaphlan --humann_nucleotide_db db/humann/chocophlan \\\n    --humann_protein_db db/humann/uniref --humann_utility_db db/humann/utility_mapping \\\n    --checkm2_db db/checkm2/uniref100.KO.1.dmnd --gtdbtk_db db/gtdbtk") +
    UL([("Veritabanlarının nasıl indirileceği reponun <code>docs/databases.md</code> dosyasında. Bazıları onlarca GB; indirmeden önce disk ve kota durumuna bak.", "How to download each database is in the repo's <code>docs/databases.md</code>. Some are tens of GB; check disk space and quota first."),
        ("Yalnızca okuma tabanlı analiz için <code>--skip_assembly</code>, host içermeyen örnekler için <code>--skip_host_removal</code> kullanılır.", "Use <code>--skip_assembly</code> for read-based analysis only, and <code>--skip_host_removal</code> for samples without a host."),
        ("Ana sonuç tablosu <code>results/summary/mag_catalog.tsv</code>: her MAG için kalite, GTDB taksonomisi, tür kümesi ve direnç genleri.", "The main result table is <code>results/summary/mag_catalog.tsv</code>: quality, GTDB taxonomy, species cluster and resistance genes for each MAG.")]) +
    H4("TRUBA'da", "On TRUBA") +
    CODE("screen -S autoshotgun          # Nextflow iş gönderip bekler; oturum kapansa da çalışsın\nmodule load apps/java/17       # Nextflow için Java 17+\nnextflow run main.nf -profile truba,singularity --input samplesheet.csv --truba_queue hamsi ...") +
    P("Pipeline'ın TRUBA profili her işi 56 çekirdekle gönderir (hamsi bunu istiyor), belleği çekirdek başına ister ve konteyner önbelleğini <code>/arf/scratch/$USER</code> altına koyar. <code>debug</code> kuyruğu 4 saatle sınırlı olduğu için uzun işler <code>--truba_queue hamsi</code> ile gönderilir.",
      "The pipeline's TRUBA profile submits every job with 56 cores (hamsi requires it), requests memory per CPU and keeps the container cache under <code>/arf/scratch/$USER</code>. Because <code>debug</code> is limited to 4 hours, long jobs go to <code>--truba_queue hamsi</code>."))

SHOT_NOTES = LESSON("sh-notes", "Shotgun'da dikkat edilecekler", "Things to watch in shotgun",
    TBL(["Konu", "Not"], ["Topic", "Note"], [
        ("Veritabanı sürümleri", "HUMAnN, MetaPhlAn'ın ürettiği profili kullanır ve ChocoPhlAn dosyaları belirli bir MetaPhlAn veritabanından üretilir. Sürümler uyuşmazsa HUMAnN'ın taksonomik adımı bozulur.", "HUMAnN builds on the MetaPhlAn profile, and its ChocoPhlAn files are built from a specific MetaPhlAn database. Mismatched versions break HUMAnN's taxonomic step."),
        ("Host temizleme", "Bir çiftin yalnızca bir okuması host'a hizalanıyorsa diğeri de host kökenli olabilir. Çiftin ikisini birlikte atmak, host parçasının eş okuma üzerinden sızmasını önler.", "If only one read of a pair aligns to the host, its mate may be host-derived too. Dropping both reads keeps host fragments from leaking through the mate."),
        ("Örnek başına ya da birleşik assembly", "Örnek başına assembly suş farklılıklarını ayrı tutar; birleşik (co-)assembly az okumalı örneklerde daha uzun contig verebilir ama suşları tek bir parçalı diziye karıştırabilir.", "Per-sample assembly keeps strain variation apart; co-assembly can give longer contigs for shallow samples but may merge strains into one fragmented consensus."),
        ("MAG kalitesi", "MIMAG standardı: yüksek kalite için tamlık &gt; %90 ve kontaminasyon &lt; %5, orta kalite için ≥ %50 ve &lt; %10. Tam MIMAG yüksek kalite tanımı rRNA ve tRNA genlerini de ister.", "MIMAG standard: high quality means completeness &gt; 90% and contamination &lt; 5%, medium quality ≥ 50% and &lt; 10%. The full MIMAG high-quality definition also requires rRNA and tRNA genes."),
        ("İstatistik", "Pipeline'lar bolluk tablolarını üretir; gruplar arası karşılaştırma çalışma tasarımına göre sonradan, R'da yapılır (R ile mikrobiyom kursu).", "Pipelines produce abundance tables; group comparisons are done afterwards in R, according to the study design (Microbiome statistics in R course).")]))

RESOURCES = '''<div class="resources" id="resources"><div class="eyebrow">''' + T("Kaynaklar", "Resources") + '''</div>''' + UL([
    ("<a href='https://benjjneb.github.io/dada2/tutorial.html' target='_blank'>DADA2 tutorial</a> ve <a href='https://benjjneb.github.io/dada2/faq.html' target='_blank'>SSS</a>", "<a href='https://benjjneb.github.io/dada2/tutorial.html' target='_blank'>DADA2 tutorial</a> and <a href='https://benjjneb.github.io/dada2/faq.html' target='_blank'>FAQ</a>"),
    ("<a href='https://docs.qiime2.org' target='_blank'>QIIME 2 belgeleri</a> ve forumu", "<a href='https://docs.qiime2.org' target='_blank'>QIIME 2 docs</a> and forum"),
    ("<a href='https://nf-co.re/ampliseq' target='_blank'>nf-core/ampliseq</a>, <a href='https://nf-co.re/taxprofiler' target='_blank'>taxprofiler</a>, <a href='https://nf-co.re/mag' target='_blank'>mag</a>", "<a href='https://nf-co.re/ampliseq' target='_blank'>nf-core/ampliseq</a>, <a href='https://nf-co.re/taxprofiler' target='_blank'>taxprofiler</a>, <a href='https://nf-co.re/mag' target='_blank'>mag</a>"),
    ("<a href='https://training.nextflow.io' target='_blank'>training.nextflow.io</a>: resmî Nextflow eğitimi", "<a href='https://training.nextflow.io' target='_blank'>training.nextflow.io</a>: official Nextflow training"),
    ("<a href='https://github.com/biobakery/biobakery/wiki' target='_blank'>bioBakery wiki</a>: MetaPhlAn, HUMAnN, MaAsLin", "<a href='https://github.com/biobakery/biobakery/wiki' target='_blank'>bioBakery wiki</a>: MetaPhlAn, HUMAnN, MaAsLin"),
    ("<a href='https://david-barnett.github.io/microViz/' target='_blank'>microViz</a>: phyloseq için görselleştirme", "<a href='https://david-barnett.github.io/microViz/' target='_blank'>microViz</a>: visualisation for phyloseq"),
    ("<a href='https://linuxcommand.org/tlcl.php' target='_blank'>The Linux Command Line</a> (ücretsiz kitap)", "<a href='https://linuxcommand.org/tlcl.php' target='_blank'>The Linux Command Line</a> (free book)"),
    ("<a href='https://docs.truba.gov.tr' target='_blank'>TRUBA kullanıcı belgeleri</a>", "<a href='https://docs.truba.gov.tr' target='_blank'>TRUBA user docs</a>")]) + "</div>"

# ---------------------------------------------------------------- yeni sınav soruları / new quiz questions
NQ = {
 "fastqc": ("24 FASTQ dosyası için FastQC çalıştıracaksın. En iyisi?", "You'll run FastQC on 24 FASTQ files. Best option?",
   [("24 dosya adını elle yazmak", "Typing all 24 file names"), ("<code>fastqc -t 8 -o qc raw/*.fastq.gz</code>", "<code>fastqc -t 8 -o qc raw/*.fastq.gz</code>"), ("24 ayrı terminal açmak", "Opening 24 terminals")], 1,
   "Joker karakter hem kısa hem hatasız; <code>-t</code> dosyaları paralel işler.", "A wildcard is short and typo-free; <code>-t</code> processes files in parallel."),
 "gitpull": ("Paylaşılan bir repoda çalışmaya başlamadan önce ilk komut?", "First command before you start working in a shared repo?",
   [("git push", "git push"), ("git pull", "git pull"), ("git reset", "git reset")], 1,
   "Önce başkalarının değişikliklerini al; çakışmaları azaltır.", "Get others' changes first; it reduces conflicts."),
 "gitbig": ("Yanlışlıkla 2 GB'lık bir BAM dosyasını commit'ledin ama henüz push etmedin. Ne yaparsın?", "You accidentally committed a 2 GB BAM file but haven't pushed yet. What do you do?",
   [("Hemen push ederim, sonra silerim", "Push now, delete later"), ("<code>git reset HEAD~1</code> ile commit'i geri alır, dosyayı <code>.gitignore</code>'a eklerim", "Undo the commit with <code>git reset HEAD~1</code> and add the file to <code>.gitignore</code>"), ("Repoyu silerim", "Delete the repo")], 1,
   "Push edilmemiş commit yerelde kolayca geri alınır. Push edilse geçmişte kalırdı.", "An unpushed commit is easy to undo locally. Once pushed it would stay in history."),
 "condaslurm": ("Slurm betiğinde <code>conda activate env</code> 'conda init' hatası veriyor. Doğru çözüm?", "In a Slurm script, <code>conda activate env</code> fails with a 'conda init' error. Right fix?",
   [("<code>source \"$(conda info --base)/etc/profile.d/conda.sh\"</code> sonra <code>conda activate env</code>", "<code>source \"$(conda info --base)/etc/profile.d/conda.sh\"</code> then <code>conda activate env</code>"), ("Aracı base ortamına kurmak", "Install the tool into base"), ("sudo ile çalıştırmak", "Run with sudo")], 0,
   "Etkileşimsiz kabukta conda'nın kabuk fonksiyonu yüklü değildir; önce yüklenir.", "In a non-interactive shell conda's shell function isn't loaded; load it first."),
 "biocont": ("quay.io/biocontainers'tan bir imaj çekerken etiket olarak ne yazarsın?", "What tag do you use when pulling from quay.io/biocontainers?",
   [("<code>latest</code>", "<code>latest</code>"), ("Sürüm ve build içeren tam etiket, ör. <code>2.14.0--hb192632_0</code>", "The full version+build tag, e.g. <code>2.14.0--hb192632_0</code>"), ("Etiket yazmam", "No tag")], 1,
   "BioContainers'ta latest etiketi yoktur; tam etiket aynı zamanda sürümü sabitler.", "BioContainers has no latest tag; the full tag also pins the version."),
 "pack": ("TRUBA'da her biri tek çekirdekle 3 dakika süren 500 dosyan var. En verimli yol?", "On TRUBA you have 500 files, each taking 3 minutes on one core. Most efficient approach?",
   [("500 ayrı sbatch işi", "500 separate sbatch jobs"), ("Tek bir işte düğümü <code>xargs -P</code> ile paralel görevlerle doldurmak", "One job that fills the node with parallel tasks via <code>xargs -P</code>"), ("Giriş sunucusunda döngü", "A loop on the login node")], 1,
   "En az istek yarım/tam düğüm olduğu için küçük işleri tek işte paketlemek hem kuyruk hem kaynak açısından verimli.", "Since the minimum request is half/full node, packing small tasks into one job saves both queue time and resources."),
 "pyrel": ("pandas'ta <code>counts / counts.sum()</code> (satırlar ASV, sütunlar örnek) ne üretir?", "In pandas, what does <code>counts / counts.sum()</code> (rows ASVs, columns samples) produce?",
   [("Her sütunun toplamı 1 olan göreli bolluk tablosu", "A relative abundance table where each column sums to 1"), ("Her satırın toplamı 1 olan tablo", "A table where each row sums to 1"), ("Hata", "An error")], 0,
   "<code>sum()</code> varsayılan olarak sütun toplamı verir; bölme sütun bazında hizalanır.", "<code>sum()</code> defaults to column sums; division aligns by column."),
 "pyzero": ("Shannon hesaplarken neden sıfır bolluktaki ASV'leri atarız?", "Why drop zero-abundance ASVs when computing Shannon?",
   [("ln(0) tanımsız; zaten 0·ln(0) katkısı 0 kabul edilir", "ln(0) is undefined; the 0·ln(0) contribution is taken as 0 anyway"), ("Sonucu büyütmek için", "To make the result bigger"), ("Gerek yok", "No need")], 0,
   "Sıfırları atmak sonucu değiştirmez, sadece NaN'ı önler.", "Dropping zeros doesn't change the result; it just avoids NaN."),
 "flash": ("DADA2 kullanacaksan okumaları önceden FLASH ile birleştirmenin sakıncası ne?", "If you'll use DADA2, what's the drawback of merging reads with FLASH beforehand?",
   [("Sakıncası yok", "None"), ("Birleştirme kalite skorlarını yeniden hesaplar; DADA2'nin hata modeli bu skorlara dayanır", "Merging recalculates quality scores, which DADA2's error model relies on"), ("FLASH yavaştır", "FLASH is slow")], 1,
   "DADA2 ile R1/R2'yi ayrı vermek önerilir. Birleştirilmiş okumalarla Deblur gibi kalite skorunu kullanmayan yöntemler daha uygun olabilir.", "With DADA2, giving R1/R2 separately is recommended. For merged reads, methods that ignore quality scores, such as Deblur, may fit better."),
 "module": ("TRUBA'da samtools kullanacaksın. İlk adım?", "You need samtools on TRUBA. First step?",
   [("Hemen conda ile kurmak", "Install it with conda right away"), ("<code>module -t avail 2>&1 | grep -i samtools</code> ile hazır modül olup olmadığına bakmak", "Check for a ready module with <code>module -t avail 2>&1 | grep -i samtools</code>"), ("Kaynak koddan derlemek", "Compile it from source")], 1,
   "Hazır modül varsa kurulum gerekmez; yoksa konteyner ya da conda'ya geçilir.", "If a module exists nothing needs installing; otherwise move on to a container or conda."),
 "maxee": ("<code>filterAndTrim(..., maxEE = Inf, truncQ = 0)</code> ne yapar?", "What does <code>filterAndTrim(..., maxEE = Inf, truncQ = 0)</code> do?",
   [("Sıkı kalite filtresi uygular", "Applies strict quality filtering"), ("Kalite filtresini fiilen kapatır", "Effectively turns quality filtering off"), ("Primerleri keser", "Removes primers")], 1,
   "Beklenen hata sınırı sonsuz olunca hiçbir okuma kalite yüzünden atılmaz.", "With an infinite expected-error limit no read is dropped for quality."),
 "krakmeta": ("Kraken2 ile MetaPhlAn aynı örnekte farklı bolluklar verdi. En doğru yorum?", "Kraken2 and MetaPhlAn give different abundances for the same sample. Best interpretation?",
   [("Biri kesin hatalı", "One of them is definitely wrong"), ("Farklı yöntem ve veritabanları kullanıyorlar; hangisini kullandığını raporla ve karşılaştırmaları aynı araçla yap", "They use different methods and databases; report which you used and compare within one tool"), ("Ortalamasını alırım", "I average them")], 1,
   "k-mer tabanlı ve marker tabanlı yaklaşımlar farklı ölçer.", "k-mer and marker-based approaches measure different things."),
}

def QZ(id_, tr, en, items):
    qs = [Q(*x) if isinstance(x, tuple) else NQ[x] for x in items]
    return QUIZ(id_, tr, en, qs)

# ---------------------------------------------------------------- kurslar / courses
CATS = [("found", "Temeller", "Foundations"), ("infra", "Ortam ve altyapı", "Environments and infrastructure"),
        ("data", "Veri analizi", "Data analysis"), ("micro", "Mikrobiyom analizleri", "Microbiome analyses")]

COURSES = [
 COURSE("course-setup", "💻", "found", "Kurulum: bilgisayarını hazırla", "Setup: prepare your machine",
   "WSL/macOS, bu repoyu klonlamak, SSH anahtarı.", "WSL/macOS, cloning this repo, SSH keys.",
   "Çalışan bir Linux terminali, bu reponun bir kopyası ve GitHub/sunucular için bir SSH anahtarı.",
   "A working Linux terminal, a copy of this repo, and an SSH key for GitHub and servers.",
   "1–2 saat", "1–2 hours", 1,
   [("Bilgisayarında bir Linux terminali açabileceksin.", "Open a Linux terminal on your machine."),
    ("Bu repoyu klonlayıp sayfayı yerelden açacaksın.", "Clone this repo and open the page locally."),
    ("SSH anahtarı oluşturup GitHub'a ekleyeceksin.", "Create an SSH key and add it to GitHub.")],
   take("l0-why", "l0-setup", "l0-clone", "l0-ssh", "l0_secret", "q0")),
 COURSE("course-terminal", "⌨️", "found", "Terminal temelleri", "Terminal basics",
   "Gezinme, dosyalara bakma, borular ve yönlendirme.", "Navigation, viewing files, pipes and redirection.",
   "Bir sunucuda dolaşmak, dosyalara bakmak ve sonuçları kaydetmek için her gün kullanılan komutlar.", "The everyday commands for moving around a server, looking at files and saving results.",
   "3–4 saat", "3–4 hours", 1,
   [("Mutlak ve göreli yollarla gezineceksin.", "Navigate with absolute and relative paths."),
    ("Sıkıştırılmış FASTQ dosyalarını açmadan inceleyeceksin.", "Inspect compressed FASTQ files without unpacking them."),
    ("Komutları borularla bağlayıp sonuçları dosyaya yazacaksın.", "Chain commands with pipes and write results to files.")],
   take("l1-anatomy", "l1-nav", "l1-view", "l1-pipes", "l1-shortcuts", "l1_nfiles", "l1_meta_rows", "l1_treat", "l1_s01reads", "l1_header", "l1_bacteroides", "q1"),
   prereq=[("course-setup", "Kurulum", "Setup")]),
 COURSE("course-text", "🔤", "found", "Metin işleme ve bash betikleri", "Text processing and bash scripts",
   "grep, cut, sort, awk; döngüler, betikler, uzun işler, veri transferi.", "grep, cut, sort, awk; loops, scripts, long jobs, data transfer.",
   "Tabloları Excel'e açmadan süzmek, onlarca örneği tek döngüyle işlemek ve veriyi güvenle taşımak.",
   "Filter tables without Excel, process dozens of samples in one loop, and move data safely.",
   "4–5 saat", "4–5 hours", 2,
   [("TSV tablolarından sütun çekip filtreleyecek, sayacaksın.", "Extract, filter and count columns in TSV tables."),
    ("Örnekler üzerinde döngü ve paralel çalıştırma kuracaksın.", "Loop over samples and run them in parallel."),
    ("Veri transferini rsync ve md5sum ile doğrulayacaksın.", "Verify data transfers with rsync and md5sum.")],
   take("l2-text", "l2-awk", "l2-loops") + [TEXT_MANY] + take("l2-long", "l2-transfer", "l2_total_reads", "l2_min_sample", "l2_md5", "l2_phyla", "l2_short", "l2_sum_s02") +
   [QZ("qt", "Metin işleme sınavı", "Text processing quiz", [("q2", 0), ("q2", 1), ("q2", 2), "fastqc"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-git", "🐙", "found", "Git ve GitHub", "Git and GitHub",
   "Commit, push/pull, dallar, .gitignore.", "Commit, push/pull, branches, .gitignore.",
   "Kodunu sürümlemek, geri almak ve ekip arkadaşlarınla paylaşmak.", "Version your code, undo mistakes and share it with teammates.",
   "1–2 saat", "1–2 hours", 1,
   [("Günlük Git akışını (pull → commit → push) uygulayacaksın.", "Use the daily Git flow (pull → commit → push)."),
    ("Neyin Git'e girip neyin girmeyeceğini bileceksin.", "Know what does and doesn't belong in Git.")],
   take("l2-git") + [GIT_EX, QZ("qg", "Git sınavı", "Git quiz", ["gitpull", ("q2", 3), "gitbig"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-conda", "🧪", "infra", "conda ile yazılım ortamları", "Software environments with conda",
   "Miniforge3, bioconda, ortam dosyaları, betiklerde conda.", "Miniforge3, bioconda, env files, conda in scripts.",
   "Araçları sistemi bozmadan kurmak ve ortamını başkasının bilgisayarında aynı sürümlerle yeniden kurabilmek.",
   "Install tools without breaking the system, and rebuild your environment elsewhere with the same versions.",
   "2–3 saat", "2–3 hours", 1,
   [("Miniforge3 kurup bioconda'dan araç yükleyeceksin.", "Install Miniforge3 and get tools from bioconda."),
    ("Ortamını environment.yml olarak paylaşacaksın.", "Share your environment as environment.yml."),
    ("conda'yı Slurm betiklerinde doğru kullanacaksın.", "Use conda correctly inside Slurm scripts.")],
   take("l3-why", "l3-conda", "l3_seqkit") + [CONDA_SCRIPTS, QZ("qc", "conda sınavı", "conda quiz", [("q3", 0), ("q3", 3), "condaslurm"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-containers", "📦", "infra", "Konteynerler: Apptainer", "Containers: Apptainer",
   "Apptainer, BioContainers, bind mount.", "Apptainer, BioContainers, bind mounts.",
   "Bir aracı her makinede birebir aynı sürümle çalıştırmak. Nextflow ve TRUBA kullanacaksan gerekli.",
   "Run a tool with exactly the same version on any machine. Needed if you'll use Nextflow or TRUBA.",
   "2 saat", "2 hours", 2,
   [("Bir BioContainers imajını çekip içinde komut çalıştıracaksın.", "Pull a BioContainers image and run commands inside it."),
    ("Konteynerin dosya görememe sorununu --bind ile çözeceksin.", "Fix 'file not found' container errors with --bind.")],
   take("l3-apptainer", "r3_apptainer", "l3_apptainer") + [QZ("qk", "Konteyner sınavı", "Container quiz", [("q3", 1), ("q3", 2), "biocont"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-conda", "conda", "conda")]),
 COURSE("course-hpc", "🏔️", "infra", "HPC, Slurm ve TRUBA", "HPC, Slurm and TRUBA",
   "Küme mantığı, Slurm, modüller, iş dizileri, düğümü dolu kullanmak, TRUBA.", "How clusters work, Slurm, modules, job arrays, filling a node, TRUBA.",
   "Bir süper bilgisayarda iş göndermek, izlemek ve neden çöktüğünü anlamak. TRUBA hesabın olmasa da her kümede geçerli.",
   "Submit, monitor and debug jobs on a supercomputer. Applies to every cluster, even without a TRUBA account.",
   "3–4 saat", "3–4 hours", 2,
   [("Giriş ve hesaplama düğümü farkını bileceksin.", "Know login vs compute nodes."),
    ("Slurm betiği yazıp gönderecek, izleyecek, iptal edeceksin.", "Write, submit, monitor and cancel a Slurm job."),
    ("Çok sayıda küçük işi tek düğümde paketleyeceksin.", "Pack many small tasks into one node."),
    ("Çöken bir işin nedenini log'dan bulacaksın.", "Diagnose a crashed job from its log.")],
   take("l4-concepts", "l4-slurm", "l4-arrays", "l4-truba") + [HPC_MODULES, HPC_MOD_EX, HPC_PACK] + take("r4_truba", "l4_array", "l4_pending_ayse", "l4_exit") +
   [QZ("qh", "HPC sınavı", "HPC quiz", [("q4", 0), ("q4", 1), ("q4", 2), ("q4", 3), "module", "pack"])],
   prereq=[("course-text", "Metin işleme", "Text processing"), ("course-conda", "conda", "conda")]),
 COURSE("course-nextflow", "🔀", "infra", "Nextflow ve nf-core", "Nextflow and nf-core",
   "İlk pipeline'ın, -resume, nf-core/ampliseq, taxprofiler, mag.", "Your first pipeline, -resume, nf-core/ampliseq, taxprofiler, mag.",
   "nf-core pipeline'larını sürüm sabitleyerek çalıştırmak, ayarlamak ve hata çıkınca kaldığı yerden sürdürmek.",
   "Run nf-core pipelines with pinned versions, configure them and resume them after failures.",
   "4–5 saat", "4–5 hours", 3,
   [("Process, channel ve work dizinini bileceksin.", "Know processes, channels and the work directory."),
    ("Küçük bir pipeline çalıştırıp -resume kullanacaksın.", "Run a small pipeline and use -resume."),
    ("Kümeye özel config yazacaksın.", "Write a cluster-specific config.")],
   take("l5-why", "l5-install", "l5_nf_total", "l5-nfcore", "r5_ampliseq", "q5"),
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-containers", "Konteynerler", "Containers")]),
 COURSE("course-python", "🐍", "data", "Python ile tablolar", "Tables with Python",
   "pandas ile ASV tablosu, göreli bolluk, grafik, Shannon.", "ASV tables with pandas, relative abundance, plots, Shannon.",
   "Pipeline'dan çıkan tabloları okumak, dönüştürmek ve hızlı hesaplamalar yapmak.",
   "Read, reshape and compute on the tables pipelines produce.",
   "2–3 saat", "2–3 hours", 1,
   [("Sayım tablosunu göreli bolluğa çevireceksin.", "Convert a count table to relative abundance."),
    ("Cins düzeyinde toplayıp grafik çizeceksin.", "Aggregate at genus level and plot."),
    ("Shannon'u kendin hesaplayacaksın.", "Compute Shannon yourself.")],
   [PY_SETUP] + take("l6-python", "l6_shannon") + [QZ("qp", "Python sınavı", "Python quiz", ["pyrel", "pyzero", ("q6", 0)])]),
 COURSE("course-r", "📊", "data", "R ile mikrobiyom istatistiği", "Microbiome statistics in R",
   "vegan, phyloseq, microViz; alfa/beta çeşitlilik, PERMANOVA.", "vegan, phyloseq, microViz; alpha/beta diversity, PERMANOVA.",
   "Çeşitlilik ölçülerini anlamak, R'da hesaplamak ve grup farklarını doğru test etmek.",
   "Understand diversity measures, compute them in R and test group differences properly.",
   "3–4 saat", "3–4 hours", 2,
   [("Alfa ve beta çeşitliliği ayırt edeceksin.", "Tell alpha from beta diversity."),
    ("vegan ile Bray-Curtis ve PCoA yapacaksın.", "Compute Bray-Curtis and PCoA with vegan."),
    ("Tabloları phyloseq nesnesine çevireceksin.", "Turn tables into a phyloseq object.")],
   [R_SETUP] + take("l6-concepts", "l6-r", "l6_bray") + [QZ("qr", "R sınavı", "R quiz", [("q6", 1), ("q6", 2), ("q6", 3)])]),
 COURSE("course-16s", "🧬", "micro", "16S rRNA amplikon analizi", "16S rRNA amplicon analysis",
   "Tasarım, araç seçenekleri (auto16s, ampliseq, QIIME 2, DADA2), ön işleme.", "Design, tool options (auto16s, ampliseq, QIIME 2, DADA2), preprocessing.",
   "Ham okumalardan ASV tablosuna ve istatistiğe kadar her adımda ne olduğunu ve neye bakılacağını öğrenmek.",
   "Learn what happens at every step from raw reads to ASV table and statistics, and what to check.",
   "5–6 saat", "5–6 hours", 2,
   [("16S'in neyi ölçtüğünü ve sınırlarını açıklayacaksın.", "Explain what 16S measures and its limits."),
    ("DADA2 adımlarının çıktılarını yorumlayacaksın.", "Interpret the output of each DADA2 step."),
    ("Araç seçeneklerini ve ön işlemedeki kararları tartabileceksin.", "Weigh the tool options and preprocessing decisions.")],
   take("l7-design", "l7-16s") + [S16_OPTIONS, S16_AUTO, S16_LAB, S16_PITFALLS] + take("r7_16s", "l7_filtered_asvs", "l7_min_depth", "l7_top_genus_treat") +
   [QZ("q16", "16S sınavı", "16S quiz", [("q7", 0), ("q7", 1), "flash", "maxee", ("q7", 3)])],
   prereq=[("course-r", "R ile mikrobiyom", "Microbiome in R"), ("course-python", "Python (alıştırmalar için)", "Python (for the exercises)")]),
 COURSE("course-shotgun", "🧫", "micro", "Shotgun metagenomik", "Shotgun metagenomics",
   "Araç seçenekleri (autoshotgun, taxprofiler, mag), host temizleme, profilleme, MAG.", "Tool options (autoshotgun, taxprofiler, mag), host removal, profiling, MAGs.",
   "Shotgun verisinin her adımında ne olduğunu ve raporların nasıl okunduğunu öğrenmek. Çalışma tasarımı notları 16S kursunun ilk dersinde.",
   "Learn what happens at each shotgun step and how to read the reports. Study design notes are in the first lesson of the 16S course.",
   "4–5 saat", "4–5 hours", 3,
   [("Kraken2 raporundan host oranını ve baskın türleri bulacaksın.", "Find host fraction and dominant species in a Kraken2 report."),
    ("k-mer ve marker tabanlı profilleme farkını bileceksin.", "Know k-mer vs marker-based profiling."),
    ("Fonksiyonel analiz ve MAG adımlarını tanıyacaksın.", "Recognise the functional and MAG steps.")],
   take("l7-shotgun") + [SHOT_OPTIONS, SHOT_AUTO, SHOT_NOTES] + take("r7_shotgun", "l7_host_m02", "l7_top_species_m03", "l7_akk_m04") +
   [QZ("qs", "Shotgun sınavı", "Shotgun quiz", [("q7", 2), ("q7", 4), "krakmeta"])],
   prereq=[("course-text", "Metin işleme", "Text processing"), ("course-hpc", "HPC (gerçek veri için)", "HPC (for real data)")]),
]

# "Ne yapacaksın?" yolları / learning paths
PATHS = [
 {"id": "p16s", "tr": "16S verisi analiz edeceğim", "en": "I'll analyse 16S data", "courses": ["course-setup", "course-terminal", "course-r", "course-16s"]},
 {"id": "pshot", "tr": "Shotgun verisi analiz edeceğim", "en": "I'll analyse shotgun data", "courses": ["course-setup", "course-terminal", "course-text", "course-conda", "course-hpc", "course-shotgun"]},
 {"id": "pr", "tr": "Sadece R ile çalışacağım", "en": "I'll only work in R", "courses": ["course-r", "course-16s"]},
 {"id": "ptruba", "tr": "TRUBA'da iş çalıştıracağım", "en": "I'll run jobs on TRUBA", "courses": ["course-terminal", "course-text", "course-conda", "course-containers", "course-hpc"]},
 {"id": "pnf", "tr": "nf-core pipeline'ı çalıştıracağım", "en": "I'll run nf-core pipelines", "courses": ["course-terminal", "course-conda", "course-containers", "course-nextflow"]},
 {"id": "pgit", "tr": "Kodumu paylaşacağım", "en": "I'll share my code", "courses": ["course-terminal", "course-git"]},
]

USED = set()
for c in COURSES:
    USED.update(re.findall(r'class="(?:lesson|ex|replay|quiz)" id="([^"]+)"', c))
UNUSED = [k for k in POOL if k not in USED]
