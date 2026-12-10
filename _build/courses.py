"""Bağımsız kurslar / independent courses.
Eski seviye içerikleri (content_a/b/c) parça havuzu olarak kullanılır; burada kurslara bölünür.
"""
import re
from helpers import *
from content_a import LEVELS_A
from content_b import LEVELS_B
from content_c import LEVELS_C
from helpers import QUIZ_DATA
from lessons_git import GIT_LESSONS, GIT_QUIZ_Q
from figs import fig_rstudio, fig_fastq, fig_multiqc, fig_cluster, fig_git_areas, fig_git_branch, fig_nextflow, fig_16s, fig_shotgun
from figs import fig_rstudio_real
FIG_RSTUDIO = fig_rstudio_real()
from lessons_qc import QC_REAL, QC_PUBLIC, QC_EX_SRA_LEN, QC_EX_SRA_PAIRS, QC_EX_SRA_QUAL, QC_FASTQ, QC_RUN, QC_MODULES, QC_MULTIQC, QC_AFTER, QC_EX_LOW, QC_EX_PAIR, QC_EX_ADAPT, QC_EX_GC, QC_QUIZ_Q
from lessons_data import PY_BASICS, PY_EX_AGE, PD_INTRO, PD_EX, R_BASICS, R_EX_BMI, R_QUIZ_EXTRA, PY_QUIZ_EXTRA, R_QUIZ_DF, R_QUIZ_LIB, R_QUIZ_PROJ

POOL = {}
for lv in LEVELS_A + LEVELS_B + LEVELS_C:
    for p in lv:
        POOL[re.search(r'id="([^"]+)"', p).group(1)] = p

def take(*ids):
    return [POOL[i] for i in ids]

def Q(qid, i):
    return QUIZ_DATA[qid][i]

# ---------------------------------------------------------------- yeni dersler / new lessons
TEXT_COND = LESSON("t-cond", "Koşullar, çıkış kodları ve fonksiyonlar", "Conditions, exit codes and functions",
    P("Bir betik büyüdükçe \"dosya varsa şunu yap, yoksa atla\" ya da \"bu adım başarısız olduysa dur\" gibi kararlar vermesi gerekir. Bunun temeli <strong>çıkış kodu</strong>: her komut bittiğinde bir sayı döndürür. <code>0</code> başarılı demektir, başka her sayı bir hata. Son komutun çıkış kodu <code>$?</code> değişkenindedir.",
      "As a script grows it has to make decisions like \"if the file exists do this, otherwise skip\" or \"stop if this step failed\". The basis is the <strong>exit code</strong>: every command returns a number when it finishes. <code>0</code> means success, any other number is an error. The last command's exit code is in <code>$?</code>.") +
    CODE('ls data/16s/metadata.tsv; echo $?      # 0: dosya var\nls yok_boyle_dosya.txt;    echo $?      # 2: hata\n\nmkdir -p sonuc && echo "klasör hazır"         # &&: ilki başarılıysa ikincisini çalıştır\ngrep -q S09 data/16s/metadata.tsv || echo "S09 yok"   # ||: ilki başarısızsa ikincisini çalıştır (-q: bir şey yazma, yalnızca sonucu döndür)',
         'ls data/16s/metadata.tsv; echo $?      # 0: the file exists\nls no_such_file.txt;       echo $?      # 2: error\n\nmkdir -p results && echo "folder ready"        # &&: run the second only if the first succeeded\ngrep -q S09 data/16s/metadata.tsv || echo "no S09"   # ||: run the second only if the first failed (-q: print nothing, just return the result)') +
    H4("if", "if") +
    CODE('f=data/16s/reads/S01_R1.fastq.gz\nif [[ -f "$f" ]]; then\n    echo "$f var"\nelse\n    echo "$f bulunamadı"\nfi\n\nn=$(( $(zcat "$f" | wc -l) / 4 ))\nif [[ $n -lt 2000 ]]; then echo "az okuma: $n"; fi',
         'f=data/16s/reads/S01_R1.fastq.gz\nif [[ -f "$f" ]]; then\n    echo "$f exists"\nelse\n    echo "$f not found"\nfi\n\nn=$(( $(zcat "$f" | wc -l) / 4 ))\nif [[ $n -lt 2000 ]]; then echo "few reads: $n"; fi') +
    TBL(["Test", "Doğruysa"], ["Test", "True if"], [
        ("[[ -f dosya ]]", "Dosya var", "The file exists"),
        ("[[ -s dosya ]]", "Dosya var ve boş değil", "The file exists and isn't empty"),
        ("[[ -d klasor ]]", "Klasör var", "The folder exists"),
        ("[[ ! -f dosya ]]", "Dosya yok (<code>!</code> tersine çevirir)", "The file doesn't exist (<code>!</code> negates)"),
        ("[[ \"$a\" == \"$b\" ]]", "İki metin aynı", "Two strings are equal"),
        ("[[ $n -gt 100 ]]", "Sayı 100'den büyük (<code>-lt</code> küçük, <code>-eq</code> eşit, <code>-ge</code> büyük-eşit)", "Number greater than 100 (<code>-lt</code> less, <code>-eq</code> equal, <code>-ge</code> greater or equal)")]) +
    H4("Hata mesajları ve tek satırlık kontroller", "Error messages and one-line checks") +
    TBL(["Yapı", "Ne yapar"], ["Construct", "What it does"], [
        ("komut || { echo \"HATA\" >&2; exit 1; }", "Komut başarısız olursa süslü parantezdeki komutları çalıştır. <code>{ ...; }</code> birden çok komutu gruplar; kapanıştan önce <code>;</code> gerekir.", "If the command fails, run the commands in braces. <code>{ ...; }</code> groups several commands; a <code>;</code> is needed before the closing brace.", "command || { echo \"ERROR\" >&2; exit 1; }"),
        ("echo \"...\" >&2", "Mesajı normal çıktı yerine hata akışına (stderr) yazar; log'da hata olarak görünür.", "Writes the message to the error stream (stderr) instead of normal output; it shows up as an error in the log."),
        ("komut > /dev/null", "Çıktıyı atar. <code>/dev/null</code> yazılan her şeyi yok eden özel bir dosyadır.", "Discards the output. <code>/dev/null</code> is a special file that swallows anything written to it.", "command > /dev/null"),
        ("command -v samtools", "Komut PATH'te varsa yolunu yazar ve başarılı döner, yoksa başarısız döner. Bir aracın kurulu olup olmadığını betik içinde kontrol etmenin yolu.", "Prints the command's path and succeeds if it's on the PATH, fails otherwise. The way to check inside a script whether a tool is installed.")]) +
    CODE('command -v zcat > /dev/null && echo "zcat var"\ncommand -v kraken2 > /dev/null || echo "kraken2 kurulu değil" >&2',
         'command -v zcat > /dev/null && echo "zcat found"\ncommand -v kraken2 > /dev/null || echo "kraken2 is not installed" >&2') +
    P("Döngü içinde <code>continue</code> o turu atlayıp bir sonrakine geçer, <code>break</code> döngüden tamamen çıkar. <code>exit 1</code> betiği hata koduyla bitirir.",
      "Inside a loop, <code>continue</code> skips to the next round and <code>break</code> leaves the loop altogether. <code>exit 1</code> ends the script with an error code.") +
    H4("Fonksiyonlar", "Functions") +
    P("Aynı işi birkaç yerde yapacaksan bir fonksiyon tanımla. Fonksiyona verilen değerler içeride <code>$1</code>, <code>$2</code>... olarak okunur; <code>local</code> değişkenin yalnızca fonksiyon içinde geçerli olmasını sağlar.",
      "If you do the same job in several places, define a function. Values passed to it are read inside as <code>$1</code>, <code>$2</code>...; <code>local</code> keeps a variable inside the function.") +
    CODE('okuma_say() {\n    local f="$1"\n    echo $(( $(zcat "$f" | wc -l) / 4 ))\n}\n\nokuma_say data/16s/reads/S01_R1.fastq.gz\nfor f in data/16s/reads/*_R1.fastq.gz; do\n    echo "$(basename "$f") $(okuma_say "$f")"\ndone',
         'count_reads() {\n    local f="$1"\n    echo $(( $(zcat "$f" | wc -l) / 4 ))\n}\n\ncount_reads data/16s/reads/S01_R1.fastq.gz\nfor f in data/16s/reads/*_R1.fastq.gz; do\n    echo "$(basename "$f") $(count_reads "$f")"\ndone') +
    H4("Dosya bulmak: find", "Finding files: find") +
    CODE('find data -name "*.tsv"                 # data altında, alt klasörler dahil, adı .tsv ile biten her şey\nfind data -name "*.fastq.gz" -size +100k   # 100 KB\'tan büyük olanlar\nfind . -type d -name "work"             # adı work olan klasörler',
         'find data -name "*.tsv"                 # everything under data, subfolders included, ending in .tsv\nfind data -name "*.fastq.gz" -size +100k   # those larger than 100 KB\nfind . -type d -name "work"             # folders named work') +
    P("<code>export DEGISKEN=deger</code> bir değişkeni o kabuktan başlatılan bütün programlara (alt betiklere, <code>xargs</code> ile çalışan komutlara) görünür kılar. HPC kursundaki ileri örnekte bu yapıların hepsi birlikte kullanılıyor.",
      "<code>export VARIABLE=value</code> makes a variable visible to every program started from that shell (sub-scripts, commands run via <code>xargs</code>). The advanced example in the HPC course uses all of these together."))

TEXT_MANY = LESSON("t-many", "Çok dosyaya tek komut", "One command, many files",
    P("Birçok araç birden çok dosyayı aynı anda alır. 24 dosyayı tek tek yazmak yerine joker karakter kullan; yazım hatası riski de ortadan kalkar:",
      "Many tools accept several files at once. Instead of typing 24 file names, use a wildcard; it also removes the risk of typos:") +
    CODE("mkdir -p fastqc_reports\nfastqc -t 8 -o fastqc_reports data/16s/reads/*.fastq.gz   # -t: aynı anda 8 dosya\nmultiqc fastqc_reports -o fastqc_reports                  # hepsini tek raporda topla",
         "mkdir -p fastqc_reports\nfastqc -t 8 -o fastqc_reports data/16s/reads/*.fastq.gz   # -t: 8 files at a time\nmultiqc fastqc_reports -o fastqc_reports                  # collect everything into one report") +
    P("<code>fastqc</code> ve <code>multiqc</code> sistemde hazır gelmez; conda kursunda anlatıldığı gibi bir conda ortamına kurulur.", "<code>fastqc</code> and <code>multiqc</code> don't come with the system; install them into a conda environment as shown in the conda course.") +
    P("Araç tek dosya alıyorsa döngü kur. Eşleşmesi gereken dosyalar varsa (R1/R2), eksik olanı yakalayan bir kontrol ekle:",
      "If a tool takes one file at a time, loop. When files come in pairs (R1/R2), add a check that catches a missing mate:") +
    CODE('for R1 in data/16s/reads/*_R1.fastq.gz; do\n    s=$(basename "$R1" _R1.fastq.gz)\n    R2="data/16s/reads/${s}_R2.fastq.gz"\n    [[ -f "$R2" ]] || { echo "UYARI: $R2 yok, $s atlanıyor" >&2; continue; }\n    echo "işleniyor: $s"\n    # arac "$R1" "$R2" ...\ndone',
         'for R1 in data/16s/reads/*_R1.fastq.gz; do\n    s=$(basename "$R1" _R1.fastq.gz)\n    R2="data/16s/reads/${s}_R2.fastq.gz"\n    [[ -f "$R2" ]] || { echo "WARNING: $R2 missing, skipping $s" >&2; continue; }\n    echo "processing: $s"\n    # tool "$R1" "$R2" ...\ndone') +
    P("<code>[[ -f \"$R2\" ]] || { ...; }</code>: R2 dosyası yoksa süslü parantezdeki komutları çalıştır. Uyarı <code>&gt;&amp;2</code> ile hata akışına yazılır, <code>continue</code> bu örneği atlar.", "<code>[[ -f \"$R2\" ]] || { ...; }</code>: if the R2 file doesn't exist, run the commands in braces. The warning goes to the error stream via <code>&gt;&amp;2</code> and <code>continue</code> skips this sample.") +
    P("Örnekler birbirinden bağımsızsa döngüyü paralel çalıştırabilirsin. <code>xargs</code>, kendisine gelen her satırı bir komuta argüman olarak verir: <code>-P 4</code> aynı anda 4 komut çalıştırır, <code>-I {}</code> satırın komutta nereye yazılacağını gösterir. Birden çok komutu birlikte çalıştırmak için onları <code>bash -c '...'</code> içine koyarsın:",
      "When samples are independent you can run the loop in parallel. <code>xargs</code> passes each incoming line to a command as an argument: <code>-P 4</code> runs 4 commands at a time and <code>-I {}</code> marks where the line goes in the command. To run several commands together, put them inside <code>bash -c '...'</code>:") +
    CODE("ls data/16s/reads/*_R1.fastq.gz | xargs -P 4 -I {} bash -c 's=$(basename {} _R1.fastq.gz); echo \"başladı: $s\"; sleep 2'",
         "ls data/16s/reads/*_R1.fastq.gz | xargs -P 4 -I {} bash -c 's=$(basename {} _R1.fastq.gz); echo \"started: $s\"; sleep 2'") +
    P("Bunu çalıştırınca örneklerin dörder dörder başladığını görürsün: <code>sleep 2</code> burada gerçek bir aracın yerini tutuyor.", "Run it and you'll see the samples start four at a time: <code>sleep 2</code> stands in for a real tool here.") +
    NOTE("Paralellik × araç başına iş parçacığı, makinedeki çekirdek sayısını (<code>nproc</code>) aşmasın. 4 örnek × 8 iş parçacığı = 32 çekirdek.",
         "Parallel jobs × threads per tool should not exceed the machine's cores (<code>nproc</code>). 4 samples × 8 threads = 32 cores.", "🧮"))

CONDA_SCRIPTS = LESSON("c-scripts", "conda'yı betiklerde ve Slurm işlerinde kullanmak", "Using conda in scripts and Slurm jobs",
    P("Terminalde <code>conda activate</code> çalışır, ama bir betiğin ya da Slurm işinin içinde çoğu zaman <em>\"conda init yapılmamış\"</em> hatası verir. Bunun nedeni betiklerin etkileşimsiz bir kabukta çalışması. Üç güvenilir yol var:",
      "<code>conda activate</code> works in your terminal but often fails inside a script or Slurm job with <em>\"conda not initialised\"</em>, because scripts run in a non-interactive shell. Three reliable options:") +
    CODE('# 1) conda\'nın kabuk fonksiyonunu yükle, sonra activate (önerilen)\nsource "$(conda info --base)/etc/profile.d/conda.sh"\nconda activate emapper\n\n# 2) Etkinleştirmeden, tek komut için\nconda run -n emapper emapper.py --version\n\n# 3) Ortamın tam yolunu kullan\n/arf/scratch/$USER/miniforge3/envs/emapper/bin/emapper.py --version') +
    UL([("Ortamın <code>bin/</code> klasörünü <code>PATH</code>'e eklemek (<code>export PATH=$ENV/bin:$PATH</code>) çoğunlukla çalışır, ama ortamın etkinleştirme betiklerini atlar. Bazı paketler (ör. Java ya da R tabanlılar) bu betiklerle ortam değişkeni ayarlar; tuhaf hatalar görürsen 1. yola geç.", "Prepending the env's <code>bin/</code> to <code>PATH</code> (<code>export PATH=$ENV/bin:$PATH</code>) usually works, but skips the env's activation scripts. Some packages (e.g. Java- or R-based ones) set environment variables there; if you see odd errors, switch to option 1."),
        ("Betiğin başında <code>which arac</code> ve <code>arac --version</code> yazdır. Log'da hangi sürümün çalıştığı kayıt altına girer.", "Print <code>which tool</code> and <code>tool --version</code> at the top of the script. The log then records which version ran."),
        ("Makinende zaten <strong>Miniconda</strong> varsa yeniden kurmak zorunda değilsin, ama Anaconda'nın <code>defaults</code> kanalını kaldır: <code>conda config --remove channels defaults</code>. Yeni kurulumlarda Miniforge3 kullan.", "If you already have <strong>Miniconda</strong> you don't have to reinstall, but remove Anaconda's <code>defaults</code> channel: <code>conda config --remove channels defaults</code>. Use Miniforge3 for new installs."),
        ("TRUBA'da ortamları ev dizini yerine scratch altına kurmak dosya sayısı kotasını (inode) korur: conda ortamları on binlerce küçük dosya içerir.", "On TRUBA, installing envs under scratch rather than home protects your file-count (inode) quota: conda envs contain tens of thousands of small files.")]))

HPC_PACK = LESSON("h-pack", "Bir düğümü dolu kullanmak: çok sayıda küçük iş", "Filling a node: many small tasks",
    NOTE("Bu dersteki betik; fonksiyon, <code>if</code>, <code>export</code>, <code>find</code> ve <code>xargs</code> kullanıyor. Bunlar Metin işleme kursundaki \"Koşullar, çıkış kodları ve fonksiyonlar\" ile \"Çok dosyaya tek komut\" derslerinde anlatılıyor.",
         "The script in this lesson uses functions, <code>if</code>, <code>export</code>, <code>find</code> and <code>xargs</code>. These are covered in the \"Conditions, exit codes and functions\" and \"One command, many files\" lessons of the Text processing course.", "📎") +
    P("TRUBA'da en az kaynak isteği büyük (yarım ya da tam düğüm). Yüzlerce küçük dosyan varsa (ör. her biri birkaç dakika süren protein dosyaları) her biri için ayrı iş göndermek hem kuyrukta bekletir hem kaynağı boşa harcar. Bunun yerine <strong>tek bir iş içinde</strong> düğümü paralel görevlerle doldur:",
      "On TRUBA the minimum request is large (half or a full node). With hundreds of small files (e.g. protein files that take a few minutes each), one job per file wastes resources and queue time. Instead, fill the node with parallel tasks <strong>inside one job</strong>:") +
    CODE('#!/bin/bash\n#SBATCH -J paket_is\n#SBATCH -p hamsi\n#SBATCH -A kullanici_adi\n#SBATCH -N 1\n#SBATCH -n 1\n#SBATCH -c 56\n#SBATCH --mem=180G\n#SBATCH --time=10:00:00\n#SBATCH -o logs/%x_%j.out\n\nset -uo pipefail          # -e bilerek yok: bir görev çökerse diğerleri sürsün\n\nPAR=7                                     # aynı anda 7 görev\nCPU_PER=$(( SLURM_CPUS_PER_TASK / PAR ))   # her göreve 8 çekirdek\nexport CPU_PER\n\n# Düğümün yerel diski hızlıdır: geçici dosyaları oraya yaz\nexport TMPDIR=${SLURM_TMPDIR:-/tmp}/$SLURM_JOB_ID\nmkdir -p "$TMPDIR"\n\nrun_one() {\n    local f="$1" bn; bn=$(basename "$f" .faa)\n    [[ -s "results/${bn}.done" ]] && return 0          # biteni atla: iş yeniden başlatılabilir\n    if arac --cpu "$CPU_PER" -i "$f" -o "results/${bn}" > "logs/${bn}.log" 2>&1; then\n        touch "results/${bn}.done"\n    else\n        echo "HATA: $bn" >&2\n    fi\n}\nexport -f run_one\n\nmkdir -p results logs\nfind protein/ -name "*.faa" | sort | xargs -P "$PAR" -I {} bash -c \'run_one "$1"\' _ {}') +
    P("Son satırı açalım: <code>find</code> bütün <code>.faa</code> dosyalarını listeler, <code>xargs -P 7</code> her dosya için aynı anda en fazla 7 <code>bash</code> başlatır. Bu yeni bash'ler betikteki fonksiyonu görmez; <code>export -f run_one</code> fonksiyonu onlara aktarır. <code>bash -c '...' _ {}</code> kalıbında <code>bash -c</code>'den sonraki ilk değer <code>$0</code> olur, bu yüzden <code>_</code> yer tutucudur ve dosya adı <code>$1</code>'e düşer. <code>${SLURM_TMPDIR:-/tmp}</code>: Slurm bu değişkeni verdiyse onu, vermediyse <code>/tmp</code>'yi kullan.",
      "Unpacking the last line: <code>find</code> lists all <code>.faa</code> files and <code>xargs -P 7</code> starts up to 7 <code>bash</code> processes at a time, one per file. Those new bash processes can't see the script's function; <code>export -f run_one</code> passes it to them. In <code>bash -c '...' _ {}</code> the first value after <code>bash -c</code> becomes <code>$0</code>, so <code>_</code> is a placeholder and the file name lands in <code>$1</code>. <code>${SLURM_TMPDIR:-/tmp}</code>: use that variable if Slurm set it, otherwise <code>/tmp</code>.") +
    UL([("<strong>PAR × CPU_PER = istenen çekirdek.</strong> Bellek de paylaşılır: 7 görev × görev başı bellek, <code>--mem</code>'i aşmasın.", "<strong>PAR × CPU_PER = requested cores.</strong> Memory is shared too: 7 tasks × per-task memory must stay under <code>--mem</code>."),
        ("Bitmiş çıktıyı atlayan kontrol, iş süre sınırına takılırsa aynı betiği yeniden göndermeni sağlar; kaldığı yerden devam eder.", "Skipping finished outputs means that if the job hits its time limit you just resubmit the same script and it continues where it stopped."),
        ("<strong><code>set -e</code> yokken</strong> hatayı sen yakalamalısın: yukarıdaki <code>if ... else</code> her görevin sonucunu ayrı ayrı kontrol ediyor. Hata kontrolü olmadan <code>-e</code>'yi kaldırmak, hataların sessizce geçmesine yol açar.", "<strong>Without <code>set -e</code></strong> you must catch errors yourself: the <code>if ... else</code> above checks each task's result. Dropping <code>-e</code> without such checks lets failures pass silently."),
        ("Çok küçük dosyalar varsa onları gruplar hâlinde birleştirip araca toplu ver (ör. 20 dosya bir çağrıda); araç başlatma maliyeti azalır. Çıktıyı sonra dosya adı önekiyle geri ayırırsın.", "With very small files, merge them into batches (e.g. 20 files per call) to cut tool start-up cost, then split the output back by a file-name prefix.")]) +
    NOTE("Bu kalıp Nextflow'un düğüm içinde yaptığının elle yazılmış hâlidir. Adım sayısı artıp akış karmaşıklaşırsa Nextflow'a geçmeyi düşün.",
         "This pattern is a hand-written version of what Nextflow does inside a node. Once the steps multiply and the flow gets complex, consider moving to Nextflow.", "🔀", "lab"))

PY_SETUP = LESSON("p-setup", "Ortam ve editör", "Environment and editor",
    P("Python'u bir conda ortamında tut; paket sürümleri projeye bağlı kalır.", "Keep Python in a conda env so package versions stay tied to the project.") +
    CODE("conda create -n pydata -c conda-forge python=3.12 pandas numpy matplotlib seaborn jupyterlab -y\nconda activate pydata\ncd ~/projects/starterpack-data     # önce alıştırma klasörüne geç\njupyter lab                        # ya da: python3",
         "conda create -n pydata -c conda-forge python=3.12 pandas numpy matplotlib seaborn jupyterlab -y\nconda activate pydata\ncd ~/projects/starterpack-data     # go to the exercise folder first\njupyter lab                        # or: python3") +
    NOTE("Alıştırmalardaki <code>data/16s/...</code> gibi yollar <strong>göreli</strong> yollar: Python onları, programı başlattığın klasöre göre arar. Python'u ya da Jupyter'i <code>starterpack-data</code> klasöründen başlatmazsan <code>FileNotFoundError</code> alırsın. Nerede olduğunu Python içinde <code>import os; print(os.getcwd())</code> ile görebilirsin.",
         "Paths like <code>data/16s/...</code> in the exercises are <strong>relative</strong>: Python looks for them from the folder you started it in. If you don't start Python or Jupyter from <code>starterpack-data</code> you'll get <code>FileNotFoundError</code>. Check where you are inside Python with <code>import os; print(os.getcwd())</code>.", "📂", "warn") +
    UL([("<strong>VS Code</strong> WSL'e ve uzak sunucuya (Remote-SSH) bağlanabilir; uzak sunucudaki (ör. TRUBA) dosyaları kendi bilgisayarındaymış gibi düzenlersin.", "<strong>VS Code</strong> connects to WSL and remote servers (Remote-SSH), so you edit files on a remote server (e.g. TRUBA) as if they were local."),
        ("<strong>JupyterLab</strong> keşif için uygun; bulduğun şeyi sonunda bir <code>.py</code> betiğine taşı.", "<strong>JupyterLab</strong> suits exploration; move what you find into a <code>.py</code> script eventually.")]) +
    NOTE("Alfa ve beta çeşitlilik kavramları <a href='#course-r'>R kursunda</a> anlatılıyor. Bu kursta Python'u tabloları okumak, dönüştürmek ve hızlı hesaplamalar için kullanıyoruz.",
         "Alpha and beta diversity concepts are explained in the <a href='#course-r'>R course</a>. Here we use Python to read, reshape and quickly compute on tables.", "🔗"))

R_STUDIO = LESSON("r-studio", "R ve RStudio'yu kurmak, RStudio'yu tanımak", "Installing R and RStudio, getting to know RStudio",
    P("R'ı kullanmanın en yaygın yolu <strong>RStudio</strong>: R'ı bir pencerede kod editörü, konsol, grafikler ve dosyalarla birlikte sunan ücretsiz bir uygulama. Terminal gerektirmez. RStudio R'ın kendisi değildir, onu kullanmanın bir arayüzüdür; bu yüzden önce R'ı, sonra RStudio'yu kurarsın.",
      "The most common way to use R is <strong>RStudio</strong>: a free application that puts R in one window together with a code editor, console, plots and files. It doesn't need the terminal. RStudio isn't R itself but an interface to it, so you install R first and RStudio second.") +
    OL([("<strong>R:</strong> <a href='https://cran.r-project.org' target='_blank'>cran.r-project.org</a> adresinden işletim sistemine uygun olanı indir. Windows'ta <em>Download R for Windows → base</em>. macOS'ta M1 ve sonrası Apple işlemcili bir Mac için <em>arm64</em>, Intel işlemcili bir Mac için <em>x86_64</em> sürümünü seç (hangisi olduğunu  → <em>Bu Mac Hakkında</em> gösterir). Kurulumda varsayılan ayarlar uygundur.",
         "<strong>R:</strong> download the right one for your system from <a href='https://cran.r-project.org' target='_blank'>cran.r-project.org</a>. On Windows, <em>Download R for Windows → base</em>. On macOS pick <em>arm64</em> for an Apple-chip Mac (M1 and later) or <em>x86_64</em> for an Intel Mac ( → <em>About This Mac</em> tells you which). The default installer settings are fine."),
        ("<strong>RStudio Desktop:</strong> <a href='https://posit.co/download/rstudio-desktop/' target='_blank'>posit.co/download/rstudio-desktop</a> adresinden ücretsiz sürümü indirip kur. Açtığında kurduğun R'ı kendisi bulur.",
         "<strong>RStudio Desktop:</strong> download and install the free version from <a href='https://posit.co/download/rstudio-desktop/' target='_blank'>posit.co/download/rstudio-desktop</a>. When it opens it finds the R you installed by itself."),
        ("<strong>Alıştırma verisi:</strong> Bu sayfanın üstündeki <em>Veriyi indir</em> düğmesiyle zip dosyasını indir ve aç (Windows'ta sağ tık → <em>Tümünü ayıkla</em>; macOS'ta çift tık). Açılan <code>starterpack-data</code> klasörünü Belgeler gibi kolay bulacağın bir yere koy.",
         "<strong>Exercise data:</strong> download the zip with the <em>Download data</em> button at the top of this page and unpack it (on Windows right-click → <em>Extract All</em>; on macOS double-click). Put the resulting <code>starterpack-data</code> folder somewhere easy to find, such as Documents.")]) +
    H4("Ekranı tanımak", "Getting to know the screen") +
    FIG_RSTUDIO +
    TBL(["Kısayol", "Ne yapar"], ["Shortcut", "What it does"], [
        ("Ctrl+Enter", "İmlecin olduğu satırı ya da seçili kodu konsolda çalıştırır (macOS'ta Cmd+Enter)", "Runs the current line or the selected code in the console (Cmd+Enter on macOS)", "Ctrl+Enter"),
        ("Ctrl+Shift+Enter", "Bütün betiği baştan sona çalıştırır", "Runs the whole script from top to bottom", "Ctrl+Shift+Enter"),
        ("Ctrl+Shift+N", "Yeni bir R betiği açar (File → New File → R Script)", "Opens a new R script (File → New File → R Script)", "Ctrl+Shift+N"),
        ("Tab", "Fonksiyon, nesne ya da dosya adını tamamlar", "Completes a function, object or file name", "Tab"),
        ("?vegdist", "Bir fonksiyonun yardım sayfasını sağ alt bölmede açar", "Opens a function's help page in the bottom-right pane", "?vegdist"),
        ("Ctrl+L", "Konsolu temizler", "Clears the console", "Ctrl+L")]) +
    P("Kodu doğrudan konsola da yazabilirsin, ama denediğin her şeyi Kaynak bölmesindeki bir betik dosyasına yazıp oradan çalıştırma alışkanlığı edin. Böylece ertesi gün ne yaptığını ve hangi sırayla yaptığını bilirsin.",
      "You can type code straight into the console, but get used to writing everything you try into a script file in the Source pane and running it from there. That way you know the next day what you did and in which order.") +
    H4("Proje: çalışma klasörünü bir kez ayarlamak", "Project: setting the working folder once") +
    P("Alıştırmalardaki <code>data/16s/metadata.tsv</code> gibi yollar, R'ın çalışma klasörüne göre okunur. Bunu her seferinde <code>setwd()</code> ile ayarlamak yerine bir <strong>RStudio projesi</strong> oluştur: <em>File → New Project → Existing Directory</em> ile <code>starterpack-data</code> klasörünü seç. Klasöre <code>starterpack-data.Rproj</code> dosyası eklenir; bundan sonra o dosyaya çift tıklayarak açtığında çalışma klasörü kendiliğinden doğru olur. Konsolda <code>getwd()</code> yazıp kontrol edebilirsin.",
      "Paths in the exercises such as <code>data/16s/metadata.tsv</code> are read relative to R's working folder. Instead of setting it with <code>setwd()</code> every time, create an <strong>RStudio project</strong>: <em>File → New Project → Existing Directory</em> and pick the <code>starterpack-data</code> folder. A <code>starterpack-data.Rproj</code> file is added to the folder; from then on, opening it with a double-click sets the working folder correctly by itself. Check with <code>getwd()</code> in the console.") +
    H4("Önerilen iki ayar", "Two recommended settings") +
    P("<em>Tools → Global Options → General</em> altında <em>Restore .RData into workspace at startup</em> kutusunu kaldır ve <em>Save workspace to .RData on exit</em> seçeneğini <em>Never</em> yap. Böylece her oturum temiz başlar ve bir sonucun, betikte yazmayan eski bir nesneye bağlı olması engellenir.",
      "Under <em>Tools → Global Options → General</em>, untick <em>Restore .RData into workspace at startup</em> and set <em>Save workspace to .RData on exit</em> to <em>Never</em>. Every session then starts clean, and no result can depend on an old object that isn't in your script.") +
    H4("Paket kurmak", "Installing packages") +
    P("CRAN'daki paketler (ör. vegan, tidyverse) sağ alt bölmedeki <em>Packages → Install</em> ile ya da konsoldan <code>install.packages()</code> ile kurulur. phyloseq ve DADA2 gibi biyoinformatik paketleri <strong>Bioconductor</strong>'dadır ve <code>BiocManager</code> ile kurulur. Kurulum bir kez yapılır; her oturumda <code>library()</code> ile yüklenir.",
      "CRAN packages (e.g. vegan, tidyverse) install from <em>Packages → Install</em> in the bottom-right pane or with <code>install.packages()</code> in the console. Bioinformatics packages such as phyloseq and DADA2 live on <strong>Bioconductor</strong> and install with <code>BiocManager</code>. Installation happens once; loading with <code>library()</code> happens every session.") +
    CODE('install.packages(c("vegan", "tidyverse"))\ninstall.packages("BiocManager")\nBiocManager::install(c("phyloseq", "dada2"))\nlibrary(vegan)          # her oturumda',
         'install.packages(c("vegan", "tidyverse"))\ninstall.packages("BiocManager")\nBiocManager::install(c("phyloseq", "dada2"))\nlibrary(vegan)          # every session') +
    NOTE("Windows'ta WSL de kullanıyorsan: RStudio Windows tarafında çalışır ve Windows klasörlerini görür. En kolayı, alıştırma verisini yukarıdaki gibi Windows'a ayrıca indirmektir.",
         "If you also use WSL on Windows: RStudio runs on the Windows side and sees Windows folders. The easiest is to download the exercise data to Windows separately, as above.", "🪟"))

R_SETUP = LESSON("r-setup", "Terminalden R (conda) ve iyi alışkanlıklar", "R from the terminal (conda) and good habits",
    NOTE("RStudio kullanıyorsan conda kısmını atlayabilirsin; sondaki iyi alışkanlıklar listesi herkes için geçerli.", "If you use RStudio you can skip the conda part; the list of good habits at the end applies to everyone.", "↪") +
    P("Mikrobiyom istatistiği ve grafikleri için R'da yaygın kullanılan paketler: <strong>DADA2</strong>, <strong>phyloseq</strong>, <strong>vegan</strong>, <strong>microViz</strong> ve <strong>MaAsLin2</strong>. Hepsi conda ile kurulabilir:",
      "Widely used R packages for microbiome statistics and plots: <strong>DADA2</strong>, <strong>phyloseq</strong>, <strong>vegan</strong>, <strong>microViz</strong> and <strong>MaAsLin2</strong>. All install via conda:") +
    CODE("conda create -n rmicro -c conda-forge -c bioconda \\\n    r-base=4.4 r-tidyverse r-vegan bioconductor-phyloseq bioconductor-dada2 bioconductor-maaslin2 -y\n# microViz: R içinde\n# install.packages(\"microViz\", repos = c(davidbarnett = \"https://david-barnett.r-universe.dev\", getOption(\"repos\")))") +
    P("Ortamı açıp R'ı alıştırma klasöründen başlat:", "Activate the environment and start R from the exercise folder:") +
    CODE("conda activate rmicro\ncd ~/projects/starterpack-data\nR                  # R konsolu açılır; çıkmak için q()",
         "conda activate rmicro\ncd ~/projects/starterpack-data\nR                  # the R console opens; leave with q()") +
    P("Hangi yolu seçersen seç, R'ın çalışma klasörü alıştırma klasörü olmalı: <code>getwd()</code> nerede olduğunu gösterir, <code>setwd(\"~/projects/starterpack-data\")</code> oraya geçirir. RStudio'da aynı işi <em>Session → Set Working Directory</em> menüsü yapar.",
      "Either way, R's working folder must be the exercise folder: <code>getwd()</code> shows where you are and <code>setwd(\"~/projects/starterpack-data\")</code> moves there. In RStudio, <em>Session → Set Working Directory</em> does the same.") +
    UL([("<strong>Yolları sabit yazma.</strong> <code>D:\\okul\\...</code> gibi bir yol yalnızca senin bilgisayarında çalışır. Betiğin başında tek bir <code>base_dir</code> tanımla ve onu komut satırından da verilebilir yap: <code>args &lt;- commandArgs(trailingOnly = TRUE); base_dir &lt;- if (length(args)) args[1] else \".\"</code>. Böylece aynı betik başka bir bilgisayarda ve TRUBA'da da çalışır.", "<strong>Don't hard-code paths.</strong> A path like <code>D:\\school\\...</code> works only on your machine. Define one <code>base_dir</code> at the top and let it come from the command line: <code>args &lt;- commandArgs(trailingOnly = TRUE); base_dir &lt;- if (length(args)) args[1] else \".\"</code>. Then the same script runs on another computer and on TRUBA."),
        ("Windows'ta R kullanmak sorun değil; ama DADA2 gibi ağır adımlarda <code>multithread=TRUE</code> Windows'ta çalışmaz. Ağır kısmı WSL'de ya da TRUBA'da, grafik kısmını istediğin yerde yap.", "R on Windows is fine, but <code>multithread=TRUE</code> doesn't work on Windows for heavy steps like DADA2. Run the heavy part in WSL or on TRUBA, and the plotting wherever you like."),
        ("Betiği <code>Rscript analiz.R /veri/yolu</code> ile çalıştırılabilir tut; sonuna <code>sessionInfo()</code> çıktısını bir dosyaya yaz. Paket sürümleri makale için gerekecek.", "Keep the script runnable as <code>Rscript analysis.R /data/path</code> and write <code>sessionInfo()</code> to a file at the end. You'll need package versions for the paper."),
        ("Rastgelelik içeren her adımdan önce (seyreltme, permütasyon testleri) <code>set.seed()</code> kullan.", "Call <code>set.seed()</code> before every step that involves randomness (rarefaction, permutation tests).")]))

S16_TERMS = LESSON("s-terms", "Önce terimler", "Terms first",
    P("Bu kursta sık geçen kavramlar. Okurken takıldığın bir kelime olursa buraya dön.", "Concepts that come up often in this course. Come back here if a word trips you up.") +
    MINIS([("Amplikon", "Amplicon", "PCR ile çoğaltılmış belirli bir DNA bölgesi; 16S'te genin V4 ya da V3–V4 bölgesi.", "A specific DNA region copied by PCR; in 16S, the gene's V4 or V3–V4 region."),
           ("Primer", "Primer", "PCR'ın başladığı kısa dizi. Okumaların başında durur; analizden önce kesilir.", "The short sequence PCR starts from. It sits at the start of the reads and is removed before analysis."),
           ("Eşli okuma (R1/R2)", "Paired reads (R1/R2)", "Aynı DNA parçasının iki ucundan okunan iki dizi. Örtüşürlerse birleştirilip tek dizi olurlar.", "Two sequences read from the two ends of the same DNA fragment. If they overlap they're merged into one."),
           ("Phred / Q30", "Phred / Q30", "Bazın yanlış okunma olasılığını gösteren kalite skoru. Q30 binde bir hata demektir.", "A quality score for how likely a base is wrong. Q30 means one error in a thousand."),
           ("Denoising", "Denoising", "Sekanslama hatalarını gerçek biyolojik dizi farklarından ayırma. DADA2 ve Deblur bunu yapar.", "Separating sequencing errors from real biological sequence differences. DADA2 and Deblur do this."),
           ("ASV ve OTU", "ASV and OTU", "ASV, tek baz farkını bile ayıran kesin dizi varyantıdır. Eski yöntemlerdeki OTU, %97 benzer dizileri tek grupta toplar. Güncel analizlerde ASV kullanılır.", "An ASV is an exact sequence variant that resolves even single-base differences. The older OTU lumps sequences that are 97% similar. Current analyses use ASVs."),
           ("Kimera", "Chimera", "PCR sırasında iki farklı diziden yapışarak oluşan yapay dizi.", "An artificial sequence formed during PCR by joining two different sequences."),
           ("Derinlik", "Depth", "Bir örnekten elde edilen toplam okuma sayısı.", "The total number of reads obtained from a sample."),
           ("Göreli bolluk", "Relative abundance", "Bir taksonun okumalarının, örneğin toplam okumasına oranı.", "A taxon's reads as a share of the sample's total reads."),
           ("Seyreltme", "Rarefaction", "Bütün örnekleri rastgele seçimle aynı derinliğe indirmek.", "Randomly subsampling every sample down to the same depth.")]))

SHOT_TERMS = LESSON("sh-terms", "Önce terimler", "Terms first",
    P("Shotgun analizinde sık geçen kavramlar. Bazıları (Phred, derinlik, göreli bolluk) 16S kursundakilerle aynı.", "Concepts that come up often in shotgun analysis. Some (Phred, depth, relative abundance) are the same as in the 16S course.") +
    MINIS([("Host (konak)", "Host", "Örneğin alındığı canlı; insan örneklerinde insan DNA'sı. Analizden önce ayrılır.", "The organism the sample came from; human DNA in human samples. It's removed before analysis."),
           ("Hizalama", "Alignment", "Okumaların bir referans genomda nereye oturduğunu bulma (Bowtie2, minimap2).", "Finding where reads fit on a reference genome (Bowtie2, minimap2)."),
           ("k-mer", "k-mer", "Bir dizideki k uzunluğundaki her alt dizi. Kraken2, okumanın k-mer'lerini veritabanındakilerle karşılaştırır.", "Every substring of length k in a sequence. Kraken2 compares a read's k-mers with those in its database."),
           ("Marker gen", "Marker gene", "Yalnızca belirli bir türde bulunan gen. MetaPhlAn bu genlere düşen okumaları sayar.", "A gene found only in a particular species. MetaPhlAn counts reads that hit these genes."),
           ("taxid", "taxid", "NCBI taksonomisinde her taksonun sayısal kimliği (ör. <em>E. coli</em> için 562).", "Each taxon's numeric ID in the NCBI taxonomy (e.g. 562 for <em>E. coli</em>)."),
           ("Assembly ve contig", "Assembly and contig", "Kısa okumaları üst üste bindirerek daha uzun dizilere birleştirme; ortaya çıkan her parça bir contig.", "Joining short reads by their overlaps into longer sequences; each resulting piece is a contig."),
           ("Binning ve MAG", "Binning and MAG", "Aynı genomdan geldiği düşünülen contig'leri gruplama. Her grup (bin) bir MAG'dır: metagenomdan elde edilmiş genom.", "Grouping contigs thought to come from the same genome. Each group (bin) is a MAG: a metagenome-assembled genome."),
           ("Tamlık ve kontaminasyon", "Completeness and contamination", "Bir MAG'ın genomun ne kadarını içerdiği ve ne kadar başka genom parçası taşıdığı (CheckM2 ölçer).", "How much of a genome a MAG contains and how much foreign genome it carries (measured by CheckM2).")]))

S16_OPTIONS = LESSON("s-options", "16S için araç seçenekleri", "Tool options for 16S",
    P("Aynı veriyi farklı araçlarla işlemek mümkün. Aşağıdakilerin hepsi yaygın kullanılıyor; seçim, çalışmanın ihtiyacına ve senin rahat olduğun ortama bağlı. Hangisini kullanırsan kullan, sürümünü ve ayarlarını yöntemler bölümüne yaz.",
      "The same data can be processed with different tools. All of the options below are widely used; the choice depends on the study and on the environment you're comfortable in. Whichever you use, record its version and settings in your methods.") +
    TBL(["Araç", "Ne yapar, ne zaman uygun"], ["Tool", "What it does, when it fits"], [
        ("nf-core/ampliseq", "Topluluk pipeline'ı. Çok sayıda referans veritabanı, 16S dışında 18S/ITS desteği ve QIIME 2 analizleri içerir. Parametre sayısı fazla; esnek ama daha çok ayar ister.", "A community pipeline with many reference databases, 18S/ITS support besides 16S, and QIIME 2 analyses. Many parameters: flexible, but needs more configuration."),
        ("QIIME 2", "Komut satırından adım adım çalışılan bir ekosistem. Denoising için DADA2 ya da Deblur eklentileri var; her çıktı (.qza) hangi komutla üretildiğinin kaydını taşır.", "A command-line ecosystem you run step by step. It offers DADA2 or Deblur for denoising, and every output (.qza) carries a record of the command that produced it."),
        ("DADA2 (R'da elle)", "Her adımı kendin yazarsın; en çok kontrolü verir ve yöntemi öğrenmek için iyidir. Aşağıdaki derste anlatılıyor.", "You write every step yourself; most control, and good for learning the method. Covered in the next lesson."),
        ("FastQC / MultiQC", "Ham okumaların kalite raporu. Hangi yolu seçersen seç ilk adım olarak çalıştırılır; nasıl okunacağı \"Ham veri ve kalite kontrolü\" kursunda.", "Quality reports for raw reads. Run first whichever route you choose; how to read them is in the \"Raw data and quality control\" course."),
        ("cutadapt", "Primer ve adaptörleri dizisine göre keser.", "Removes primers and adapters by sequence."),
        ("Trimmomatic", "Klasik bir kalite ve adaptör kesme aracı; kayan pencereyle (<code>SLIDINGWINDOW</code>) düşük kaliteli uçları atar, <code>MINLEN</code> ile kısa kalan okumaları eler. Eski yayınlarda ve pipeline'larda sık geçer. DADA2 ile kullanılacaksa aşağıdaki notlara bak.", "A classic quality and adapter trimmer; it drops low-quality ends with a sliding window (<code>SLIDINGWINDOW</code>) and discards reads that end up too short with <code>MINLEN</code>. Common in older papers and pipelines. If you use it with DADA2, see the notes below."),
        ("FLASH", "Eşli okumaları örtüştükleri yerden birleştirip tek dizi yapar. Birleştirilmiş okumalarla çalışan yöntemler (ör. QIIME 2'de Deblur ya da OTU kümeleme) için kullanılır. DADA2 okumaları kendisi birleştirdiği için onunla genelde gerekmez.", "Merges paired reads where they overlap into one sequence. Used for methods that work on merged reads (e.g. Deblur in QIIME 2, or OTU clustering). DADA2 merges reads itself, so it's usually not needed there."),
        ("fastp", "Adaptör ve kalite kesimi yapar, eşli okumaları birleştirebilir, HTML rapor verir. Shotgun verisinde sık kullanılır. 16S'te DADA2 ile birlikte kullanılacaksa aşağıdaki notlara bak.", "Trims adapters and low-quality ends, can merge read pairs and writes an HTML report. Common for shotgun data. If you combine it with DADA2 for 16S, see the notes below.")])
)

S16_LAB = LESSON("s-labflow", "DADA2'yi R'da adım adım çalıştırmak", "Running DADA2 step by step in R",
    P("Pipeline'ların içinde ne olduğunu anlamak için DADA2'yi bir kez elle çalıştırmak faydalı. Primerler cutadapt ile kesildikten sonra eşli okumalar ayrı ayrı filtrelenir ve denoise edilir; birleştirme bunlardan sonra yapılır.",
      "Running DADA2 by hand once helps you understand what the pipelines do. After primers are removed with cutadapt, the paired reads are filtered and denoised separately; merging comes afterwards.") +
    CODE('library(dada2); library(phyloseq)\nset.seed(123)\n\npath <- "trim"                                        # cutadapt çıktılarının klasörü\nmeta <- read.delim("metadata.tsv", row.names = 1)    # örnek bilgileri\n\nfnFs <- sort(list.files(path, "_R1.fastq.gz$", full.names = TRUE))   # cutadapt çıktısı\nfnRs <- sort(list.files(path, "_R2.fastq.gz$", full.names = TRUE))\nsn   <- sub("_R1.fastq.gz$", "", basename(fnFs))\nfiltFs <- file.path(path, "filt", paste0(sn, "_F.fq.gz"))\nfiltRs <- file.path(path, "filt", paste0(sn, "_R.fq.gz"))\n\nplotQualityProfile(fnFs[1:2]); plotQualityProfile(fnRs[1:2])   # truncLen\'i buradan seç\nout <- filterAndTrim(fnFs, filtFs, fnRs, filtRs,\n                     truncLen = c(240, 160),   # örtüşme kalmalı\n                     maxEE = c(2, 2), truncQ = 2, maxN = 0,\n                     rm.phix = TRUE, compress = TRUE, multithread = TRUE)\n\nerrF <- learnErrors(filtFs, multithread = TRUE)\nerrR <- learnErrors(filtRs, multithread = TRUE)\ndadaFs <- dada(filtFs, err = errF, multithread = TRUE)\ndadaRs <- dada(filtRs, err = errR, multithread = TRUE)\nmergers <- mergePairs(dadaFs, filtFs, dadaRs, filtRs)\nseqtab  <- removeBimeraDenovo(makeSequenceTable(mergers), method = "consensus", multithread = TRUE)\ntaxa    <- assignTaxonomy(seqtab, "silva_nr99_v138.2_toGenus_trainset.fa.gz", multithread = TRUE)\n\nps <- phyloseq(otu_table(seqtab, taxa_are_rows = FALSE), tax_table(taxa), sample_data(meta))') +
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
        ("Primer kesimi", "Başlangıçtan sabit sayıda baz kesmek (ör. <code>HEADCROP:5</code>) primerin tamamını çıkarmayabilir; çoğu 16S primeri 17–20 baz. Primerleri dizisine göre kesen bir araç (ör. cutadapt) kullanıp sonucu kontrol et.", "Cutting a fixed number of bases from the start (e.g. <code>HEADCROP:5</code>) may not remove the whole primer; most 16S primers are 17–20 bases. Use a tool that removes primers by sequence (e.g. cutadapt) and check the result."),
        ("Seyreltme derinliği", "Derinlik en düşük örneğe göre seçilirse tek bir zayıf örnek tüm veriyi o seviyeye indirir. Seyreltme eğrilerine bakıp bir eşik belirlemek ve dışarıda kalan örnekleri raporlamak bir seçenek.", "If depth is set by the smallest sample, one weak sample pulls all data down to its level. One option is to choose a threshold from the rarefaction curves and report the samples left out."),
        ("Diferansiyel bolluk", "Yöntemler (MaAsLin, ANCOM-BC2, ALDEx2) farklı sonuçlar verebilir. Önemli bulguları ikinci bir yöntemle kontrol etmek güveni artırır.", "Methods (MaAsLin, ANCOM-BC2, ALDEx2) can disagree. Checking key findings with a second method adds confidence.")]))

HPC_CONNECT = LESSON("h-connect", "TRUBA'ya bağlanmak: OpenVPN, SSH ve Open OnDemand", "Connecting to TRUBA: OpenVPN, SSH and Open OnDemand",
    P("TRUBA'ya iki yoldan bağlanılır: terminalden <strong>SSH</strong> ile ya da tarayıcıdan <strong>Open OnDemand</strong> ile. İkisi için de önce TRUBA'nın <strong>OpenVPN</strong> bağlantısını açman gerekir; VPN kapalıyken sunucular görünmez. Sunucu adresleri ve VPN ayar dosyası TRUBA belgelerindeki ARF bağlantı bilgileri sayfasında; adresler değişebildiği için buraya yazmıyoruz.",
      "There are two ways into TRUBA: <strong>SSH</strong> from a terminal, or <strong>Open OnDemand</strong> in a browser. Both require TRUBA's <strong>OpenVPN</strong> connection first; with the VPN off the servers aren't reachable. Server addresses and the VPN configuration are on the ARF connection page of the TRUBA docs; we don't copy them here because they can change.") +
    H4("1. OpenVPN", "1. OpenVPN") +
    P("İşletim sistemine uygun OpenVPN istemcisini kur ve TRUBA'nın verdiği ayar dosyasıyla bağlan. Kurulum adımları <a href='https://docs.truba.gov.tr' target='_blank'>docs.truba.gov.tr</a> üzerinde Windows, macOS ve Linux için ayrı ayrı anlatılıyor. Bağlanırken TRUBA kullanıcı adın ve şifren istenir.",
      "Install the OpenVPN client for your operating system and connect with the configuration file TRUBA provides. The steps for Windows, macOS and Linux are on <a href='https://docs.truba.gov.tr' target='_blank'>docs.truba.gov.tr</a>. You'll be asked for your TRUBA username and password.") +
    H4("2a. SSH ile terminal", "2a. Terminal over SSH") +
    CODE("ssh kullanici_adi@ARF_ARAYUZ_SUNUCUSU      # adres TRUBA belgelerinde\n# şifre sorulur; giriş yapınca ev dizinindesin\ncd /arf/scratch/$USER") +
    UL([("WSL, macOS ve Linux terminalinde <code>ssh</code> hazır gelir. Windows'ta WSL kullanmıyorsan PuTTY de olur; TRUBA belgelerinde anlatılıyor.", "<code>ssh</code> comes with WSL, macOS and Linux terminals. On Windows without WSL, PuTTY also works; it's covered in the TRUBA docs."),
        ("Bağlandığın arayüz sunucuları herkesin ortak kapısı: dosya düzenleme, iş gönderme ve küçük kontroller için. Derleme ya da ağır iş için <code>debug</code> kuyruğundan <code>srun</code> ile etkileşimli kaynak iste.", "The interface servers you land on are everyone's shared door: for editing files, submitting jobs and small checks. For compiling or heavy work, request an interactive allocation with <code>srun</code> from the <code>debug</code> partition."),
        ("Dosya taşımak için <code>rsync</code> ya da <code>scp</code> aynı adresle çalışır (VPN açıkken): <code>rsync -avP veri/ kullanici_adi@ARF_ARAYUZ_SUNUCUSU:/arf/scratch/kullanici_adi/</code>", "To move files, <code>rsync</code> or <code>scp</code> work with the same address (with the VPN on): <code>rsync -avP data/ username@ARF_UI_SERVER:/arf/scratch/username/</code>")]) +
    H4("2b. Open OnDemand ile tarayıcıdan", "2b. Open OnDemand in the browser") +
    P("Open OnDemand, TRUBA'nın web arayüzü. VPN açıkken tarayıcından girersin; kullanıcı adı ve şifre SSH'takiyle aynı. Sunduklarından en çok kullanılanlar:",
      "Open OnDemand is TRUBA's web interface. With the VPN on you log in from your browser using the same username and password as SSH. The features used most:") +
    UL([("<strong>Dosya yöneticisi:</strong> scratch ve ev dizininde dosyalara göz atmak, küçük dosyaları yükleyip indirmek. Büyük veri için yine <code>rsync</code> daha güvenilir.", "<strong>File manager:</strong> browse scratch and home, upload and download small files. For large data <code>rsync</code> is still more reliable."),
        ("<strong>Terminal (shell):</strong> tarayıcı içinde bir SSH oturumu; kendi bilgisayarında terminal kuramıyorsan işe yarar.", "<strong>Terminal (shell):</strong> an SSH session inside the browser; handy if you can't set up a terminal on your computer."),
        ("<strong>Etkileşimli uygulamalar:</strong> Linux masaüstü, Jupyter ve RStudio gibi oturumlar. Bunlar bir hesaplama düğümünde kaynak ayırır ve kotandan düşer; işin bitince oturumu kapat.", "<strong>Interactive apps:</strong> sessions such as a Linux desktop, Jupyter and RStudio. They reserve resources on a compute node and count against your quota; close the session when you're done."),
        ("<strong>İşler:</strong> kuyruktaki ve biten işlerini görmek.", "<strong>Jobs:</strong> see your queued and finished jobs.")]) +
    NOTE("Open OnDemand işleri kolaylaştırır ama TRUBA'nın kendisi de belgelerinde temel Linux bilgisinin şart olduğunu vurguluyor. Terminal kursunu bitirmeden yalnızca web arayüzüne dayanma.",
         "Open OnDemand makes things easier, but TRUBA's own docs stress that basic Linux knowledge is still required. Don't rely only on the web interface before finishing the Terminal course.", "🌐"))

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
        ("nf-core/taxprofiler", "Taksonomik profillemeye odaklanır; Kraken2/Bracken, MetaPhlAn ve başka araçları aynı veride paralel çalıştırıp tabloları ortak bir biçime getirir.", "Focuses on taxonomic profiling; runs Kraken2/Bracken, MetaPhlAn and other tools on the same data in parallel and brings the tables into a common format."),
        ("nf-core/mag", "Assembly, binning ve MAG kalite/sınıflandırma adımlarına odaklanır.", "Focuses on assembly, binning and MAG quality/classification."),
        ("MetaPhlAn + HUMAnN (bioBakery)", "Okuma tabanlı tür ve fonksiyon profili. Ayrı ayrı da çalıştırılabilir; iki aracın veritabanı sürümlerinin birbiriyle uyumlu olması gerekir.", "Read-based species and functional profiles. Can be run on their own; the database versions of the two tools must match."),
        ("Kraken2 + Bracken", "k-mer tabanlı hızlı sınıflandırma ve tür düzeyinde bolluk tahmini. Veritabanı boyutu kadar bellek ister.", "Fast k-mer classification and species-level abundance estimates. Needs as much memory as the database size."),
        ("fastp / Trimmomatic", "Adaptör ve kalite kesimi. Shotgun verisinde ikisi de yaygın.", "Adapter and quality trimming. Both are common for shotgun data."),
        ("Bowtie2 / minimap2", "Host okumalarını referans genoma hizalayıp ayırmak için. minimap2 insan genomu gibi büyük referanslarda daha hızlıdır.", "Align reads to the host genome to separate host reads. minimap2 is faster on large references such as the human genome."),
        ("MEGAHIT / metaSPAdes", "Assembly. MEGAHIT daha az bellek ister; metaSPAdes genelde daha uzun contig verir ama bellek ihtiyacı örnek karmaşıklığıyla artar.", "Assembly. MEGAHIT needs less memory; metaSPAdes usually gives longer contigs but its memory use grows with sample complexity.")]))

SHOT_NOTES = LESSON("sh-notes", "Shotgun'da dikkat edilecekler", "Things to watch in shotgun",
    TBL(["Konu", "Not"], ["Topic", "Note"], [
        ("Çeşitlilik ve istatistik", "Bracken ya da MetaPhlAn çıktılarını tek bir tür tablosunda birleştirdikten sonra (<code>combine_bracken_outputs.py</code>, <code>merge_metaphlan_tables.py</code>) alfa/beta çeşitlilik ve PERMANOVA, 16S kursundaki <a href='#l6-concepts'>çeşitlilik</a> ve <a href='#l6-r'>vegan</a> derslerindeki gibi yapılır; ASV tablosunun yerini tür tablosu alır.", "After combining Bracken or MetaPhlAn output into one species table (<code>combine_bracken_outputs.py</code>, <code>merge_metaphlan_tables.py</code>), alpha/beta diversity and PERMANOVA work as in the 16S course's <a href='#l6-concepts'>diversity</a> and <a href='#l6-r'>vegan</a> lessons; the species table takes the place of the ASV table.", "Diversity and statistics"),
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
    qs = [(Q(*x) if len(x) == 2 else x) if isinstance(x, tuple) else NQ[x] for x in items]
    return QUIZ(id_, tr, en, qs)

# ---------------------------------------------------------------- kurslar / courses
CATS = [("found", "Temeller", "Foundations"), ("infra", "Ortam ve altyapı", "Environments and infrastructure"),
        ("data", "Veri analizi", "Data analysis"), ("micro", "Mikrobiyom analizleri", "Microbiome analyses")]

COURSES = [
 COURSE("course-setup", "💻", "found", "Kurulum: bilgisayarını hazırla", "Setup: prepare your machine",
   "WSL/macOS, terminali kullanmaya başlamak, alıştırma verisini indirmek, GitHub için SSH anahtarı.", "WSL/macOS, getting started with the terminal, downloading the exercise data, an SSH key for GitHub.",
   "Çalışan bir Linux terminali ve bilgisayarında alıştırma verisi.",
   "A working Linux terminal and the exercise data on your computer.",
   "1–2 saat", "1–2 hours", 1,
   [("bilgisayarında bir Linux terminali açmak", "open a Linux terminal on your computer"),
    ("alıştırma verisini indirip açmak", "download and unpack the exercise data"),
    ("gerektiğinde GitHub için bir SSH anahtarı oluşturmak", "create an SSH key for GitHub when you need one")],
   take("l0-why", "l0-setup", "l0-clone", "l0-ssh", "l0_secret", "q0")),
 COURSE("course-terminal", "⌨️", "found", "Terminal temelleri", "Terminal basics",
   "Gezinme, dosyalara bakma, borular ve yönlendirme.", "Navigation, viewing files, pipes and redirection.",
   "Bir sunucuda dolaşmak, dosyalara bakmak ve sonuçları kaydetmek için her gün kullanılan komutlar.", "The everyday commands for moving around a server, looking at files and saving results.",
   "3–4 saat", "3–4 hours", 1,
   [("mutlak ve göreli yollarla dosya sisteminde gezinmek", "move around the file system with absolute and relative paths"),
    ("sıkıştırılmış FASTQ dosyalarını açmadan incelemek", "inspect compressed FASTQ files without unpacking them"),
    ("komutları borularla bağlayıp sonuçları dosyaya kaydetmek", "chain commands with pipes and save the results to files")],
   take("l1-anatomy", "l1-nav", "l1-view", "l1-grep", "l1-pipes", "l1-shortcuts", "l1_nfiles", "l1_meta_rows", "l1_treat", "l1_s01reads", "l1_header", "l1_bacteroides", "q1"),
   prereq=[("course-setup", "Kurulum", "Setup")]),
 COURSE("course-text", "🔤", "found", "Metin işleme ve bash betikleri", "Text processing and bash scripts",
   "grep, cut, sort, awk; döngüler, betikler, uzun işler, veri transferi.", "grep, cut, sort, awk; loops, scripts, long jobs, data transfer.",
   "Tabloları Excel'e açmadan süzmek, onlarca örneği tek döngüyle işlemek ve veriyi güvenle taşımak.",
   "Filter tables without Excel, process dozens of samples in one loop, and move data safely.",
   "4–5 saat", "4–5 hours", 2,
   [("TSV tablolarında sütun seçip satırları süzüp saymak", "select columns from TSV tables, filter rows and count them"),
    ("aynı komutu döngüyle ve paralel olarak çok sayıda örnekte çalıştırmak", "run the same command over many samples, in a loop or in parallel"),
    ("veriyi rsync ile taşıyıp md5sum ile doğrulamak", "move data with rsync and verify it with md5sum")],
   take("l2-text", "l2-awk", "l2-loops") + [TEXT_COND, TEXT_MANY] + take("l2-long", "l2-transfer", "l2_total_reads", "l2_min_sample", "l2_md5", "l2_phyla", "l2_short", "l2_sum_s02") +
   [QZ("qt", "Metin işleme sınavı", "Text processing quiz", [("q2", 0), ("q2", 1), ("q2", 2), "fastqc"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-git", "🐙", "found", "Git ve GitHub", "Git and GitHub",
   "Sürüm kontrolünün mantığı, ilk depo, değişiklikleri geri almak, .gitignore, dallar, GitHub.", "How version control works, a first repository, undoing changes, .gitignore, branches, GitHub.",
   "Git'i hiç kullanmamış biri için: önce kavramlar, sonra kendi bilgisayarında adım adım bir depo, en sonda GitHub ve ekip çalışması.",
   "For someone who has never used Git: concepts first, then a repository built step by step on your own computer, and finally GitHub and teamwork.",
   "3–4 saat", "3–4 hours", 1,
   [("çalışma klasörü, hazırlık alanı ve depo arasındaki farkı açıklamak", "explain the difference between the working directory, the staging area and the repository"),
    ("bir depo oluşturup değişiklikleri commit'lemek", "create a repository and commit changes"),
    ("bir değişikliği duruma göre güvenle geri almak", "undo a change safely, depending on the situation"),
    ("neyin Git'e girip neyin girmemesi gerektiğine karar vermek", "decide what does and doesn't belong in Git"),
    ("dallarla çalışmak ve bir çakışmayı çözmek", "work with branches and resolve a conflict"),
    ("bir depoyu GitHub'a gönderip Pull Request açmak", "push a repository to GitHub and open a Pull Request")],
   GIT_LESSONS + [QZ("qg", "Git sınavı", "Git quiz", GIT_QUIZ_Q)],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-conda", "🧪", "infra", "conda ile yazılım ortamları", "Software environments with conda",
   "Miniforge3, bioconda, ortam dosyaları, betiklerde conda.", "Miniforge3, bioconda, env files, conda in scripts.",
   "Araçları sistemi bozmadan kurmak ve ortamını başkasının bilgisayarında aynı sürümlerle yeniden kurabilmek.",
   "Install tools without breaking the system, and rebuild your environment elsewhere with the same versions.",
   "2–3 saat", "2–3 hours", 1,
   [("Miniforge3 kurup bioconda'dan araç yüklemek", "install Miniforge3 and get tools from bioconda"),
    ("ortamını environment.yml dosyasıyla paylaşmak", "share your environment as an environment.yml file"),
    ("conda'yı Slurm betiklerinde sorunsuz kullanmak", "use conda reliably inside Slurm scripts")],
   take("l3-why", "l3-conda", "l3_seqkit") + [CONDA_SCRIPTS, QZ("qc", "conda sınavı", "conda quiz", [("q3", 0), ("q3", 3), "condaslurm"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics")]),
 COURSE("course-containers", "📦", "infra", "Konteynerler: Apptainer", "Containers: Apptainer",
   "Apptainer, BioContainers, bind mount.", "Apptainer, BioContainers, bind mounts.",
   "Bir aracı her makinede birebir aynı sürümle çalıştırmak. Nextflow ve TRUBA kullanacaksan gerekli.",
   "Run a tool with exactly the same version on any machine. Needed if you'll use Nextflow or TRUBA.",
   "2 saat", "2 hours", 2,
   [("bir BioContainers imajını indirip içinde komut çalıştırmak", "pull a BioContainers image and run commands inside it"),
    ("konteynerin dosya bulamama hatasını --bind ile çözmek", "fix 'file not found' container errors with --bind")],
   take("l3-apptainer", "r3_apptainer", "l3_apptainer") + [QZ("qk", "Konteyner sınavı", "Container quiz", [("q3", 1), ("q3", 2), "biocont"])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-conda", "conda", "conda")]),
 COURSE("course-hpc", "🏔️", "infra", "HPC, Slurm ve TRUBA", "HPC, Slurm and TRUBA",
   "Küme mantığı, Slurm, modüller, iş dizileri, düğümü dolu kullanmak, TRUBA.", "How clusters work, Slurm, modules, job arrays, filling a node, TRUBA.",
   "Bir süper bilgisayarda iş göndermek, izlemek ve neden çöktüğünü anlamak. TRUBA hesabın olmasa da her kümede geçerli.",
   "Submit, monitor and debug jobs on a supercomputer. Applies to every cluster, even without a TRUBA account.",
   "3–4 saat", "3–4 hours", 2,
   [("giriş ve hesaplama düğümlerinin farkını açıklamak", "explain the difference between login and compute nodes"),
    ("bir Slurm işini yazıp gönderip izlemek", "write, submit and monitor a Slurm job"),
    ("çok sayıda küçük işi tek bir düğümde toplamak", "pack many small tasks into a single node"),
    ("çöken bir işin nedenini log dosyasından bulmak", "find out from its log why a job failed")],
   take("l4-concepts", "l4-truba") + [HPC_CONNECT] + take("l4-slurm", "l4-arrays") + [HPC_MODULES, HPC_MOD_EX, HPC_PACK] + take("r4_truba", "l4_array", "l4_pending_ayse", "l4_exit") +
   [QZ("qh", "HPC sınavı", "HPC quiz", [("q4", 0), ("q4", 1), ("q4", 2), ("q4", 3), "module", "pack"])],
   prereq=[("course-text", "Metin işleme", "Text processing"), ("course-conda", "conda", "conda")]),
 COURSE("course-nextflow", "🔀", "infra", "Nextflow ve nf-core", "Nextflow and nf-core",
   "İlk pipeline'ın, -resume, nf-core/ampliseq, taxprofiler, mag.", "Your first pipeline, -resume, nf-core/ampliseq, taxprofiler, mag.",
   "nf-core pipeline'larını sürüm sabitleyerek çalıştırmak, ayarlamak ve hata çıkınca kaldığı yerden sürdürmek.",
   "Run nf-core pipelines with pinned versions, configure them and resume them after failures.",
   "4–5 saat", "4–5 hours", 3,
   [("process, channel ve work dizininin ne olduğunu açıklamak", "explain processes, channels and the work directory"),
    ("küçük bir pipeline çalıştırıp -resume ile sürdürmek", "run a small pipeline and continue it with -resume"),
    ("bir kümeye özel config dosyası yazmak", "write a cluster-specific config file")],
   take("l5-why", "l5-install", "l5_nf_total", "l5-nfcore", "r5_ampliseq", "q5"),
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-containers", "Konteynerler", "Containers")]),
 COURSE("course-python", "🐍", "data", "Python ile tablolar", "Tables with Python",
   "Python temelleri, dosya okuma, pandas, ASV tablosu, Shannon.", "Python basics, reading files, pandas, ASV tables, Shannon.",
   "Hiç Python yazmamış biri için: önce dilin temelleri, sonra pandas ile tablolar, en sonda bir ASV tablosu üzerinde hesaplamalar.",
   "For someone who has never written Python: language basics first, then tables with pandas, and finally calculations on an ASV table.",
   "4–5 saat", "4–5 hours", 1,
   [("değişken, liste, sözlük, döngü ve fonksiyonlarla basit Python kodu yazmak", "write simple Python code with variables, lists, dictionaries, loops and functions"),
    ("pandas ile bir tabloyu okuyup satır ve sütun seçmek", "read a table with pandas and select rows and columns"),
    ("bir sayım tablosunu göreli bolluğa çevirmek", "convert a count table to relative abundance"),
    ("bollukları cins düzeyinde toplayıp grafiğini çizmek", "aggregate abundances at genus level and plot them"),
    ("Shannon çeşitliliğini kendin hesaplamak", "compute Shannon diversity yourself")],
   [PY_SETUP, PY_BASICS, PY_EX_AGE, PD_INTRO, PD_EX] + take("l6-python", "l6_shannon") + [QZ("qp", "Python sınavı", "Python quiz", [PY_QUIZ_EXTRA, "pyrel", "pyzero", ("q6", 0)])],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-conda", "conda (kurulum için)", "conda (for installing)")]),
 COURSE("course-r", "📊", "data", "R temelleri", "R basics",
   "R ve RStudio kurulumu, RStudio ekranı, projeler, vektörler, data.frame, tablo okuma, paketler.", "Installing R and RStudio, the RStudio screen, projects, vectors, data frames, reading tables, packages.",
   "R'ı ilk kez kullanan biri için dilin temelleri. Mikrobiyom istatistiği (çeşitlilik, PERMANOVA) bu temellerin üzerine 16S kursunda anlatılıyor.",
   "Language basics for someone using R for the first time. Microbiome statistics (diversity, PERMANOVA) build on these in the 16S course.",
   "3–4 saat", "3–4 hours", 1,
   [("R ve RStudio'yu kurup RStudio'nun bölmelerini tanımak", "install R and RStudio and know RStudio's panes"),
    ("bir RStudio projesi açıp alıştırma klasöründe bir tabloyu okumak", "open an RStudio project and read a table in the exercise folder"),
    ("vektör ve data.frame ile çalışıp tablodan değer seçmek", "work with vectors and data frames and pick values from a table"),
    ("paket kurup her oturumda yüklemek", "install packages and load them in each session")],
   [R_STUDIO, R_SETUP, R_BASICS, R_EX_BMI] + [QZ("qr", "R sınavı", "R quiz", [R_QUIZ_EXTRA, R_QUIZ_DF, R_QUIZ_LIB, R_QUIZ_PROJ])],
   prereq=[]),
 COURSE("course-qc", "🔎", "micro", "Ham veri ve kalite kontrolü", "Raw data and quality control",
   "FASTQ biçimi, SRA/ENA'dan veri indirmek, FastQC ve MultiQC raporları; 16S ve shotgun'da neyin normal olduğu.", "The FASTQ format, downloading from SRA/ENA, FastQC and MultiQC reports; what's normal in 16S and shotgun data.",
   "Sekanslama merkezinden gelen dosyaları tanımak, kalite raporlarını okumak ve hangi uyarının gerçekten sorun olduğuna karar vermek.",
   "Get to know the files from the sequencing facility, read quality reports, and decide which warnings are real problems.",
   "3–4 saat", "3–4 hours", 2,
   [("bir FASTQ başlığını ve kalite satırını okumak", "read a FASTQ header and quality line"),
    ("R1 ve R2 dosyalarının eşleştiğini kontrol etmek", "check that R1 and R2 files match"),
    ("NCBI SRA ya da ENA'dan inen dosyaların biçimini tanıyıp düzeltmek", "recognise and fix the layout of files from NCBI SRA or ENA"),
    ("FastQC ve MultiQC'yi çalıştırıp raporlarını açmak", "run FastQC and MultiQC and open their reports"),
    ("amplikon ve shotgun verisinde hangi FastQC uyarılarının normal olduğunu ayırt etmek", "tell which FastQC warnings are normal for amplicon and shotgun data"),
    ("MultiQC tablosunda sorunlu örnekleri bulmak", "find problem samples in a MultiQC table")],
   [QC_FASTQ, QC_PUBLIC, QC_EX_SRA_LEN, QC_EX_SRA_PAIRS, QC_EX_SRA_QUAL, QC_RUN, QC_MODULES, QC_MULTIQC, QC_REAL, QC_AFTER, QC_EX_LOW, QC_EX_PAIR, QC_EX_ADAPT, QC_EX_GC,
    QZ("qqc", "Kalite kontrol sınavı", "Quality control quiz", QC_QUIZ_Q)],
   prereq=[("course-terminal", "Terminal temelleri", "Terminal basics"), ("course-text", "Metin işleme (awk, cut)", "Text processing (awk, cut)")]),
 COURSE("course-16s", "🧬", "micro", "16S rRNA amplikon analizi", "16S rRNA amplicon analysis",
   "Tasarım, araç seçenekleri (nf-core/ampliseq, QIIME 2, DADA2), ön işleme, çeşitlilik ve PERMANOVA.", "Design, tool options (nf-core/ampliseq, QIIME 2, DADA2), preprocessing, diversity and PERMANOVA.",
   "Ham okumalardan ASV tablosuna ve istatistiğe kadar her adımda ne olduğunu ve neye bakılacağını öğrenmek.",
   "Learn what happens at every step from raw reads to ASV table and statistics, and what to check.",
   "7–8 saat", "7–8 hours", 2,
   [("16S'in neyi ölçtüğünü ve sınırlarını açıklamak", "explain what 16S measures and where its limits are"),
    ("DADA2 adımlarının çıktılarını yorumlamak", "interpret the output of each DADA2 step"),
    ("araç seçeneklerini ve ön işleme kararlarını tartmak", "weigh the tool options and preprocessing decisions"),
    ("alfa ve beta çeşitliliği birbirinden ayırmak", "tell alpha diversity from beta diversity"),
    ("vegan ile Bray-Curtis uzaklığı, PCoA ve PERMANOVA hesaplamak", "compute Bray-Curtis distances, a PCoA and PERMANOVA with vegan")],
   [S16_TERMS] + take("l7-design", "l7-16s") + [S16_OPTIONS, S16_LAB, S16_PITFALLS] + take("r7_16s", "l7_filtered_asvs", "l7_min_depth", "l7_top_genus_treat") +
   take("l6-concepts", "l6-r", "l6_bray") +
   [QZ("q16", "16S sınavı", "16S quiz", [("q7", 0), ("q7", 1), "flash", "maxee", ("q7", 3), ("q6", 1), ("q6", 2), ("q6", 3)])],
   prereq=[("course-qc", "Ham veri ve kalite kontrolü", "Raw data and quality control"), ("course-r", "R temelleri", "R basics"), ("course-python", "Python (alıştırmalar için)", "Python (for the exercises)")]),
 COURSE("course-shotgun", "🧫", "micro", "Shotgun metagenomik", "Shotgun metagenomics",
   "Araç seçenekleri (nf-core/taxprofiler, mag, bioBakery, Kraken2), host temizleme, MAG.", "Tool options (nf-core/taxprofiler, mag, bioBakery, Kraken2), host removal, MAGs.",
   "Shotgun verisinin her adımında ne olduğunu ve raporların nasıl okunduğunu öğrenmek. Çalışma tasarımı notları 16S kursunun ilk dersinde.",
   "Learn what happens at each shotgun step and how to read the reports. Study design notes are in the first lesson of the 16S course.",
   "4–5 saat", "4–5 hours", 3,
   [("bir Kraken2 raporunda host oranını ve baskın türleri bulmak", "find the host fraction and dominant species in a Kraken2 report"),
    ("k-mer ve marker tabanlı profilleme arasındaki farkı açıklamak", "explain the difference between k-mer and marker-based profiling"),
    ("fonksiyonel analiz ve MAG adımlarının ne yaptığını açıklamak", "explain what the functional analysis and MAG steps do")],
   [SHOT_TERMS] + take("l7-shotgun") + [SHOT_OPTIONS, SHOT_NOTES] + take("r7_shotgun", "l7_host_m02", "l7_top_species_m03", "l7_akk_m04") +
   [QZ("qs", "Shotgun sınavı", "Shotgun quiz", [("q7", 2), ("q7", 4), "krakmeta"])],
   prereq=[("course-qc", "Ham veri ve kalite kontrolü", "Raw data and quality control"), ("course-text", "Metin işleme", "Text processing"), ("course-hpc", "HPC (gerçek veri için)", "HPC (for real data)")]),
]

def _inject(html, lid, fig):
    i = html.find(f'<div class="lesson" id="{lid}">')
    if i < 0:
        return html
    j = html.find('<p class="en">', i)
    k = html.find('</p>', j) + 4
    return html[:k] + fig + html[k:]

FIGS = {"qc-fastq": fig_fastq(), "qc-multiqc": fig_multiqc(), "l4-concepts": fig_cluster(), "g-first": fig_git_areas(),
        "g-branch": fig_git_branch(), "l5-install": fig_nextflow(), "l7-16s": fig_16s(), "l7-shotgun": fig_shotgun()}
for _lid, _fig in FIGS.items():
    COURSES = [_inject(c_, _lid, _fig) for c_ in COURSES]

# "Ne yapacaksın?" yolları / learning paths
PATHS = [
 {"id": "p16s", "tr": "16S verisi analiz edeceğim", "en": "I'll analyse 16S data", "courses": ["course-setup", "course-terminal", "course-text", "course-qc", "course-r", "course-16s"]},
 {"id": "pshot", "tr": "Shotgun verisi analiz edeceğim", "en": "I'll analyse shotgun data", "courses": ["course-setup", "course-terminal", "course-text", "course-conda", "course-hpc", "course-qc", "course-shotgun"]},
 {"id": "pr", "tr": "Sadece R ile çalışacağım", "en": "I'll only work in R", "courses": ["course-r", "course-16s"]},
 {"id": "ptruba", "tr": "TRUBA'da iş çalıştıracağım", "en": "I'll run jobs on TRUBA", "courses": ["course-terminal", "course-text", "course-conda", "course-containers", "course-hpc"]},
 {"id": "pnf", "tr": "nf-core pipeline'ı çalıştıracağım", "en": "I'll run nf-core pipelines", "courses": ["course-terminal", "course-conda", "course-containers", "course-nextflow"]},
 {"id": "pgit", "tr": "Kodumu paylaşacağım", "en": "I'll share my code", "courses": ["course-terminal", "course-git"]},
]

USED = set()
for c in COURSES:
    USED.update(re.findall(r'class="(?:lesson|ex|replay|quiz)" id="([^"]+)"', c))
UNUSED = [k for k in POOL if k not in USED]
