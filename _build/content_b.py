from helpers import *

SEQKIT_TAG = "2.14.0--hb192632_0"

# =====================================================================
# SEVİYE 3 — Yazılım ortamları: conda ve Apptainer
# =====================================================================
L3 = LEVEL(3, "level-3", "Yazılım ortamları: conda ve Apptainer", "Software environments: conda and Apptainer",
    "Miniforge3, bioconda, ortam dosyaları, konteynerler, modül sistemi.",
    "Miniforge3, bioconda, environment files, containers, the module system.",
    "Araçları sistemi bozmadan kurmak ve analizini başkasının bilgisayarında aynı sürümlerle tekrar çalıştırabilmek.",
    "Install tools without breaking the system, and make your analysis rerunnable on someone else's machine with the same versions.",
    "3–4 saat", "3–4 hours",
    [("Miniforge3 kurup bioconda'dan araç yükleyeceksin.", "Install Miniforge3 and get tools from bioconda."),
     ("Ortamını <code>environment.yml</code> olarak paylaşacaksın.", "Share your environment as <code>environment.yml</code>."),
     ("Bir aracı Apptainer konteynerinden çalıştıracaksın.", "Run a tool from an Apptainer container."),
     ("conda, konteyner ve modül sisteminden hangisini ne zaman seçeceğini bileceksin.", "Know when to pick conda, a container or the module system.")],
    [
    LESSON("l3-why", "Neden ortam yöneticisi?", "Why an environment manager?",
        P("Kraken2 bir Python sürümü, MetaPhlAn başka bir sürüm isteyebilir. Hepsini sisteme kurarsan biri diğerini bozar. Çözüm, her proje ya da araç için <strong>yalıtılmış ortamlar</strong>. Bunun iki yolu var:",
          "Kraken2 may want one Python version, MetaPhlAn another. Install everything system-wide and one breaks the other. The fix is <strong>isolated environments</strong> per project or tool. Two ways to get them:") +
        MINIS([("🧪 conda ortamı", "🧪 conda environment", "Paketleri ayrı bir klasöre kurar. Hızlı kurulur, düzenlemesi kolay. Kendi bilgisayarında günlük iş için.", "Installs packages into a separate folder. Quick to set up and easy to tweak. For daily work on your own computer."),
               ("📦 Apptainer konteyneri", "📦 Apptainer container", "Tüm işletim sistemi katmanı dahil tek bir <code>.sif</code> dosyası. Her makinede aynı sürümle çalışır; HPC'de ve yayın öncesi tekrar çalıştırmada bu yüzden tercih edilir.", "A single <code>.sif</code> file including the OS layer. Runs with the same versions on every machine, which is why it's preferred on HPC and when rerunning for publication."),
               ("🧩 Modül sistemi", "🧩 Module system", "Kümelerde yöneticilerin kurduğu yazılımlar: <code>module load</code>. Varsa hızlı ama sürüm seçimi sınırlı.", "Software installed by cluster admins: <code>module load</code>. Fast if available, but limited version choice.")]) +
        NOTE("Nextflow ve nf-core bu üçünü de kullanabilir; nf-core pipeline'ları en sorunsuz konteynerle çalışır. Yani conda'yı kendi keşif işlerin için, Apptainer'ı pipeline'lar için öğreniyorsun.",
             "Nextflow and nf-core can use all three; nf-core pipelines run most smoothly with containers. So you learn conda for your own exploratory work and Apptainer for pipelines.", "🔗", "lab")
    ),
    LESSON("l3-conda", "Miniforge3 ve conda", "Miniforge3 and conda",
        P("Önerilen kurulum <strong>Miniforge3</strong>. Bu bir yükleyicidir: conda ve mamba'yı conda-forge kanalı varsayılan olacak şekilde kurar. Anaconda'nın ticari lisans sorunlarından da uzak durur.",
          "The recommended install is <strong>Miniforge3</strong>. It's an installer that sets up conda and mamba with conda-forge as the default channel, which also sidesteps Anaconda's commercial licensing issues.") +
        H4("Kurulum (bir kere)", "Install (once)") +
        CODE('curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"\nbash Miniforge3-$(uname)-$(uname -m).sh\n# terminali kapatıp aç / close and reopen the terminal\n\nconda config --add channels bioconda\nconda config --add channels conda-forge\nconda config --set channel_priority strict') +
        P("<code>$(uname)</code> ve <code>$(uname -m)</code> işletim sisteminin ve işlemcinin adını yazar (ör. <code>Linux</code>, <code>x86_64</code>); böylece adres senin bilgisayarına uygun dosyayı gösterir. <code>bash dosya.sh</code> indirilen kurulum betiğini çalıştırır; sorulara Enter ve <code>yes</code> ile cevap verebilirsin. Sonda \"conda'yı otomatik başlatayım mı\" (<em>initialize conda</em>) sorusuna da <code>yes</code> de. Terminali kapatıp açınca istemin başında <code>(base)</code> görürsün; <code>conda --version</code> bir sürüm yazıyorsa kurulum tamam.",
          "<code>$(uname)</code> and <code>$(uname -m)</code> print the names of the operating system and processor (e.g. <code>Linux</code>, <code>x86_64</code>), so the address points to the right file for your computer. <code>bash file.sh</code> runs the downloaded installer; you can answer its questions with Enter and <code>yes</code>. At the end, answer <code>yes</code> to the <em>initialize conda</em> question as well. After reopening the terminal your prompt starts with <code>(base)</code>; if <code>conda --version</code> prints a version, you're set.") +
        NOTE("Kanal sırası ve <code>strict</code> öncelik zorunlu. Yoksa conda farklı kanallardan paketleri karıştırır; ortam kurulur ama çalışırken çöker.",
             "Channel order and <code>strict</code> priority are mandatory. Otherwise conda mixes packages from different channels and builds environments that install fine but crash at runtime.", "⚠️", "warn") +
        H4("Günlük kullanım", "Daily use") +
        CT([("conda create -n qc seqkit fastqc", "Yeni ortam + paketler tek komutta (çözücü hepsini birlikte uyumlu seçer)", "New env + packages in one go (the solver picks a compatible set)"),
            ("conda activate qc", "Ortama gir; istemde (qc) görünür", "Enter the env; your prompt shows (qc)"),
            ("conda deactivate", "Ortamdan çık", "Leave the env"),
            ("conda install -n qc multiqc", "Var olan ortama paket ekle", "Add a package to an existing env"),
            ("conda env list", "Ortamları listele", "List environments"),
            ("conda list", "Etkin ortamdaki paketler ve sürümleri", "Packages and versions in the active env"),
            ("conda search -c bioconda kraken2", "Paket ve sürüm ara", "Search packages and versions"),
            ("conda env remove -n qc", "Ortamı sil", "Delete an environment"),
            ("conda env export --from-history > environment.yml", "Paylaşılabilir ortam dosyası", "Shareable environment file"),
            ("conda env create -f environment.yml", "Dosyadan ortam kur", "Create an env from a file")]) +
        P("Örnek bir <code>environment.yml</code>. Dosya YAML biçiminde: girinti önemlidir ve tireyle başlayan satırlar bir listenin elemanlarıdır. Sürümleri sabitlemek, altı ay sonra aynı sonucu almanı sağlar:",
          "An example <code>environment.yml</code>. The file is in YAML format: indentation matters and lines starting with a dash are list items. Pinning versions means you get the same result six months later:") +
        CODE("name: starterpack\nchannels:\n  - conda-forge\n  - bioconda\ndependencies:\n  - seqkit=2.14\n  - python=3.12\n  - pandas\n  - r-base=4.4\n  - r-vegan") +
        UL([("<strong>base ortamına asla paket kurma.</strong> Bozarsan Miniforge3'ü baştan kurarsın.", "<strong>Never install into base.</strong> Break it and you reinstall Miniforge3."),
            ("Ortamı araç ya da proje adıyla adlandır (<code>kraken2</code>, <code>ibd-16s</code>), <code>env1</code> diye değil.", "Name envs after the tool or project (<code>kraken2</code>, <code>ibd-16s</code>), not <code>env1</code>."),
            ("Yalnızca PyPI'da olan bir Python paketi gerekirse ortamı etkinleştirip en son <code>pip install</code> kullan; bunu not al, çünkü <code>--from-history</code> pip paketlerini kaydetmez.", "If a Python package exists only on PyPI, activate the env and use <code>pip install</code> last; write it down, because <code>--from-history</code> doesn't record pip packages."),
            ("<code>mamba</code> aynı komutları daha hızlı çalıştırır. Bir eğitimde <code>mamba install</code> görürsen <code>conda install</code> olarak da çalıştırabilirsin.", "<code>mamba</code> runs the same commands faster. If a tutorial says <code>mamba install</code>, <code>conda install</code> works too.")])
    ),
    EX("l3_seqkit", "conda ile ilk aracın: seqkit", "Your first tool via conda: seqkit",
       "Bir conda ortamına <code>seqkit</code> kur ve <code>seqkit stats -T data/16s/reads/S07_R1.fastq.gz</code> çalıştır. Çıktıdaki <strong>sum_len</strong> (toplam baz sayısı) değeri kaç?",
       "Install <code>seqkit</code> into a conda env and run <code>seqkit stats -T data/16s/reads/S07_R1.fastq.gz</code>. What is the <strong>sum_len</strong> (total bases) value?",
       "<code>-T</code> çıktıyı sekmeli verir, binlik ayırıcı koymaz. sum_len 5. sütun.", "<code>-T</code> gives tab-separated output without thousands separators. sum_len is column 5.",
       "conda create -n seqkit seqkit -y      # -y: onay sormadan kur\nconda activate seqkit\ncd ~/projects/starterpack-data\nseqkit stats -T data/16s/reads/S07_R1.fastq.gz", ph=("sayı", "number")),
    LESSON("l3-apptainer", "Apptainer: HPC için konteyner", "Apptainer: containers for HPC",
        P("Konteyner, bir aracı çalışması için gereken her şeyle (kütüphaneler, işletim sistemi katmanı) birlikte paketler. Docker'ı duymuşsundur; ama Docker yönetici (root) yetkisi istediği için paylaşılan kümelerde kullanılmaz. HPC dünyasının standardı <strong>Apptainer</strong>'dır (eski adı Singularity; komutları neredeyse aynıdır). Docker imajlarını da doğrudan çalıştırabilir.",
          "A container packages a tool with everything it needs (libraries, OS layer). You may know Docker, but it needs root, so shared clusters don't allow it. The HPC standard is <strong>Apptainer</strong> (formerly Singularity, with near-identical commands). It runs Docker images directly too.") +
        CT([("apptainer pull docker://quay.io/biocontainers/seqkit:" + SEQKIT_TAG, "İmajı indir ve tek bir .sif dosyasına dönüştür", "Download an image and convert it to one .sif file"),
            ("apptainer exec arac.sif komut", "Konteyner içinde tek komut çalıştır", "Run one command inside the container"),
            ("apptainer shell arac.sif", "Konteyner içinde etkileşimli kabuk aç", "Open an interactive shell in the container"),
            ("apptainer exec --bind /veri:/veri arac.sif ...", "Bir dizini konteynere bağla (görünür kıl)", "Bind a directory into the container (make it visible)"),
            ("apptainer exec docker://... komut", "İndirmeden doğrudan çalıştır (önbelleğe alır)", "Run directly without an explicit pull (it caches)")]) +
        UL([("<strong>BioContainers</strong>: bioconda'daki her paketin hazır konteyneri <code>quay.io/biocontainers/ARAÇ:SÜRÜM--BUILD</code> adresindedir. Etiketi (tag) quay.io sayfasından bul; <code>latest</code> etiketi yoktur.", "<strong>BioContainers</strong>: every bioconda package has a ready-made container at <code>quay.io/biocontainers/TOOL:VERSION--BUILD</code>. Find the tag on quay.io; there is no <code>latest</code> tag."),
            ("Ev dizinin ve bulunduğun dizin genelde otomatik bağlanır. Veri başka bir yerdeyse (<code>/arf/scratch</code>, harici disk) <code>--bind</code> kullan; yoksa konteyner dosyayı \"bulamaz\".", "Your home and current directory are usually bound automatically. If data lives elsewhere (<code>/arf/scratch</code>, an external disk) use <code>--bind</code>, or the container \"can't find\" the file."),
            ("İmajlar büyüktür: önbelleği ev dizini yerine geniş bir alana yönlendir: <code>export APPTAINER_CACHEDIR=/genis/alan/apptainer_cache</code>.", "Images are big: point the cache at a roomy location instead of home: <code>export APPTAINER_CACHEDIR=/big/space/apptainer_cache</code>.")]) +
        P("Ubuntu ya da WSL'de kurulum, Apptainer'ın kendi paket deposunu (PPA) ekleyerek yapılır:", "On Ubuntu or WSL, install it by adding Apptainer's own package repository (PPA):") +
        CODE("sudo add-apt-repository -y ppa:apptainer/ppa\nsudo apt update\nsudo apt install -y apptainer\napptainer --version") +
        NOTE("Apptainer Linux'a özgüdür: Linux'ta ve WSL2'de kurulur. macOS'ta yerel olarak çalışmaz; Mac kullanıyorsan bu kısmı TRUBA'da yapabilir ya da terminal tekrarını izleyebilirsin.",
             "Apptainer is Linux-only: it installs on Linux and WSL2. It doesn' run natively on macOS, so Mac users can do this part on TRUBA or follow the terminal replay.", "🐧")
    ),
    REPLAY("r3_apptainer", "Bir konteyneri indirip çalıştırmak", "Pulling and running a container",
        "Bir Linux makinesinde seqkit konteynerini indiriyor, içinde komut çalıştırıyor ve bir dizini bağlıyoruz.",
        "On a Linux machine we pull the seqkit container, run a command inside it and bind a directory.",
        [("apptainer pull docker://quay.io/biocontainers/seqkit:" + SEQKIT_TAG,
          "INFO:    Converting OCI blobs to SIF format\nINFO:    Starting build...\nGetting image source signatures\nCopying blob 1f2c8c1e0a7d done   |\nCopying blob 4ca545ee6d5d done   |\nCopying config 9b1c0e2d35 done   |\nWriting manifest to image destination\nINFO:    Creating SIF file...\n[[seqkit_" + SEQKIT_TAG + ".sif]]",
          "<b>pull</b> imajı Docker formatından tek bir <code>.sif</code> dosyasına dönüştürür. Bu dosyayı kopyalayıp başka makinede aynen çalıştırabilirsin.",
          "<b>pull</b> converts the Docker image into one <code>.sif</code> file. You can copy that file to another machine and run it unchanged."),
         ("ls -lh *.sif", "-rwxr-xr-x 1 ayse lab [[19M]] Dec  1 10:02 seqkit_" + SEQKIT_TAG + ".sif",
          "Tek bir araç için küçük bir dosya. QIIME 2 ya da GTDB-Tk gibi büyük araçların imajları birkaç GB olabilir; önbellek yerini bu yüzden ayarlıyoruz.",
          "Small, for a single tool. Images for big tools like QIIME 2 or GTDB-Tk can be several GB, which is why we set the cache location."),
         ("which seqkit", "/usr/bin/which: no seqkit in (/usr/local/bin:/usr/bin:/bin)",
          "Sistemde seqkit <b>yok</b>, onu kurmadık. Ama konteynerin içinde var:",
          "seqkit is <b>not</b> installed on the system and we never installed it. But it exists inside the container:"),
         ("apptainer exec seqkit_" + SEQKIT_TAG + ".sif seqkit version", "[[seqkit v2.14.0]]",
          "<b>exec</b> komutu konteynerin içinde çalıştırır. Sürüm imaj etiketinde sabit: bir yıl sonra da aynı sürüm çalışır.",
          "<b>exec</b> runs the command inside the container. The version is fixed by the image tag: a year from now the same version runs."),
         ("apptainer exec seqkit_" + SEQKIT_TAG + ".sif seqkit stats /data/shared/run42/S01_R1.fastq.gz",
          "[ERRO] [[stat /data/shared/run42/S01_R1.fastq.gz: no such file or directory]]",
          "Dosya sunucuda var ama konteyner onu <b>göremiyor</b>: <code>/data/shared</code> otomatik bağlanan dizinlerden değil.",
          "The file exists on the server but the container <b>can't see it</b>: <code>/data/shared</code> isn't auto-bound."),
         ("apptainer exec --bind /data/shared seqkit_" + SEQKIT_TAG + ".sif seqkit stats /data/shared/run42/S01_R1.fastq.gz",
          "file                                format  type   num_seqs     sum_len  min_len  avg_len  max_len\n/data/shared/run42/S01_R1.fastq.gz  FASTQ   DNA   [[2,140]]  516,213      120    241.2      250",
          "<code>--bind</code> ile dizini konteynere açtık ve komut çalıştı. Konteynerle ilgili hataların çoğu bu türden bir eksik bağlamadır.",
          "<code>--bind</code> exposed the directory to the container and it worked. Most container errors are a missing bind like this one.")],
        term="ayse@linux: ~/apptainer"),
    EX("l3_apptainer", "Konteyner içinden filtreleme", "Filtering from inside a container",
       "Apptainer ile seqkit konteynerini kullanarak <code>S02_R1.fastq.gz</code> içinden <strong>en az 200 baz uzunluğundaki</strong> okumaları seç (<code>seqkit seq -m 200</code>) ve bunları say. Kaç okuma kaldı?",
       "Using the seqkit container through Apptainer, keep reads <strong>at least 200 bases long</strong> from <code>S02_R1.fastq.gz</code> (<code>seqkit seq -m 200</code>) and count them. How many reads remain?",
       "İki seqkit komutunu boruyla bağla: <code>seq -m 200</code> → <code>stats</code>. Her ikisini de <code>apptainer exec</code> ile çalıştır. (Konteynerin yoksa conda'daki seqkit ile aynı sonucu bulursun; ama amaç konteyneri denemek.)",
       "Pipe two seqkit commands: <code>seq -m 200</code> → <code>stats</code>. Run both via <code>apptainer exec</code>. (Without a container, conda's seqkit gives the same number, but the point is to try the container.)",
       "cd ~/projects/starterpack-data\nSIF=seqkit_" + SEQKIT_TAG + ".sif      # uzun dosya adını bir değişkende tut\napptainer pull docker://quay.io/biocontainers/seqkit:" + SEQKIT_TAG + "\napptainer exec $SIF seqkit seq -m 200 data/16s/reads/S02_R1.fastq.gz \\\n  | apptainer exec $SIF seqkit stats -T", where="linux", ph=("sayı", "number"),
       alt=("Mac kullanıyorsan ya da Apptainer kuramıyorsan: TRUBA hesabın varsa Apptainer orada kurulu; veri paketini orada da indirip komutları çalıştırabilirsin. Yoksa yukarıdaki terminal tekrarını izlemen yeterli; aynı sayıyı conda'daki seqkit ile de bulabilirsin.", "On a Mac, or if you can't install Apptainer: if you have a TRUBA account, Apptainer is installed there; download the data package there too and run the commands. Otherwise the terminal replay above is enough; conda's seqkit gives the same number.")),
    LESSON("l3-modules", "Modül sistemi (kümelerde)", "The module system (on clusters)",
        P("Kümelerde yöneticiler sık kullanılan yazılımları önceden kurar ve <code>module</code> komutuyla sunar. Modül yüklemek, ilgili yazılımı o oturum için <code>PATH</code>'e ekler.",
          "On clusters, admins pre-install common software and expose it with the <code>module</code> command. Loading a module adds that software to your <code>PATH</code> for the session.") +
        CT([("module avail", "Mevcut modülleri listele", "List available modules"),
            ("module avail apptainer", "Adında 'apptainer' geçenler", "Those matching 'apptainer'"),
            ("module load apps/ARAÇ/SÜRÜM", "Modülü yükle (adlar kümeden kümeye değişir)", "Load a module (names differ per cluster)"),
            ("module list", "Yüklü modüller", "Loaded modules"),
            ("module purge", "Hepsini boşalt (Slurm betiklerinin başında iyi bir alışkanlık)", "Unload all (a good habit at the top of Slurm scripts)")]) +
        NOTE("Modül ile conda'yı aynı anda karıştırmak sorun çıkarabilir (iki farklı Python gibi). Bir şey tuhaf davranırsa <code>which arac</code> ile hangisinin çalıştığına bak.",
             "Mixing modules and conda at the same time can cause trouble (two different Pythons, say). If something behaves oddly, check which one runs with <code>which tool</code>.", "🔎")
    ),
    QUIZ("q3", "Seviye 3 sınavı", "Level 3 quiz", [
        ("Ortamını bir arkadaşın yeniden kurabilsin diye hangisini paylaşırsın?", "What do you share so a colleague can recreate your environment?",
         [("Tüm miniforge3 klasörünü", "The whole miniforge3 folder"), ("conda env export --from-history ile oluşan environment.yml", "environment.yml from conda env export --from-history"), ("conda list ekran görüntüsünü", "A screenshot of conda list")], 1,
         "Ortam dosyası küçük, okunabilir ve Git'e konabilir.", "The environment file is small, readable and fits in Git."),
        ("Neden TRUBA'da Docker değil Apptainer kullanılır?", "Why Apptainer and not Docker on TRUBA?",
         [("Docker daha yavaş", "Docker is slower"), ("Docker root yetkisi gerektirir; paylaşılan kümede güvenlik sorunu", "Docker needs root; a security issue on a shared cluster"), ("Apptainer Docker imajı çalıştıramaz", "Apptainer can't run Docker images")], 1,
         "Apptainer kullanıcı yetkisiyle çalışır ve Docker imajlarını da çalıştırabilir.", "Apptainer runs with user privileges and can run Docker images too."),
        ("Konteyner, var olduğundan emin olduğun bir dosyayı 'no such file' diye bulamıyor. İlk şüphe?", "A container says 'no such file' for a file you know exists. First suspect?",
         [("Dosya bozuk", "The file is corrupted"), ("Dizin konteynere bağlanmamış (--bind)", "The directory isn't bound into the container (--bind)"), ("Konteyner sürümü eski", "The container version is old")], 1,
         "Ev dizini dışındaki yollar genelde açıkça bağlanmalıdır.", "Paths outside home usually have to be bound explicitly."),
        ("<code>conda install</code> yapacaksın ve istemde <code>(base)</code> yazıyor. Ne yaparsın?", "You're about to <code>conda install</code> and your prompt says <code>(base)</code>. What do you do?",
         [("Kurarım, sorun olmaz", "Install, it's fine"), ("Önce adlandırılmış bir ortam oluşturup etkinleştiririm", "Create and activate a named env first"), ("sudo ile kurarım", "Install with sudo")], 1,
         "base'e kurulum zamanla çakışmalara yol açar ve base'i bozar.", "Installing into base leads to conflicts and eventually breaks it."),
    ]),
    ])

# =====================================================================
# SEVİYE 4 — HPC, Slurm ve TRUBA
# =====================================================================
L4 = LEVEL(4, "level-4", "HPC, Slurm ve TRUBA", "HPC, Slurm and TRUBA",
    "Küme mantığı, Slurm komutları, iş dizileri, TRUBA'ya özel bilgiler.",
    "How clusters work, Slurm commands, job arrays, TRUBA specifics.",
    "Bir süper bilgisayarda iş göndermeyi, izlemeyi ve neden çöktüğünü anlamayı öğrenmek. TRUBA hesabın olmasa da bu bilgi her kümede geçerli.",
    "Learn to submit, monitor and debug jobs on a supercomputer. Even without a TRUBA account, this applies to every cluster.",
    "3–4 saat", "3–4 hours",
    [("Giriş düğümü ile hesaplama düğümü arasındaki farkı bileceksin.", "Know the difference between login and compute nodes."),
     ("Bir Slurm iş betiği yazıp gönderecek, izleyecek ve iptal edebileceksin.", "Write, submit, monitor and cancel a Slurm job script."),
     ("Çok örnekli işler için iş dizisi (job array) kuracaksın.", "Set up a job array for many samples."),
     ("Çöken bir işin log'undan nedenini (bellek, süre) bulacaksın.", "Find why a job crashed (memory, time) from its log.")],
    [
    LESSON("l4-concepts", "Bir küme nasıl çalışır?", "How a cluster works",
        MINIS([("🚪 Giriş düğümü (login node)", "🚪 Login node", "SSH ile bağlandığın yer. Dosya düzenleme, iş gönderme, küçük kontroller için. <strong>Ağır iş yasak</strong>; herkes aynı makineyi paylaşıyor.", "Where SSH lands you. For editing files, submitting jobs, small checks. <strong>No heavy work</strong>: everyone shares this machine."),
               ("⚙️ Hesaplama düğümleri", "⚙️ Compute nodes", "Asıl işin yapıldığı yüzlerce makine. Onlara doğrudan değil, kuyruk sistemi üzerinden ulaşırsın.", "Hundreds of machines that do the real work. You reach them through the scheduler, not directly."),
               ("📋 Kuyruk yöneticisi (Slurm)", "📋 Scheduler (Slurm)", "İşini sıraya koyar, kaynak (çekirdek, bellek, süre) boşalınca çalıştırır. Ne istediğini sen söylersin.", "Queues your job and runs it when resources (cores, memory, time) free up. You declare what you need."),
               ("💾 home ve scratch", "💾 home and scratch", "<code>home</code>: küçük, kalıcı (betikler, ayarlar). <code>scratch</code>: büyük, hızlı, geçici (veri ve ara dosyalar). Yedeklenmeyebilir!", "<code>home</code>: small, persistent (scripts, configs). <code>scratch</code>: big, fast, temporary (data and intermediates). May not be backed up!")]) +
        P("Kümede kaynak <strong>çekirdek-saat</strong> ile ölçülür: 56 çekirdeği 2 saat kullanmak 112 çekirdek-saattir. Fazla istemek kotanı yer ve işin kuyrukta daha uzun bekler; az istemek işin çökmesine yol açar. İyi tahmin deneyimle gelir: küçük bir örnekle dene, <code>seff</code> ile ölç, sonra büyüt.",
          "Cluster resources are counted in <strong>core-hours</strong>: 56 cores for 2 hours is 112 core-hours. Ask for too much and you burn quota and wait longer in the queue; too little and your job crashes. Good estimates come with practice: try one sample, measure with <code>seff</code>, then scale up.")
    ),
    LESSON("l4-slurm", "Slurm: temel komutlar ve iş betiği", "Slurm: core commands and the job script",
        CT([("sinfo", "Kuyrukları (partition) ve düğüm durumlarını göster", "Show partitions and node states"),
            ("sbatch is.sh", "İş betiğini kuyruğa gönder", "Submit a job script"),
            ("squeue -u $USER", "Kendi işlerini listele (R: çalışıyor, PD: bekliyor)", "List your jobs (R: running, PD: pending)"),
            ("scancel 4821937", "İşi iptal et", "Cancel a job"),
            ("scancel -u $USER", "Tüm işlerini iptal et", "Cancel all your jobs"),
            ("sacct -j 4821937 --format=JobID,State,Elapsed,MaxRSS,ExitCode", "Biten işin özeti", "Summary of a finished job"),
            ("seff 4821937", "İşin CPU ve bellek verimliliği (varsa)", "CPU and memory efficiency of a job (if available)"),
            ("srun -p debug -N 1 -n 1 -c 4 --time=00:30:00 --pty bash", "Hesaplama düğümünde etkileşimli kabuk", "Interactive shell on a compute node")]) +
        H4("Bir iş betiğinin anatomisi", "Anatomy of a job script") +
        P("Bir Slurm işi, başında <code>#SBATCH</code> satırları olan sıradan bir bash betiğidir. Bash bu satırları yorum sayıp atlar; Slurm ise onları okuyup işin kaynak isteği olarak kullanır. Betiği nano ile yazıp <code>sbatch is.sh</code> ile gönderirsin.",
          "A Slurm job is an ordinary bash script with <code>#SBATCH</code> lines at the top. Bash treats those lines as comments and skips them; Slurm reads them as the job's resource request. You write the script with nano and submit it with <code>sbatch job.sh</code>.") +
        CODE('#!/bin/bash\n#SBATCH -J kraken2_M01              # iş adı\n#SBATCH -p orfoz                    # kuyruk (partition)\n#SBATCH -A kullanici_adi            # hesap: TRUBA kullanıcı adın\n#SBATCH -N 1                        # düğüm sayısı\n#SBATCH -n 1                        # görev (task) sayısı\n#SBATCH -c 56                       # görev başına çekirdek\n#SBATCH --mem=100G                  # bellek; yazılmazsa kuyruğun varsayılanı geçerli\n#SBATCH --time=0-06:00:00           # süre sınırı G-SS:DD:SS\n#SBATCH -o logs/%x_%j.out           # %x: iş adı, %j: iş numarası\n#SBATCH -e logs/%x_%j.err\n\nset -euo pipefail\nmodule purge                        # önceden yüklü modülleri boşalt, temiz başla\n# kraken2\'yi kullanılabilir yap: modül, konteyner ya da conda (aşağıdaki derslerde)\n\nDB=/arf/scratch/$USER/db/k2_standard\nkraken2 --db "$DB" --threads "$SLURM_CPUS_PER_TASK" \\\n        --paired --gzip-compressed \\\n        --report M01.kreport --output /dev/null \\\n        M01_R1.fq.gz M01_R2.fq.gz      # --output /dev/null: okuma başına çıktıyı atar',
             '#!/bin/bash\n#SBATCH -J kraken2_M01              # job name\n#SBATCH -p orfoz                    # partition\n#SBATCH -A username                 # account: your TRUBA username\n#SBATCH -N 1                        # number of nodes\n#SBATCH -n 1                        # number of tasks\n#SBATCH -c 56                       # cores per task\n#SBATCH --mem=100G                  # memory; without it the partition default applies\n#SBATCH --time=0-06:00:00           # time limit D-HH:MM:SS\n#SBATCH -o logs/%x_%j.out           # %x: job name, %j: job ID\n#SBATCH -e logs/%x_%j.err\n\nset -euo pipefail\nmodule purge                        # unload any loaded modules, start clean\n# make kraken2 available: module, container or conda (later lessons)\n\nDB=/arf/scratch/$USER/db/k2_standard\nkraken2 --db "$DB" --threads "$SLURM_CPUS_PER_TASK" \\\n        --paired --gzip-compressed \\\n        --report M01.kreport --output /dev/null \\\n        M01_R1.fq.gz M01_R2.fq.gz      # --output /dev/null: discard per-read output') +
        UL([("Araçlara iş parçacığı sayısını elle yazma; <code>$SLURM_CPUS_PER_TASK</code> kullan. Böylece betik ile istek her zaman uyumlu olur.", "Don't hard-code thread counts; use <code>$SLURM_CPUS_PER_TASK</code>. Then the script and the request always agree."),
            ("<code>logs/</code> klasörü iş başlamadan <strong>var olmalı</strong>; yoksa Slurm log yazamaz ve iş sessizce başarısız olur.", "The <code>logs/</code> folder <strong>must exist</strong> before the job starts, or Slurm can't write logs and the job fails silently."),
            ("Önce <code>debug</code> kuyruğunda kısa bir deneme yap, sonra asıl işi gönder.", "Do a short trial in the <code>debug</code> partition first, then submit the real job.")])
    ),
    LESSON("l4-arrays", "İş dizileri: çok örnek, tek betik", "Job arrays: many samples, one script",
        P("40 örnek için 40 betik yazmak yerine <strong>iş dizisi</strong> kullan. Slurm aynı betiği 40 kez çalıştırır, her birine farklı bir <code>SLURM_ARRAY_TASK_ID</code> verir (1, 2, 3...). Betik bu numarayla örnek listesinden kendi satırını seçer.",
          "Instead of 40 scripts for 40 samples, use a <strong>job array</strong>. Slurm runs the same script 40 times, giving each a different <code>SLURM_ARRAY_TASK_ID</code> (1, 2, 3...). The script uses that number to pick its line from a sample list.") +
        CODE('#!/bin/bash\n#SBATCH -J fastp\n#SBATCH -p orfoz\n#SBATCH --array=1-8%4              # 8 iş, aynı anda en fazla 4\n#SBATCH -c 56\n#SBATCH --time=0-02:00:00\n#SBATCH -o logs/%x_%A_%a.out       # %A: dizi no, %a: görev no\n\nset -euo pipefail\nsample=$(sed -n "${SLURM_ARRAY_TASK_ID}p" samples.txt)\necho "Bu görev: $sample"\n\nfastp -i raw/${sample}_R1.fastq.gz -I raw/${sample}_R2.fastq.gz \\\n      -o trimmed/${sample}_R1.fq.gz -O trimmed/${sample}_R2.fq.gz \\\n      -w "$SLURM_CPUS_PER_TASK" -j qc/${sample}.json -h qc/${sample}.html') +
        P("<code>sed -n \"5p\" dosya</code> dosyanın yalnızca 5. satırını basar. Betiği gerçek kuyruğa göndermeden yerelde denemek için değişkeni kendin ver:",
          "<code>sed -n \"5p\" file</code> prints only line 5. To test locally without a real queue, set the variable yourself:") +
        CODE('SLURM_ARRAY_TASK_ID=3 bash -c \'sed -n "${SLURM_ARRAY_TASK_ID}p" data/hpc/samples.txt\'') +
        P("Bir komutun önüne <code>DEGISKEN=deger</code> yazmak, değişkeni yalnızca o komut için tanımlar. Burada Slurm'ün yapacağını taklit ediyoruz.", "Putting <code>VARIABLE=value</code> in front of a command sets the variable for that command only. Here we imitate what Slurm would do.")
    ),
    LESSON("l4-truba", "TRUBA'ya özel bilgiler", "TRUBA specifics",
        P("TRUBA, TÜBİTAK ULAKBİM'in ulusal hesaplama altyapısı. Türkiye'deki araştırmacılar ücretsiz hesap alabilir. Aşağıdakiler genel çerçeve; kuyruk adları, sınırlar ve kotalar değişebildiği için <strong>işe başlamadan önce <a href='https://docs.truba.gov.tr' target='_blank'>docs.truba.gov.tr</a>'yi kontrol et</strong>.",
          "TRUBA is TÜBİTAK ULAKBİM's national compute infrastructure; researchers in Türkiye can get a free account. Below is the general picture. Partition names, limits and quotas change, so <strong>check <a href='https://docs.truba.gov.tr' target='_blank'>docs.truba.gov.tr</a> before you start</strong>.") +
        UL([("Hesap için <a href='https://portal.truba.gov.tr' target='_blank'>portal.truba.gov.tr</a> üzerinden başvurulur. Hesap açılınca bağlantı bilgileri e-postayla gelir.", "To get an account, apply via <a href='https://portal.truba.gov.tr' target='_blank'>portal.truba.gov.tr</a>. Connection details arrive by e-mail once approved."),
            ("Bağlanmak için önce TRUBA'nın OpenVPN bağlantısı gerekir; SSH ve Open OnDemand bir sonraki derste.", "Connecting requires TRUBA's OpenVPN first; SSH and Open OnDemand are in the next lesson."),
            ("ARF kümesinde ev dizini <code>/arf/home/$USER</code>, çalışma alanı <code>/arf/scratch/$USER</code>. İşlerini <strong>scratch altından</strong> başlat: TRUBA ev dizininden başlatılan işleri reddedebiliyor. Belgelere göre ikisi için de kullanıcı başına 2 TB ve 500 bin dosya kotası var.", "On the ARF cluster your home is <code>/arf/home/$USER</code>, workspace is <code>/arf/scratch/$USER</code>. Start jobs <strong>from scratch</strong>: TRUBA may reject jobs launched from home. Per the docs, both have a per-user quota of 2 TB and 500k files."),
            ("CPU işleri için ana kuyruk <code>orfoz</code> (düğüm başına 112 çekirdek, en fazla 3 gün). Belgelerdeki örneklerde orfoz için düğüm başına 56'nın katları kadar çekirdek isteniyor. Bir başka CPU kuyruğu <code>hamsi</code> (o da düğüm başına 56 çekirdek ister); kısa denemeler için <code>debug</code> (4 saat), GPU için <code>barbun-cuda</code> ve <code>akya-cuda</code> var. Güncel liste: <code>sinfo</code>.", "The main CPU partition is <code>orfoz</code> (112 cores per node, max 3 days). Examples in the docs request cores in multiples of 56 per node for orfoz. <code>hamsi</code> is another CPU partition (it also requires 56 cores per node); <code>debug</code> (4 h) is for short tests; <code>barbun-cuda</code> and <code>akya-cuda</code> are for GPUs. Current list: <code>sinfo</code>."),
            ("Hazır kurulu yazılımları <code>module avail</code> ile görürsün; ayrıntılar aşağıdaki modül dersinde.", "You can list preinstalled software with <code>module avail</code>; details in the module lesson below."),
            ("TRUBA kaynaklarıyla elde edilen sonuçları yayınladığında makalede TRUBA'ya teşekkür etmen bekleniyor; güncel metni portalda bulabilirsin.", "When you publish results computed on TRUBA you're expected to acknowledge it; the current wording is on the portal.")]) +
        NOTE("orfoz düğümleri büyük ve en az yarım düğüm (56 çekirdek) istenebiliyor. Tek çekirdekle çalışan küçük bir aracı 56 çekirdekle göndermek kaynağı boşa harcar. Küçük işleri ya bir düğümde paralel çalıştır (aşağıdaki \"Bir düğümü dolu kullanmak\" dersindeki gibi <code>xargs -P</code> ile) ya da Nextflow'a bir düğüm ayırıp işleri o düğümün içinde dağıtmasını sağla (Nextflow kursu).",
             "orfoz nodes are big and the minimum request can be half a node (56 cores). Submitting a small single-threaded tool with 56 cores wastes resources. Either run small jobs in parallel within one node (with <code>xargs -P</code>, as in the \"Filling a node\" lesson below) or give Nextflow one node and let it distribute tasks inside it (Nextflow course).", "⚖️", "lab")
    ),
    REPLAY("r4_truba", "TRUBA'da bir iş göndermek, baştan sona", "Submitting a job on TRUBA, end to end",
        "VPN açık, giriş sunucusuna bağlandık. Kuyruklara bakıp bir Kraken2 işi gönderiyor, izliyor ve verimliliğini ölçüyoruz. Çıktılar örnektir; sayılar senin hesabında farklı olur.",
        "VPN on, logged into the login server. We look at partitions, submit a Kraken2 job, watch it and measure its efficiency. Outputs are illustrative; numbers will differ on your account.",
        [("cd /arf/scratch/$USER/ibd_shotgun && pwd", "/arf/scratch/ayse/ibd_shotgun",
          "İlk iş: <b>scratch</b>'e geç. Veri, betikler ve loglar burada; ev dizini küçük ve yavaş.", "First thing: move to <b>scratch</b>. Data, scripts and logs live here; home is small and slow.", "[ayse@giris ~]$"),
         ("sinfo -s", "PARTITION    AVAIL  TIMELIMIT   NODES(A/I/O/T) NODELIST\ndebug           up    4:00:00      12/4/0/16  ...\n[[orfoz]]           up 3-00:00:00   471/21/12/504  orfoz[001-504]\nhamsi           up 3-00:00:00   ...\nbarbun-cuda     up 3-00:00:00   ...\nakya-cuda       up 3-00:00:00   ...",
          "<code>A/I/O/T</code>: kullanımda / boşta / devre dışı / toplam düğüm. Boşta düğüm azsa işin bir süre <code>PD</code> (pending) olarak bekler.", "<code>A/I/O/T</code>: allocated / idle / other / total nodes. With few idle nodes your job waits as <code>PD</code> (pending) for a while.", "[ayse@giris ibd_shotgun]$"),
         ("cat kraken2_M03.sh", "#!/bin/bash\n#SBATCH -J kraken2_M03\n#SBATCH -p orfoz\n#SBATCH -A ayse\n#SBATCH -N 1\n#SBATCH -n 1\n#SBATCH -c 56\n#SBATCH --time=0-04:00:00\n#SBATCH -o logs/%x_%j.out\nset -euo pipefail\napptainer exec --bind /arf/scratch/ayse kraken2.sif \\\n  kraken2 --db db/k2_standard --threads $SLURM_CPUS_PER_TASK --paired --gzip-compressed \\\n  --report kraken2/M03.kreport --output /dev/null \\\n  host_removed/M03_R1.fq.gz host_removed/M03_R2.fq.gz",
          "Betik bir Apptainer konteyneri kullanıyor ve scratch'i bağlıyor. Bellek (<code>--mem</code>) belirtilmemiş; düğümün varsayılanı geçerli olacak. Birazdan bunun önemini göreceğiz.", "The script uses an Apptainer container and binds scratch. No memory (<code>--mem</code>) is set, so the node default applies. We'll see why that matters shortly.", "[ayse@giris ibd_shotgun]$"),
         ("mkdir -p logs && sbatch kraken2_M03.sh", "Submitted batch job [[4821962]]",
          "İş numarasını not et; her şey bu numara üzerinden takip edilir.", "Note the job ID; everything is tracked through it.", "[ayse@giris ibd_shotgun]$"),
         ("squeue -u $USER", "             JOBID PARTITION     NAME     USER ST       TIME  NODES NODELIST(REASON)\n           4821962     orfoz kraken2_     ayse [[PD]]       0:00      1 (Priority)",
          "<b>PD</b> + <b>(Priority)</b>: işin geçerli, sırasını bekliyor. <b>(Resources)</b> boş düğüm yok demek. <b>(QOSMaxCpuPerUserLimit)</b> ise aynı anda kullanabileceğin çekirdek sınırına takıldığını gösterir.", "<b>PD</b> + <b>(Priority)</b>: the job is valid and waiting its turn. <b>(Resources)</b> means no free nodes. <b>(QOSMaxCpuPerUserLimit)</b> means you hit your concurrent-core limit.", "[ayse@giris ibd_shotgun]$"),
         ("squeue -u $USER", "             JOBID PARTITION     NAME     USER ST       TIME  NODES NODELIST(REASON)\n           4821962     orfoz kraken2_     ayse  [[R]]      12:41      1 orfoz117",
          "Artık <b>R</b> (running) ve <code>orfoz117</code> düğümünde. Log dosyasını <code>tail -f logs/kraken2_M03_4821962.out</code> ile canlı izleyebilirsin.", "Now <b>R</b> (running) on node <code>orfoz117</code>. Follow the log live with <code>tail -f logs/kraken2_M03_4821962.out</code>.", "[ayse@giris ibd_shotgun]$"),
         ("sacct -j 4821962 --format=JobID,State,Elapsed,MaxRSS,ExitCode", "JobID           State    Elapsed     MaxRSS ExitCode\n------------ ---------- ---------- ---------- --------\n4821962       [[COMPLETED]]   00:21:07              0:0\n4821962.bat+  COMPLETED   00:21:07   [[71.4G]]      0:0",
          "İş bitti, çıkış kodu 0 (başarılı). <b>MaxRSS</b> işin kullandığı en yüksek bellek: 71 GB. Kraken2 veritabanının tamamını belleğe yükler, yani veritabanı boyutu kadar RAM gerekir. Daha büyük bir veritabanı varsayılan belleği aşıp işi <b>OOM</b> (exit 137) ile öldürebilirdi.", "Done, exit code 0 (success). <b>MaxRSS</b> is the peak memory: 71 GB. Kraken2 loads the whole database into memory, so it needs as much RAM as the database size. A bigger database could exceed the default memory and kill the job with <b>OOM</b> (exit 137).", "[ayse@giris ibd_shotgun]$"),
         ("seff 4821962", "Job ID: 4821962\nState: COMPLETED (exit code 0)\nCores per node: 56\nCPU Utilized: 14:32:10\nCPU Efficiency: [[73.75%]] of 19:42:32 core-walltime\nJob Wall-clock time: 00:21:07\nMemory Utilized: 71.40 GB",
          "%74 CPU verimliliği iyi; Kraken2 iş parçacıklarını iyi kullanıyor. %5 gibi bir değer görseydin aracın tek çekirdek kullandığını, yani 56 çekirdeğin çoğunun boşa gittiğini anlardın.", "74% CPU efficiency is good; Kraken2 uses threads well. Seeing something like 5% would tell you the tool used one core and most of the 56 were wasted.", "[ayse@giris ibd_shotgun]$")],
        term="ayse@giris — TRUBA (örnek)",
        alt=("TRUBA hesabın varsa ilk işin olarak scratch alanında aşağıdaki gibi küçük bir deneme betiği yaz (<code>nano deneme.sh</code>), <code>mkdir -p logs</code> ile log klasörünü aç, <code>sbatch deneme.sh</code> ile gönder ve <code>squeue -u $USER</code>, sonra <code>sacct</code> ile izle. Çekirdek sayısını <code>debug</code> kuyruğunun TRUBA belgelerindeki kuralına göre ayarla. Gerçek veriyle çalışmadan önce mentorunla kaynak isteğini konuş.<pre>#!/bin/bash\n#SBATCH -J deneme\n#SBATCH -p debug\n#SBATCH -A kullanici_adi\n#SBATCH -N 1\n#SBATCH -n 1\n#SBATCH -c 56\n#SBATCH --time=00:05:00\n#SBATCH -o logs/%x_%j.out\n\nhostname        # hangi düğümde çalıştığını yazar\nsleep 60\necho bitti</pre><code>logs/</code> içindeki çıktı dosyasında bir düğüm adı ve <code>bitti</code> görmelisin.",
             "If you have a TRUBA account, as your first job write a small test script like the one below in your scratch space (<code>nano test.sh</code>), create the log folder with <code>mkdir -p logs</code>, submit it with <code>sbatch test.sh</code> and follow it with <code>squeue -u $USER</code>, then <code>sacct</code>. Set the core count according to the <code>debug</code> partition's rule in the TRUBA docs. Talk to your mentor about resource requests before running real data.<pre>#!/bin/bash\n#SBATCH -J test\n#SBATCH -p debug\n#SBATCH -A username\n#SBATCH -N 1\n#SBATCH -n 1\n#SBATCH -c 56\n#SBATCH --time=00:05:00\n#SBATCH -o logs/%x_%j.out\n\nhostname        # prints which node it ran on\nsleep 60\necho done</pre>The output file in <code>logs/</code> should show a node name and <code>done</code>.")),
    EX("l4_array", "Dizi görevinin örneği", "Which sample does the array task get?",
       "<code>data/hpc/samples.txt</code> kullanılan bir iş dizisinde <code>SLURM_ARRAY_TASK_ID=6</code> olan görev <strong>hangi örneği</strong> işler?",
       "In a job array that uses <code>data/hpc/samples.txt</code>, which <strong>sample</strong> does the task with <code>SLURM_ARRAY_TASK_ID=6</code> process?",
       "Dosya sıralı değil! Dizi görev numarası, dosyadaki satır numarasıdır.", "The file isn't sorted! The task ID is the line number in the file.",
       'sed -n "6p" data/hpc/samples.txt', ph=("örnek adı", "sample name")),
    EX("l4_pending_ayse", "Kuyrukta kim bekliyor?", "Who is waiting in the queue?",
       "<code>data/hpc/squeue_snapshot.txt</code> bir <code>squeue</code> çıktısı. Kullanıcı <code>ayse</code>'nin <strong>bekleyen (PD)</strong> kaç işi var?",
       "<code>data/hpc/squeue_snapshot.txt</code> is a <code>squeue</code> output. How many <strong>pending (PD)</strong> jobs does user <code>ayse</code> have?",
       "Sütunlar boşlukla ayrılmış. 4. sütun kullanıcı, 5. sütun durum.", "Columns are whitespace-separated. Column 4 is the user, column 5 the state.",
       "awk '$4 == \"ayse\" && $5 == \"PD\"' data/hpc/squeue_snapshot.txt | wc -l", ph=("sayı", "number")),
    EX("l4_exit", "İş neden çöktü?", "Why did the job die?",
       "<code>data/hpc/slurm-4821937.out</code> yarıda kalmış bir Kraken2 işinin log'u. İşin bittiği satırdaki <strong>çıkış kodu</strong> kaç? (Sonra o satırın biraz üstüne bak ve nedenini düşün.)",
       "<code>data/hpc/slurm-4821937.out</code> is the log of a Kraken2 job that died midway. What is the <strong>exit code</strong> on the line where it ended? (Then look a bit above and think about why.)",
       "Log'un sonuna bak. <code>grep -i error</code> de işe yarar.", "Look at the end of the log. <code>grep -i error</code> helps too.",
       "tail -n 4 data/hpc/slurm-4821937.out\ngrep -i -E 'error|oom|exit' data/hpc/slurm-4821937.out", ph=("sayı", "number"),
       sol_note=("137 = 128 + 9 (SIGKILL). Slurm işi bellek sınırını aştığı için öldürdü (<em>oom_kill</em>). Çözüm: <code>#SBATCH --mem=...</code> ile daha fazla bellek iste ya da daha küçük bir veritabanı kullan.", "137 = 128 + 9 (SIGKILL). Slurm killed the job for exceeding its memory limit (<em>oom_kill</em>). Fix: request more memory with <code>#SBATCH --mem=...</code> or use a smaller database.")),
    QUIZ("q4", "Seviye 4 sınavı", "Level 4 quiz", [
        ("TRUBA'ya bağlandın. 30 GB'lık bir dosyayı sıkıştırman gerekiyor. Nerede çalıştırırsın?", "You're on TRUBA and need to compress a 30 GB file. Where do you run it?",
         [("Giriş sunucusunda, hemen", "On the login node, right away"), ("sbatch ya da srun ile bir hesaplama düğümünde", "On a compute node via sbatch or srun"), ("Kendi dizüstümde", "On my laptop")], 1,
         "Giriş düğümü herkesin ortak kapısı. Ağır işler hesaplama düğümlerinde çalışır.", "The login node is everyone's shared door. Heavy work runs on compute nodes."),
        ("<code>squeue</code> çıktısında işin <code>PD (Resources)</code> görünüyor. Bu ne demek?", "<code>squeue</code> shows your job as <code>PD (Resources)</code>. What does that mean?",
         [("İşinde hata var", "Your job has an error"), ("Uygun boş kaynak yok, bekliyor", "No suitable free resources yet; it's waiting"), ("İş bitti", "The job finished")], 1,
         "Bekleme normaldir. Daha az kaynak ya da daha kısa süre istemek bekleme süresini kısaltabilir.", "Waiting is normal. Asking for fewer resources or less time can shorten the wait."),
        ("İş 'exit code 137' ve 'oom_kill' ile bitti. İlk yapılacak?", "A job ended with 'exit code 137' and 'oom_kill'. First thing to do?",
         [("Süreyi uzatmak", "Increase the time limit"), ("Daha fazla bellek istemek", "Request more memory"), ("Çekirdek sayısını azaltmak", "Reduce cores")], 1,
         "OOM = out of memory. Süre aşımında <code>TIMEOUT</code> durumunu görürdün.", "OOM = out of memory. A time-out would show state <code>TIMEOUT</code>."),
        ("Betikte iş parçacığı sayısını nasıl vermelisin?", "How should a script pass the thread count?",
         [("--threads 64 diye sabit yazarak", "Hard-code --threads 64"), ("--threads $SLURM_CPUS_PER_TASK", "--threads $SLURM_CPUS_PER_TASK"), ("Hiç vermeyerek", "Leave it out")], 1,
         "İstenen çekirdek sayısıyla otomatik eşleşir; fazlası işi yavaşlatır, azı kaynağı boşa harcar.", "It automatically matches what you requested; more oversubscribes, fewer wastes resources."),
    ]),
    ])

# =====================================================================
# SEVİYE 5 — Nextflow ve nf-core
# =====================================================================
L5 = LEVEL(5, "level-5", "Nextflow ve nf-core", "Nextflow and nf-core",
    "İş akışı yöneticisi mantığı, ilk pipeline'ın, nf-core/ampliseq, taxprofiler ve mag.",
    "Workflow manager concepts, your first pipeline, nf-core/ampliseq, taxprofiler and mag.",
    "Labdaki 16S ve shotgun analizlerinin çoğu nf-core pipeline'larıyla yapılıyor. Burada onları çalıştırmayı, ayarlamayı ve hata çıkınca kaldığı yerden sürdürmeyi öğreneceksin.",
    "Most of the lab's 16S and shotgun analyses run on nf-core pipelines. Here you learn to run them, configure them and resume them after a failure.",
    "4–5 saat", "4–5 hours",
    [("Process, channel ve work dizininin ne olduğunu bileceksin.", "Know what a process, a channel and the work directory are."),
     ("Kendi bilgisayarında küçük bir Nextflow pipeline'ı çalıştırıp <code>-resume</code> kullanacaksın.", "Run a small Nextflow pipeline on your machine and use <code>-resume</code>."),
     ("Bir nf-core pipeline'ını sürüm sabitleyerek, doğru profil ve samplesheet ile başlatacaksın.", "Launch an nf-core pipeline with a pinned version, the right profile and a samplesheet."),
     ("Kümeye özel bir config dosyası yazacaksın.", "Write a cluster-specific config file.")],
    [
    LESSON("l5-why", "Neden bir iş akışı yöneticisi?", "Why a workflow manager?",
        P("Bir shotgun analizi QC, host temizleme, taksonomi ve fonksiyon adımlarından oluşur; her adım onlarca örnek için çalışır. Bunu elle yazılmış betiklerle takip etmek zorlaşır; bir adım yarıda kalınca neyin bittiğini bulmak saatler alır. <strong>Nextflow</strong> bu işleri üstlenir:",
          "A shotgun analysis has QC, host removal, taxonomy and function steps, each run for dozens of samples. Tracking that with hand-written scripts gets hard; when a step stops halfway, working out what finished takes hours. <strong>Nextflow</strong> handles this:") +
        UL([("Adımlar arası bağımlılıkları ve <strong>paralelliği</strong> çözer: 40 örneği aynı anda çalıştırır.", "Resolves dependencies between steps and runs them <strong>in parallel</strong>: 40 samples at once."),
            ("Aynı pipeline'ı dizüstünde, güçlü bir masaüstünde ya da Slurm kümesinde <strong>kodunu değiştirmeden</strong> çalıştırır. Değişen tek şey config.", "Runs the same pipeline on a laptop, a powerful desktop or a Slurm cluster <strong>without code changes</strong>; only the config differs."),
            ("Her adımı conda ya da konteyner içinde çalıştırır: sürümler sabit kalır.", "Runs each step in conda or a container, so versions stay fixed."),
            ("Bir adım çökerse <code>-resume</code> ile <strong>yalnızca kalan adımları</strong> çalıştırır.", "If a step crashes, <code>-resume</code> reruns <strong>only what's left</strong>.")]) +
        MINIS([("process", "process", "Tek bir iş birimi: girdisi, çıktısı ve çalışacak komutu (script) var. Örn. FASTQC.", "One unit of work with inputs, outputs and a script to run. E.g. FASTQC."),
               ("channel", "channel", "Process'ler arasında veri taşıyan kuyruk. Her eleman (ör. bir örnek) ayrı bir görev başlatır.", "A queue carrying data between processes. Each element (e.g. a sample) launches a separate task."),
               ("work/", "work/", "Her görev <code>work/ab/12cd...</code> altında kendi klasöründe çalışır. Hata ayıklarken bakacağın yer burası.", "Every task runs in its own folder under <code>work/ab/12cd...</code>. The place to look when debugging."),
               ("config ve profile", "config and profile", "Nerede ve nasıl çalışacağı: executor (local/slurm), konteyner motoru, kaynaklar. <code>-profile</code> ile seçilir.", "Where and how to run: executor (local/slurm), container engine, resources. Selected with <code>-profile</code>.")])
    ),
    LESSON("l5-install", "Kurulum ve ilk pipeline", "Install and your first pipeline",
        P("Nextflow Java ile çalışır; en kolay kurulum conda ile, Java'yı da kendisi getirir:", "Nextflow runs on Java; the easiest install is conda, which brings Java along:") +
        CODE("conda create -n nextflow -c bioconda -c conda-forge nextflow -y\nconda activate nextflow\nnextflow -version") +
        P("Veri paketindeki <code>workflows/count_reads.nf</code> iki adımlı oyuncak bir pipeline: her FASTQ dosyasında belirli uzunluğun üstündeki okumaları sayar (<code>COUNT_READS</code>), sonra sonuçları tek tabloda toplar (<code>SUMMARY</code>). Önce kodu oku:",
          "The data package's <code>workflows/count_reads.nf</code> is a two-step toy pipeline: it counts reads above a length in each FASTQ (<code>COUNT_READS</code>), then merges the results into one table (<code>SUMMARY</code>). Read the code first:") +
        CODE("cd ~/projects/starterpack-data\nless workflows/count_reads.nf      # q ile çık", "cd ~/projects/starterpack-data\nless workflows/count_reads.nf      # quit with q") +
        H4("Kodu parça parça okumak", "Reading the code piece by piece") +
        P("Dosya üç kısımdan oluşur: parametreler, process'ler ve bunları birbirine bağlayan <code>workflow</code> bloğu.", "The file has three parts: parameters, processes and the <code>workflow</code> block that wires them together.") +
        CODE('params.reads   = "data/16s/reads/*_R1.fastq.gz"   // varsayılan değer; --reads ile değişir\nparams.min_len = 0\nparams.outdir  = "results"',
             'params.reads   = "data/16s/reads/*_R1.fastq.gz"   // default value; --reads overrides it\nparams.min_len = 0\nparams.outdir  = "results"') +
        CODE('process COUNT_READS {\n    tag "${sample}"                 // log\'da görevin yanında görünen ad\n    cpus 1                          // bu görevin istediği kaynaklar\n    memory \'500 MB\'\n\n    input:\n    tuple val(sample), path(fastq)  // her görev bir (örnek adı, dosya) çifti alır\n\n    output:\n    path "${sample}.count.tsv"      // görevin ürettiği dosya\n\n    script:                         // görevin çalıştıracağı bash komutları\n    """\n    n=\\$(zcat ${fastq} | awk ... | wc -l)\n    printf "%s\\\\t%s\\\\n" "${sample}" "\\$n" > ${sample}.count.tsv\n    """\n}',
             'process COUNT_READS {\n    tag "${sample}"                 // name shown next to the task in the log\n    cpus 1                          // resources this task asks for\n    memory \'500 MB\'\n\n    input:\n    tuple val(sample), path(fastq)  // each task receives a (sample name, file) pair\n\n    output:\n    path "${sample}.count.tsv"      // the file the task produces\n\n    script:                         // the bash commands the task runs\n    """\n    n=\\$(zcat ${fastq} | awk ... | wc -l)\n    printf "%s\\\\t%s\\\\n" "${sample}" "\\$n" > ${sample}.count.tsv\n    """\n}') +
        UL([("<code>script:</code> bloğu, bash'te yazdığın komutların aynısıdır. <code>${fastq}</code> gibi ifadeleri Nextflow doldurur; bash'in kendi değişkenleri (<code>\\$n</code>) Nextflow karışmasın diye ters bölüyle yazılır.", "The <code>script:</code> block is the same bash you'd write yourself. Nextflow fills in expressions like <code>${fastq}</code>; bash's own variables (<code>\\$n</code>) are escaped with a backslash so Nextflow leaves them alone."),
            ("<code>SUMMARY</code> process'i aynı yapıda: bütün sayım dosyalarını alıp tek tablo yapar. <code>publishDir</code> sonucu <code>results/</code> klasörüne kopyalar; diğer her şey <code>work/</code> içinde kalır.", "The <code>SUMMARY</code> process has the same shape: it takes all count files and builds one table. <code>publishDir</code> copies the result into <code>results/</code>; everything else stays in <code>work/</code>.")]) +
        CODE('workflow {\n    reads_ch = channel\n        .fromPath(params.reads, checkIfExists: true)       // eşleşen her dosya kanala bir eleman olarak girer\n        .map { f -> tuple(f.name.replaceAll(/_R[12]\\.fastq\\.gz$/, \'\'), f) }   // dosya adından örnek adını çıkar\n\n    COUNT_READS(reads_ch)                       // kanaldaki her eleman için bir görev\n    SUMMARY(COUNT_READS.out.collect())          // collect: bütün çıktıları tek listede topla, tek görev\n}',
             'workflow {\n    reads_ch = channel\n        .fromPath(params.reads, checkIfExists: true)       // every matching file enters the channel as one item\n        .map { f -> tuple(f.name.replaceAll(/_R[12]\\.fastq\\.gz$/, \'\'), f) }   // derive the sample name from the file name\n\n    COUNT_READS(reads_ch)                       // one task per item in the channel\n    SUMMARY(COUNT_READS.out.collect())          // collect: gather all outputs into one list, one task\n}') +
        P("Sekiz dosya olduğu için <code>COUNT_READS</code> sekiz kez, <code>SUMMARY</code> bir kez çalışır. Nextflow'da \"hangi adım kaç kez, hangi sırayla\" sorusunun cevabı kanallarda saklıdır. Şimdi çalıştır:",
          "With eight files, <code>COUNT_READS</code> runs eight times and <code>SUMMARY</code> once. In Nextflow, \"which step runs how often and in what order\" is answered by the channels. Now run it:") +
        CODE("nextflow run workflows/count_reads.nf \\\n    --reads 'data/16s/reads/*_R1.fastq.gz' \\\n    --min_len 200\n\ncat results/read_counts.tsv") +
        UL([("<code>--reads</code> gibi <strong>çift tireli</strong> seçenekler pipeline parametreleridir (<code>params.reads</code>). <code>-resume</code>, <code>-profile</code> gibi <strong>tek tireli</strong> olanlar Nextflow'un kendi seçenekleridir. Bu ikisi sık karıştırılır.", "<strong>Double-dash</strong> options like <code>--reads</code> are pipeline parameters (<code>params.reads</code>). <strong>Single-dash</strong> ones like <code>-resume</code>, <code>-profile</code> belong to Nextflow itself. People mix the two up a lot."),
            ("Joker karakterli yolu <strong>tek tırnak</strong> içine al; yoksa kabuk onu Nextflow'dan önce genişletir.", "Put globbed paths in <strong>single quotes</strong>, or the shell expands them before Nextflow sees them."),
            ("Şimdi aynı komutu sonuna <code>-resume</code> ekleyerek tekrar çalıştır: görevlerin <code>cached</code> olarak geçtiğini göreceksin.", "Now rerun the same command with <code>-resume</code> at the end: tasks show up as <code>cached</code>.")]) +
        NOTE("İş bittikten sonra <code>work/</code> klasörü büyük yer kaplar. Sonuçları kontrol ettikten sonra <code>nextflow clean -f</code> ya da <code>rm -rf work/</code> ile temizle. Bunu yaparsan <code>-resume</code> artık çalışmaz.",
             "After a run, <code>work/</code> takes up lots of space. Once you've checked results, clean it with <code>nextflow clean -f</code> or <code>rm -rf work/</code>. After that, <code>-resume</code> no longer works.", "🧹")
    ),
    EX("l5_nf_total", "İlk Nextflow koşun", "Your first Nextflow run",
       "<code>count_reads.nf</code>'yi <code>--min_len 200</code> ile tüm R1 dosyalarında çalıştır. <code>results/read_counts.tsv</code> dosyasındaki <strong>TOTAL</strong> değeri kaç?",
       "Run <code>count_reads.nf</code> on all R1 files with <code>--min_len 200</code>. What is the <strong>TOTAL</strong> in <code>results/read_counts.tsv</code>?",
       "Komut derste var. Nextflow çalışmazsa <code>java -version</code> ile Java'nın gelip gelmediğine bak.", "The command is in the lesson. If Nextflow fails, check Java with <code>java -version</code>.",
       "conda activate nextflow\ncd ~/projects/starterpack-data\nnextflow run workflows/count_reads.nf --reads 'data/16s/reads/*_R1.fastq.gz' --min_len 200\ngrep TOTAL results/read_counts.tsv", ph=("sayı", "number")),
    LESSON("l5-nfcore", "nf-core: topluluk pipeline'ları", "nf-core: community pipelines",
        P("<a href='https://nf-co.re' target='_blank'>nf-core</a>, test edilmiş ve belgelenmiş Nextflow pipeline'larından oluşan bir topluluk koleksiyonu. Mikrobiyom analizleri için en önemlileri:",
          "<a href='https://nf-co.re' target='_blank'>nf-core</a> is a community collection of tested, documented Nextflow pipelines. The most important ones for microbiome work:") +
        MINIS([("nf-core/ampliseq", "nf-core/ampliseq", "16S/18S/ITS amplikon: cutadapt → DADA2 → taksonomi (SILVA, GTDB...) → QIIME 2 analizleri.", "16S/18S/ITS amplicons: cutadapt → DADA2 → taxonomy (SILVA, GTDB...) → QIIME 2 analyses."),
               ("nf-core/taxprofiler", "nf-core/taxprofiler", "Shotgun taksonomik profil: QC, host temizleme, Kraken2/Bracken, MetaPhlAn ve başka araçları paralel çalıştırır, tabloları standartlaştırır.", "Shotgun taxonomic profiling: QC, host removal, Kraken2/Bracken, MetaPhlAn and more in parallel, with standardised tables."),
               ("nf-core/mag", "nf-core/mag", "Shotgun'dan genom: assembly (MEGAHIT/SPAdes), binning, kalite (CheckM2...), sınıflandırma (GTDB-Tk).", "Genomes from shotgun: assembly (MEGAHIT/SPAdes), binning, quality (CheckM2...), classification (GTDB-Tk).")]) +
        H4("Bir nf-core komutunun parçaları", "Parts of an nf-core command") +
        CODE("nextflow run nf-core/ampliseq \\\n    -r 2.15.0 \\\n    -profile apptainer \\\n    --input samplesheet.tsv \\\n    --metadata metadata.tsv \\\n    --FW_primer GTGYCAGCMGCCGCGGTAA \\\n    --RV_primer GGACTACNVGGGTWTCTAAT \\\n    --outdir results_ampliseq \\\n    -resume") +
        UL([("<code>-r</code>: <strong>sürümü her zaman sabitle</strong>. Yazmazsan en son geliştirme sürümü çalışır ve altı ay sonra aynı sonucu alamazsın. Güncel sürümü pipeline'ın nf-co.re sayfasından kontrol et; sürüm numarasını makalenin yöntem bölümüne de yaz.", "<code>-r</code>: <strong>always pin the version</strong>. Without it you get the latest code and won't reproduce results six months later. Check the current release on the pipeline's nf-co.re page, and cite the version in your methods."),
            ("<code>-profile test,apptainer</code>: gerçek veriden önce küçük test verisiyle kurulumunu doğrula.", "<code>-profile test,apptainer</code>: validate your setup on small test data before real data."),
            ("Her pipeline'ın kendi samplesheet formatı ve parametreleri var. <strong>Usage</strong> ve <strong>Parameters</strong> sekmelerini oku; tahminle parametre yazma.", "Every pipeline has its own samplesheet format and parameters. Read the <strong>Usage</strong> and <strong>Parameters</strong> tabs; don't guess."),
            ("Çok sayıda parametreyi <code>-params-file params.yaml</code> içine koy ve o dosyayı Git'te tut. Hangi ayarla çalıştırdığının kaydı olur.", "Put many parameters in <code>-params-file params.yaml</code> and keep it in Git. You get a record of what you ran.")]) +
        H4("Kümede çalıştırmak: config", "Running on a cluster: config") +
        P("Kümene göre bir config dosyası yaz ve <code>-c</code> ile ver. Veri paketinde <code>workflows/nextflow.config</code> içinde bir <code>slurm_example</code> profili var. nf-core pipeline'ları için de benzer bir dosya:",
          "Write a config for your cluster and pass it with <code>-c</code>. The data package's <code>workflows/nextflow.config</code> has a <code>slurm_example</code> profile. For nf-core pipelines, a similar file:") +
        P("Config dosyaları Nextflow'un kendi sözdizimini kullanır: süslü parantezli bloklar (<code>process { ... }</code>) ve <code>anahtar = değer</code> satırları. <code>//</code> ile başlayan satırlar yorumdur.", "Config files use Nextflow's own syntax: blocks in curly braces (<code>process { ... }</code>) and <code>key = value</code> lines. Lines starting with <code>//</code> are comments.") +
        CODE("// truba.config — ÖRNEK, kendi hesabına göre düzenle\nprocess {\n    executor       = 'slurm'\n    queue          = 'orfoz'\n    clusterOptions = '-A kullanici_adi'\n    resourceLimits = [ cpus: 112, memory: 250.GB, time: 72.h ]\n}\nexecutor {\n    queueSize       = 20\n    submitRateLimit = '10 sec'\n}\napptainer {\n    enabled    = true\n    autoMounts = true\n    cacheDir   = '/arf/scratch/kullanici_adi/apptainer_cache'\n}") +
        NOTE("Nextflow'un kendisi (ana süreç) günlerce çalışabilir. Onu giriş sunucusunda bırakma: küçük bir Slurm işi içinde ya da kendi makinende <code>tmux</code> içinde başlat. TRUBA'da en az kaynak isteği büyük olduğu için alternatif bir yol, bir orfoz düğümü ayırıp pipeline'ı o düğümün içinde <code>-profile apptainer</code> (local executor) ile çalıştırmaktır. Hangisinin uygun olduğunu mentorunla konuş.",
             "The Nextflow head process can run for days. Don't leave it on the login node: start it inside a small Slurm job or in <code>tmux</code> on your own machine. Because the minimum request on TRUBA is large, an alternative is to allocate one orfoz node and run the pipeline inside it with <code>-profile apptainer</code> (local executor). Discuss which fits with your mentor.", "🧠", "lab")
    ),
    REPLAY("r5_ampliseq", "nf-core/ampliseq: çalıştırma, çökme ve -resume", "nf-core/ampliseq: run, crash and -resume",
        "Bir 16S çalışmasını ampliseq ile çalıştırıyoruz. Bir adım bellek yetmediği için çöküyor; config'i düzeltip kaldığımız yerden devam ediyoruz. Çıktı kısaltılmıştır.",
        "We run a 16S study with ampliseq. One step crashes for lack of memory; we fix the config and resume. Output is abridged.",
        [("cat samplesheet.tsv | head -4", "sampleID\tforwardReads\treverseReads\trun\nS01\t/arf/scratch/ayse/ibd16s/raw/S01_R1.fastq.gz\t/arf/scratch/ayse/ibd16s/raw/S01_R2.fastq.gz\trun1\nS02\t/arf/scratch/ayse/ibd16s/raw/S02_R1.fastq.gz\t/arf/scratch/ayse/ibd16s/raw/S02_R2.fastq.gz\trun1",
          "ampliseq'in samplesheet'i sekmeli: örnek adı, ileri ve geri okuma yolları ve sekanslama koşusu. <b>run</b> sütunu önemli: DADA2 hata modellerini her koşu için ayrı öğrenir.", "ampliseq's samplesheet is tab-separated: sample name, forward and reverse read paths, and sequencing run. The <b>run</b> column matters: DADA2 learns error models per run."),
         ("nextflow run nf-core/ampliseq -r 2.15.0 -profile apptainer -c truba.config --input samplesheet.tsv --metadata metadata.tsv --FW_primer GTGYCAGCMGCCGCGGTAA --RV_primer GGACTACNVGGGTWTCTAAT --outdir results",
          " N E X T F L O W   ~  version 26.10.7\nLaunching `https://github.com/nf-core/ampliseq` [elegant_curie] - revision: 1a2b3c4 [[[2.15.0]]]\n\nexecutor >  slurm (41)\n[3f/1a2b3c] NFCORE_AMPLISEQ:AMPLISEQ:FASTQC (S01)                    [100%] 16 of 16 ✔\n[a1/0c9e11] NFCORE_AMPLISEQ:AMPLISEQ:CUTADAPT_WORKFLOW:CUTADAPT_BASIC [100%] 16 of 16 ✔\n[7d/52aa10] NFCORE_AMPLISEQ:AMPLISEQ:DADA2_PREPROCESSING:DADA2_QUALITY [100%] 2 of 2 ✔\n[c2/9f8e71] NFCORE_AMPLISEQ:AMPLISEQ:DADA2_PREPROCESSING:DADA2_FILTNTRIM [100%] 16 of 16 ✔\n[e4/11d0b3] NFCORE_AMPLISEQ:AMPLISEQ:DADA2_ERR (run1)                [100%] 2 of 2 ✔\n[9b/3c6d02] NFCORE_AMPLISEQ:AMPLISEQ:DADA2_DENOISING (run1)          [ 50%] 1 of 2\n[[ERROR ~ Error executing process > 'NFCORE_AMPLISEQ:AMPLISEQ:DADA2_DENOISING (run2)']]\n\nCaused by:\n  Process `DADA2_DENOISING (run2)` terminated with an error exit status ([[137]])\n\nWork dir:\n  /arf/scratch/ayse/ibd16s/work/[[9b/3c6d02f4e8...]]",
          "Sürüm (<b>2.15.0</b>) log'un başında yazıyor; bunu kayda geçir. Çöken adım <b>DADA2_DENOISING (run2)</b>, çıkış kodu <b>137</b>, yani bellek yetmemiş. Ayrıntılar için Nextflow'un verdiği <b>work dir</b>'e bakacağız.", "The version (<b>2.15.0</b>) is printed at the top; record it. The failing step is <b>DADA2_DENOISING (run2)</b> with exit <b>137</b>: out of memory. For details we'll look in the <b>work dir</b> Nextflow gives us."),
         ("ls -a work/9b/3c6d02f4e8*/", ".  ..  [[.command.sh]]  .command.run  [[.command.log]]  .command.err  .command.out  [[.exitcode]]  run2_1.filt.fastq.gz ...",
          "Her görev klasöründe: <code>.command.sh</code> çalıştırılan asıl komut, <code>.command.log</code>/<code>.command.err</code> çıktı ve hatalar, <code>.exitcode</code> çıkış kodu. Bir görev çökünce bu klasöre girip <code>cat .command.err</code> ile hatayı oku.", "In every task folder: <code>.command.sh</code> is the actual command, <code>.command.log</code>/<code>.command.err</code> are output and errors, <code>.exitcode</code> the exit code. When a task crashes, go into this folder and read the error with <code>cat .command.err</code>."),
         ("cat >> truba.config <<'EOF'\nprocess { withName: 'DADA2_DENOISING' { memory = 120.GB } }\nEOF", "",
          "<code>cat &gt;&gt; dosya &lt;&lt;'EOF'</code> ile <code>EOF</code> arasındaki satırlar dosyanın sonuna eklenir (bu yapıya <em>heredoc</em> denir); aynı satırı nano ile de ekleyebilirdik. Yalnızca o process için belleği artırıyoruz. <code>withName</code> belirli bir adımın kaynaklarını değiştirmenin standart yolu; pipeline kodunu değiştirmeye gerek yok.", "The lines between <code>cat &gt;&gt; file &lt;&lt;'EOF'</code> and <code>EOF</code> are appended to the file (this is called a <em>heredoc</em>); we could have added the line with nano too. We raise memory for that process only. <code>withName</code> is the standard way to change one step's resources without touching the pipeline code."),
         ("nextflow run nf-core/ampliseq -r 2.15.0 -profile apptainer -c truba.config --input samplesheet.tsv --metadata metadata.tsv --FW_primer GTGYCAGCMGCCGCGGTAA --RV_primer GGACTACNVGGGTWTCTAAT --outdir results [[-resume]]",
          "executor >  slurm (24)\n[3f/1a2b3c] ...:FASTQC (S01)                   [100%] 16 of 16, [[cached: 16]] ✔\n[a1/0c9e11] ...:CUTADAPT_BASIC (S01)          [100%] 16 of 16, [[cached: 16]] ✔\n[c2/9f8e71] ...:DADA2_FILTNTRIM               [100%] 16 of 16, cached: 16 ✔\n[e4/11d0b3] ...:DADA2_ERR (run2)              [100%] 2 of 2, cached: 2 ✔\n[5e/8a1f22] ...:DADA2_DENOISING (run2)        [100%] 2 of 2, cached: 1 ✔\n[0c/77b0e9] ...:DADA2_RMCHIMERA               [100%] 1 of 1 ✔\n[b8/4410ac] ...:DADA2_TAXONOMY                [100%] 1 of 1 ✔\n[2d/90c1e8] ...:QIIME2_DIVERSITY:...          [100%] 6 of 6 ✔\n[f1/ab3301] ...:SUMMARY_REPORT                [100%] 1 of 1 ✔\n-[nf-core/ampliseq] [[Pipeline completed successfully]]-\nDuration    : 1h 12m 3s\nSucceeded   : 24\nCached      : 52",
          "<b>-resume</b> sayesinde 52 görev önbellekten geldi; yalnızca kalan 24 görev çalıştı. Aynı komut, aynı <code>work/</code> klasörü ve aynı girdiler olduğu sürece işe yarar.", "Thanks to <b>-resume</b>, 52 tasks came from cache and only the remaining 24 ran. It works as long as the command, the <code>work/</code> folder and the inputs are the same."),
         ("ls results/", "barrnap  cutadapt  [[dada2]]  fastqc  input  multiqc  pipeline_info  [[qiime2]]  [[summary_report]]",
          "<code>dada2/</code> altında ASV tablosu ve taksonomi, <code>qiime2/</code> altında çeşitlilik analizleri, <code>summary_report/</code> altında tüm koşunun HTML raporu. <code>pipeline_info/</code> içindeki yazılım sürümlerini makaleye eklemeyi unutma.", "<code>dada2/</code> holds the ASV table and taxonomy, <code>qiime2/</code> the diversity analyses, <code>summary_report/</code> an HTML report of the whole run. Don't forget the software versions in <code>pipeline_info/</code> for your paper.")],
        term="ayse@giris — nf-core/ampliseq (örnek)",
        alt=("Erişimin varsa önce kurulumunu test et: <code>nextflow run nf-core/ampliseq -r 2.15.0 -profile test,apptainer --outdir test_out</code>. Test verisi küçüktür; güçlü bir masaüstü bilgisayarda da çalışır.", "If you have access, test your setup first: <code>nextflow run nf-core/ampliseq -r 2.15.0 -profile test,apptainer --outdir test_out</code>. The test data is small and also runs on a powerful desktop.")),
    QUIZ("q5", "Nextflow sınavı", "Nextflow quiz", [
        ("<code>nextflow run x.nf -resume --outdir res</code> komutunda pipeline parametresi hangisi?", "In <code>nextflow run x.nf -resume --outdir res</code>, which is a pipeline parameter?",
         [("-resume", "-resume"), ("--outdir", "--outdir"), ("İkisi de", "Both")], 1,
         "Çift tire pipeline parametresi, tek tire Nextflow seçeneği.", "Double dash is a pipeline parameter, single dash a Nextflow option."),
        ("Bir görev çöktü. Hatanın ayrıntısını en hızlı nerede bulursun?", "A task crashed. Where do you find the details fastest?",
         [("results/ klasöründe", "In results/"), ("Görevin work/ klasöründeki .command.err dosyasında", "In .command.err inside the task's work/ folder"), ("nextflow.config içinde", "In nextflow.config")], 1,
         "Nextflow hata mesajında work dir yolunu verir.", "Nextflow prints the work dir path in the error message."),
        ("nf-core pipeline'ı çalıştırırken <code>-r</code> neden önemli?", "Why does <code>-r</code> matter when running an nf-core pipeline?",
         [("Hızı artırır", "It speeds things up"), ("Sürümü sabitler, sonuç tekrarlanabilir olur", "It pins the version so results are reproducible"), ("Raporu açar", "It opens the report")], 1,
         "Sürüm belirtmezsen pipeline güncellendiğinde farklı kod çalıştırırsın.", "Without a version you run different code whenever the pipeline is updated."),
        ("<code>work/</code> klasörünü sildin. Sonra ne olur?", "You deleted <code>work/</code>. What happens next?",
         [("Hiçbir şey değişmez", "Nothing changes"), ("results/ silinir", "results/ gets deleted"), ("-resume artık önbelleği kullanamaz; her şey baştan çalışır", "-resume can no longer use the cache; everything reruns")], 2,
         "Önbellek work/ içindedir. Silmeden önce sonuçlarının tamam olduğundan emin ol.", "The cache lives in work/. Make sure your results are complete before deleting it."),
    ]),
    ])

LEVELS_B = [L3, L4, L5]
