from helpers import *

# =====================================================================
# SEVİYE 0 — Başlangıç
# =====================================================================
L0 = LEVEL(0, "level-0", "Başlangıç: bilgisayarını hazırla", "Getting started: set up your machine",
    "Neden Linux, kurulum (WSL/macOS), SSH anahtarı, alıştırma verisi.",
    "Why Linux, setup (WSL/macOS), SSH keys, cloning this repo.",
    "Çalışan bir Linux terminali, GitHub'a SSH anahtarı ve bu reponun bilgisayarındaki kopyası. Sonraki her şey bunların üzerine kurulu.",
    "A working Linux terminal, an SSH key on GitHub and a local copy of this repo. Everything after this builds on them.",
    "1–2 saat", "1–2 hours",
    [("Bilgisayarında bir Linux terminali açabileceksin (WSL, macOS ya da Linux).", "Open a Linux terminal on your machine (WSL, macOS or Linux)."),
     ("SSH anahtarı oluşturup GitHub hesabına ekleyeceksin.", "Create an SSH key and add it to your GitHub account."),
     ("Alıştırma verisini indirip açacaksın.", "Download and unpack the exercise data.")],
    [
    LESSON("l0-why", "Neden Linux? Hangi dağıtım?", "Why Linux? Which distro?",
        P("Biyoinformatikte bir şekilde Linux kullanacaksın. Nedenleri:", "In bioinformatics you will end up using Linux one way or another. Reasons:") +
        UL([("Alanın temel araçları (<strong>samtools, Kraken2, DADA2, MetaPhlAn, Nextflow</strong>) önce Linux için yazılır. Başka sistemlerde de çalışabilirler, ama en az sorunla Linux'ta çalışırlar.",
             "The core tools of the field (<strong>samtools, Kraken2, DADA2, MetaPhlAn, Nextflow</strong>) are built for Linux first. They may run elsewhere, but they cause the fewest problems on Linux."),
            ("Üniversite ve ulusal hesaplama kümeleri (TRUBA dahil) neredeyse istisnasız Linux çalıştırır.", "University and national compute clusters (TRUBA included) almost always run Linux."),
            ("Her şey betikle otomatikleşir: aynı analizi yüz kez aynı şekilde tekrar edebilirsin.", "Everything can be scripted: rerun the same analysis a hundred times, the same way."),
            ("SSH ile uzaktaki bir makineye bağlanmak tek komut.", "Logging into a remote machine over SSH is one command.")]) +
        NOTE("<strong>Hangi Linux?</strong> Kendi bilgisayarına kuracaksan Ubuntu LTS seç; belgesi bol, sorunun cevabı hep bir yerde yazılı. Kümelerde sık gördüğün Rocky/AlmaLinux da aynı aileden sayılır; komutların %95'i aynı.",
             "<strong>Which Linux?</strong> If you install Linux yourself, pick Ubuntu LTS: well documented, every problem already answered somewhere. Rocky/AlmaLinux, common on clusters, behave the same for 95% of commands.", "🎯")
    ),
    LESSON("l0-setup", "Kurulum: işletim sistemine göre", "Setup: by operating system",
        '<div class="tabs"><button class="on" data-tab="os-win">🪟 Windows</button><button data-tab="os-mac">🍎 macOS</button><button data-tab="os-lin">🐧 Linux</button></div>'
        '<div class="tabp on" id="os-win">' +
          P("<strong>WSL kullan.</strong> WSL (Windows Subsystem for Linux), Windows içinde gerçek bir Ubuntu çalıştırır: sanal makine ya da çift önyükleme gerekmez.",
            "<strong>Use WSL.</strong> WSL (Windows Subsystem for Linux) runs a real Ubuntu inside Windows: no virtual machine, no dual boot.") +
          OL([("Windows sürümünü kontrol et: <kbd>Win</kbd>+<kbd>R</kbd> → <code>winver</code>. Windows 10 (build 19041+) veya Windows 11 gerekir.", "Check your version: <kbd>Win</kbd>+<kbd>R</kbd> → <code>winver</code>. You need Windows 10 (build 19041+) or Windows 11."),
              ("PowerShell'i <strong>yönetici olarak</strong> aç: Başlat menüsüne <code>PowerShell</code> yaz, çıkan sonuca sağ tıkla → <em>Yönetici olarak çalıştır</em>. Aşağıdaki komutu yazıp Enter'a bas. İstediğinde bilgisayarı yeniden başlat.", "Open PowerShell <strong>as Administrator</strong>: type <code>PowerShell</code> in the Start menu, right-click the result → <em>Run as administrator</em>. Type the command below and press Enter. Restart when asked.")]) +
          CODE("wsl --install") +
          OL([("Yeniden başlayınca Ubuntu kurulumu tamamlanır ve bir Linux kullanıcı adı/şifresi ister. Kullanıcı adını küçük harfle ve Türkçe karakter olmadan yaz. Şifreyi yazarken ekranda hiçbir şey görünmez; bu normal, yazıp Enter'a bas. <strong>Bu şifreyi unutma</strong>; <code>sudo</code> her istediğinde lazım olacak.", "After the restart Ubuntu finishes installing and asks for a Linux username/password. Use a lower-case username without special characters. Nothing appears on screen while you type the password; that's normal, type it and press Enter. <strong>Remember that password</strong>: <code>sudo</code> will ask for it."),
              ("Bundan sonra Ubuntu terminalini Başlat menüsünde <strong>Ubuntu</strong> yazarak açarsın. İlk iş olarak Linux sekmesindeki <code>sudo apt ...</code> komutunu burada çalıştır.", "From now on you open the Ubuntu terminal by typing <strong>Ubuntu</strong> in the Start menu. As a first step, run the <code>sudo apt ...</code> command from the Linux tab here."),
              ("VS Code'u (Windows sürümü) kur, eklentilerden Microsoft'un <strong>WSL</strong> eklentisini ekle. Ubuntu terminalinde <code>code .</code> yazınca VS Code o klasörü Linux içinden açar.", "Install VS Code (Windows build) and add Microsoft's <strong>WSL</strong> extension. Typing <code>code .</code> in the Ubuntu terminal opens that folder from inside Linux.")]) +
          NOTE("Dosyalarını Linux tarafında (<code>~/</code> altında) tut, <code>/mnt/c/...</code> altında değil. Windows diski üzerinden çalışmak çok daha yavaştır ve izin sorunları çıkarır. Windows Gezgini'nden Linux dosyalarına <code>\\\\wsl$\\Ubuntu\\home\\kullanici</code> yoluyla ulaşabilirsin.",
               "Keep your files on the Linux side (under <code>~/</code>), not under <code>/mnt/c/...</code>. Working across the Windows disk is much slower and causes permission issues. Windows Explorer reaches Linux files at <code>\\\\wsl$\\Ubuntu\\home\\user</code>.", "⚠️", "warn") +
        '</div><div class="tabp" id="os-mac">' +
          P("macOS Unix tabanlıdır: Terminal uygulamasını açtığında zsh hazır. Komutların çoğu aynı çalışır.", "macOS is Unix-based: open the Terminal app and zsh is ready. Most commands work the same.") +
          UL([("Terminal uygulamasını Spotlight'ta (<kbd>Cmd</kbd>+<kbd>Space</kbd>) <code>Terminal</code> yazarak açarsın.", "Open the Terminal app from Spotlight (<kbd>Cmd</kbd>+<kbd>Space</kbd>) by typing <code>Terminal</code>."),
              ("Komut satırı araçları için <a href='https://brew.sh' target='_blank'>Homebrew</a> kur. Kurulum komutu sitesinin ana sayfasında; kopyalayıp Terminal'e yapıştır ve sonunda ekrana yazdığı iki-üç <code>echo ...</code> satırını da çalıştır. Ardından: <code>brew install wget tree</code>.", "Install <a href='https://brew.sh' target='_blank'>Homebrew</a> for command-line tools. The install command is on its front page; paste it into Terminal and, at the end, also run the two or three <code>echo ...</code> lines it prints. Then: <code>brew install wget tree</code>."),
              ("macOS'taki <code>sed</code>, <code>awk</code>, <code>date</code> BSD sürümleridir; bazı seçenekler Linux'takinden farklı. Takılırsan <code>brew install gnu-sed gawk coreutils</code>.", "macOS ships BSD versions of <code>sed</code>, <code>awk</code>, <code>date</code>; some flags differ from Linux. If stuck: <code>brew install gnu-sed gawk coreutils</code>."),
              ("Apple Silicon (M1–M4) çiplerde bazı biyoinformatik araçlarının ARM sürümü yoktur. Bioconda paketi bulunamazsa önce bunu kontrol et.", "On Apple Silicon (M1–M4) some bioinformatics tools have no ARM build. If a bioconda package isn't found, check that first."),
              ("<strong>Apptainer macOS'ta doğrudan çalışmaz.</strong> TRUBA hesabın varsa konteyner alıştırmasını orada yapabilirsin; yoksa terminal tekrarını izlemen yeterli.", "<strong>Apptainer does not run natively on macOS.</strong> If you have a TRUBA account you can do the container exercise there; otherwise the terminal replay is enough.")]) +
        '</div><div class="tabp" id="os-lin">' +
          P("Zaten Linux'tasın. Ubuntu LTS değilsen de sorun yok; paket yöneticin farklı olabilir (<code>apt</code> yerine <code>dnf</code> gibi) ama bu paketteki her şey çalışır.",
            "You are already on Linux. Not on Ubuntu LTS? Fine: your package manager may differ (<code>dnf</code> instead of <code>apt</code>) but everything here works.") +
          CODE("sudo apt update && sudo apt install -y git curl wget unzip tree tmux") +
          P("<code>sudo</code> komutu yönetici yetkisiyle çalıştırır; <code>apt</code> Ubuntu'nun paket yöneticisidir: <code>update</code> paket listesini yeniler, <code>install</code> paketleri kurar, <code>-y</code> onay sorusuna önceden evet der. <code>&amp;&amp;</code> ilk komut başarılı olursa ikincisini çalıştırır.", "<code>sudo</code> runs a command with administrator rights; <code>apt</code> is Ubuntu's package manager: <code>update</code> refreshes the package list, <code>install</code> installs packages and <code>-y</code> answers yes in advance. <code>&amp;&amp;</code> runs the second command only if the first succeeds.") +
        '</div>'
    ),
    LESSON("l0-clone", "Alıştırma verisini bilgisayarına almak", "Getting the exercise data onto your machine",
        H4("Terminalde ilk dakikalar", "Your first minutes in the terminal") +
        P("Terminali açtığında <code>kullanici@bilgisayar:~$</code> gibi bir satır görürsün. Buna <strong>istem</strong> (prompt) denir: bilgisayar komut bekliyor. Komutu yazıp <kbd>Enter</kbd>'a basarsın; çıktı altına yazılır ve istem yeniden görünür. Bu sayfadaki kod kutularında istem yazılmaz, yalnızca komut yazılır.",
          "When you open a terminal you see a line like <code>user@computer:~$</code>. This is the <strong>prompt</strong>: the computer is waiting for a command. Type the command and press <kbd>Enter</kbd>; the output appears below and the prompt comes back. Code boxes on this page show only the command, never the prompt.") +
        TBL(["Durum", "Ne yapmalı"], ["Situation", "What to do"], [
            ("Yapıştırmak", "Linux/WSL terminalinde <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>V</kbd> ya da sağ tık. <kbd>Ctrl</kbd>+<kbd>V</kbd> çalışmaz. macOS'ta <kbd>Cmd</kbd>+<kbd>V</kbd>.", "In a Linux/WSL terminal <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>V</kbd> or right-click. <kbd>Ctrl</kbd>+<kbd>V</kbd> doesn't work. On macOS <kbd>Cmd</kbd>+<kbd>V</kbd>.", "Pasting"),
            ("Kopyalamak", "Metni fareyle seç, <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>C</kbd>. Terminalde <kbd>Ctrl</kbd>+<kbd>C</kbd> kopyalamaz, çalışan komutu durdurur.", "Select with the mouse, then <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>C</kbd>. In a terminal <kbd>Ctrl</kbd>+<kbd>C</kbd> doesn't copy; it stops the running command.", "Copying"),
            ("# işareti", "Satırda <code>#</code>'den sonrası <strong>yorumdur</strong>: bilgisayar onu okumaz, sana açıklama yapar. Kod kutularını yorumlarıyla birlikte yapıştırmak sorun çıkarmaz.", "Everything after <code>#</code> on a line is a <strong>comment</strong>: the computer ignores it, it's there to explain. Pasting code boxes with their comments is fine.", "The # sign"),
            ("Şifre", "<code>sudo</code> şifre sorduğunda yazdıkların görünmez. Yazıp Enter'a bas.", "When <code>sudo</code> asks for a password, what you type isn't shown. Type it and press Enter.", "Password"),
            ("Takıldı, istem gelmiyor", "<kbd>Ctrl</kbd>+<kbd>C</kbd> ile komutu durdur. Kapanmamış bir tırnak varsa terminal <code>&gt;</code> ile devam satırı bekler; yine <kbd>Ctrl</kbd>+<kbd>C</kbd>.", "Stop the command with <kbd>Ctrl</kbd>+<kbd>C</kbd>. An unclosed quote makes the terminal wait with a <code>&gt;</code> continuation line; <kbd>Ctrl</kbd>+<kbd>C</kbd> again.", "Stuck, no prompt")]) +
        P("Bu sayfayı tarayıcıda açman yeterli; ilerlemen o tarayıcıda saklanır. Alıştırmalar ise kendi terminalinde çözülüyor ve bunun için küçük bir veri paketi (yaklaşık 2 MB) gerekiyor. Paketi indirip açman yeterli; GitHub hesabı gerekmez:",
          "Opening this page in a browser is enough; your progress is stored in that browser. The exercises, however, are solved in your own terminal and need a small data package (about 2 MB). Download and unpack it; no GitHub account is needed:") +
        CODE("mkdir -p ~/projects            # ev dizininde projects adlı bir klasör oluştur\ncd ~/projects                  # o klasöre geç\ncurl -L -O {{DATA_ZIP}}        # paketi internetten indir\nunzip starterpack-data.zip     # sıkıştırılmış paketi aç\ncd starterpack-data            # açılan klasöre geç\nls                             # içindekileri listele",
             "mkdir -p ~/projects            # create a folder called projects in your home directory\ncd ~/projects                  # move into that folder\ncurl -L -O {{DATA_ZIP}}        # download the package\nunzip starterpack-data.zip     # unpack the compressed package\ncd starterpack-data            # move into the unpacked folder\nls                             # list what's inside") +
        P("Bu komutların hepsi Terminal temelleri kursunda ayrıntısıyla anlatılıyor; şimdilik sırayla kopyalayıp yapıştırman yeterli. <code>unzip: command not found</code> hatası alırsan önce <code>sudo apt install unzip</code> çalıştır (<code>sudo</code> komutu yönetici yetkisiyle çalıştırır ve Linux şifreni sorar).",
          "All of these commands are explained in detail in the Terminal basics course; for now, copying and pasting them in order is enough. If you get <code>unzip: command not found</code>, first run <code>sudo apt install unzip</code> (<code>sudo</code> runs a command with administrator rights and asks for your Linux password).") +
        P("Alıştırmalardaki bütün komutlar bu <code>starterpack-data</code> klasörünün içinden çalıştırılacak şekilde yazıldı. Klasörde <code>data/</code> (sentetik veriler), <code>workflows/</code> (Nextflow alıştırması) ve <code>envs/</code> (tüm araçlar için bir conda ortam dosyası) var.",
          "All exercise commands are written to be run from inside this <code>starterpack-data</code> folder. It contains <code>data/</code> (synthetic data), <code>workflows/</code> (the Nextflow exercise) and <code>envs/</code> (a conda environment file for all the tools).") +
        TBL(["Dosya", "İçinde ne var"], ["File", "What's inside"], [
            ("data/16s/reads/", "8 örneğin (S01–S08) eşli 16S okumaları: <code>_R1</code> ileri, <code>_R2</code> geri okuma, <code>.fastq.gz</code> biçiminde. <code>checksums.md5</code> dosya bütünlüğü listesi.", "Paired 16S reads for 8 samples (S01–S08): <code>_R1</code> forward, <code>_R2</code> reverse, as <code>.fastq.gz</code>. <code>checksums.md5</code> is the integrity list."),
            ("data/16s/metadata.tsv", "Örnek bilgileri: grup (Control/Treatment), cinsiyet, yaş, BMI, antibiyotik kullanımı, sekanslama koşusu. Satır başına bir örnek.", "Sample information: group (Control/Treatment), sex, age, BMI, antibiotic use, sequencing run. One sample per row."),
            ("data/16s/asv_table.tsv", "ASV sayım tablosu: her satır bir ASV (bir dizi varyantı), her sütun bir örnek, hücreler okuma sayısı.", "ASV count table: each row an ASV (a sequence variant), each column a sample, cells are read counts."),
            ("data/16s/taxonomy.tsv", "Her ASV'nin sınıflandırması: Kingdom'dan Genus'a kadar sütunlar ve bir güven skoru.", "Classification of each ASV: columns from Kingdom to Genus and a confidence score."),
            ("data/shotgun/", "Dört shotgun örneğinin (M01–M04) Kraken2 raporları ve örnek listesi.", "Kraken2 reports and a sample list for four shotgun samples (M01–M04)."),
            ("data/hpc/", "Bir kümeden alınmış örnek çıktılar: modül listesi, iş kuyruğu, çökmüş bir işin log'u.", "Example cluster outputs: a module list, a job queue, the log of a failed job.")]) +
        NOTE("Veriler <strong>sentetiktir</strong>: alıştırma için üretildi, gerçek kişilere ait değil. Bu yüzden küçük ve her bilgisayarda hızlı çalışıyor.", "The data are <strong>synthetic</strong>: generated for practice, not from real people. That's why they are small and fast on any computer.", "🧪") +
        P("Starter pack'in GitHub reposuna erişimin varsa paketi indirmek yerine repoyu klonlayabilirsin; aynı dosyalar repoda da var ve güncellemeleri <code>git pull</code> ile alırsın.",
          "If you have access to the starter pack's GitHub repo you can clone it instead of downloading the package; the same files are in the repo, and you get updates with <code>git pull</code>.")
    ),
    LESSON("l0-ssh", "GitHub için SSH anahtarı (isteğe bağlı)", "An SSH key for GitHub (optional)",
        P("Kendi kodunu GitHub'a <strong>göndermek</strong> (push) istediğinde GitHub her seferinde kim olduğunu sorar; bunun en pratik yolu bir SSH anahtarı. Git kursuna geçmeden önce yapman yeterli.",
          "When you want to <strong>push</strong> your own code to GitHub, GitHub needs to know who you are, and an SSH key is the most practical way. Doing it before the Git course is enough.") +
        H4("1. Anahtar çifti oluştur", "1. Create a key pair") +
        CODE('ssh-keygen -t ed25519 -C "adin.soyadin@ornek.edu.tr"\n# Enter\'a basarak varsayılan konumu kabul et, sonra bir parola belirle') +
        P("Bu iki dosya oluşturur: <code>~/.ssh/id_ed25519</code> (<strong>gizli</strong> anahtar, kimseyle paylaşma) ve <code>~/.ssh/id_ed25519.pub</code> (açık anahtar, paylaşılabilir).",
          "This creates two files: <code>~/.ssh/id_ed25519</code> (the <strong>private</strong> key, never share it) and <code>~/.ssh/id_ed25519.pub</code> (the public key, safe to share).") +
        H4("2. Açık anahtarı GitHub'a ekle", "2. Add the public key to GitHub") +
        CODE("cat ~/.ssh/id_ed25519.pub") +
        P("Çıktının tamamını kopyala → GitHub → <em>Settings → SSH and GPG keys → New SSH key</em> → yapıştır. Sonra test et:",
          "Copy the whole output → GitHub → <em>Settings → SSH and GPG keys → New SSH key</em> → paste. Then test:") +
        CODE("ssh -T git@github.com\n# \"Hi kullanici! You've successfully authenticated...\" görmelisin") +
        P("Labın ortak kodları <a href='https://github.com/arikanlab' target='_blank'>arikanlab</a> organizasyonunda. Erişim için GitHub kullanıcı adını lab sorumlusuna ilet.",
          "Shared lab code lives in the <a href='https://github.com/arikanlab' target='_blank'>arikanlab</a> organisation. Send your GitHub username to the lab admin for access.") +
        NOTE("TRUBA'ya bağlanmak farklı işliyor (OpenVPN ve TRUBA hesabının şifresi); HPC kursundaki bağlantı dersine bak.",
             "Connecting to TRUBA works differently (OpenVPN and your TRUBA account password); see the connection lesson in the HPC course.", "ℹ️")
    ),
    EX("l0_secret", "İlk dosyan", "Your first file",
       "Veri paketini açtıktan sonra <code>data/README_FIRST.txt</code> dosyasını terminalde ekrana yazdır. İçindeki <strong>gizli kelime</strong> ne?",
       "After unpacking the data, print <code>data/README_FIRST.txt</code> in the terminal. What is the <strong>secret word</strong> inside?",
       "Bir dosyanın içeriğini ekrana basan komut üç harfli, adı da bir hayvanı andırıyor.", "The command that prints a file is three letters long and sounds like an animal.",
       "cd ~/projects/starterpack-data     # alıştırma klasörüne geç\ncat data/README_FIRST.txt          # dosyanın içeriğini ekrana bas", ph=("gizli kelime", "secret word")),
    QUIZ("q0", "Kurulum sınavı", "Setup quiz", [
        ("Hangi dosya <strong>asla</strong> paylaşılmamalı?", "Which file must you <strong>never</strong> share?",
         [("~/.ssh/id_ed25519.pub", "~/.ssh/id_ed25519.pub"), ("~/.ssh/id_ed25519", "~/.ssh/id_ed25519"), ("~/.ssh/known_hosts", "~/.ssh/known_hosts")], 1,
         "Uzantısız olan gizli anahtardır. <code>.pub</code> olanı GitHub'a ve sunuculara verirsin.", "The one without an extension is the private key. The <code>.pub</code> one is what you give to GitHub and servers."),
        ("WSL kullanıyorsun. Analiz dosyalarını nerede tutmalısın?", "You use WSL. Where should your analysis files live?",
         [("/mnt/c/Users/... altında, Windows'tan kolay erişmek için", "Under /mnt/c/Users/... so Windows can reach them easily"), ("Linux ev dizininde (~/)", "In the Linux home directory (~/)"), ("Fark etmez", "It doesn't matter")], 1,
         "Windows diski üzerinden çalışmak yavaştır ve izin sorunları çıkarır.", "Working across the Windows disk is slow and causes permission problems."),
        ("İlerlemen nerede saklanıyor?", "Where is your progress stored?",
         [("GitHub reposunda", "In the GitHub repo"), ("Bu tarayıcıda, yalnızca bu bilgisayarda", "In this browser, on this computer only"), ("Lab sunucusunda", "On the lab server")], 1,
         "Tarayıcının yerel depolamasında. Bilgisayar ya da tarayıcı değiştirirken JSON olarak dışa aktar, sonra içe aktar.", "In the browser's local storage. Export to JSON before switching computer or browser, then import it."),
        ("<code>ssh -T git@github.com</code> ne işe yarar?", "What does <code>ssh -T git@github.com</code> do?",
         [("Repoyu indirir", "Downloads the repo"), ("SSH anahtarının GitHub'da tanındığını test eder", "Tests that GitHub recognises your SSH key"), ("Yeni anahtar üretir", "Generates a new key")], 1,
         "Yalnızca kimlik doğrulamayı test eder; bir şey indirmez.", "It only tests authentication; it downloads nothing."),
    ]),
    ])

# =====================================================================
# SEVİYE 1 — Terminal temelleri
# =====================================================================
L1 = LEVEL(1, "level-1", "Terminal temelleri", "Terminal basics",
    "Dosya sisteminde gezinmek, dosyalara bakmak, borular ve yönlendirme.",
    "Navigating the file system, looking at files, pipes and redirection.",
    "Her gün kullanacağın 25 komut. Bu seviyeyi bitiren biri sunucuda kaybolmaz.",
    "The 25 commands you will use every day. Finish this level and you won't get lost on a server.",
    "3–4 saat", "3–4 hours",
    [("Mutlak ve göreli yollarla dosya sisteminde gezineceksin.", "Navigate with absolute and relative paths."),
     ("Sıkıştırılmış FASTQ dosyalarını açmadan inceleyeceksin.", "Inspect compressed FASTQ files without unpacking them."),
     ("Komutları borularla (<code>|</code>) birbirine bağlayıp sonuçları dosyaya yazacaksın.", "Chain commands with pipes (<code>|</code>) and write results to files.")],
    [
    LESSON("l1-anatomy", "Bir komutun anatomisi", "Anatomy of a command",
        P("Terminal, bilgisayara metinle komut verdiğin penceredir; içinde çalışan programa <strong>kabuk</strong> (shell) denir. Ubuntu'da bu genelde <code>bash</code>, macOS'ta <code>zsh</code>. Her komut aynı kalıbı izler:",
          "The terminal is the window where you type commands; the program running inside it is the <strong>shell</strong>. On Ubuntu that's usually <code>bash</code>, on macOS <code>zsh</code>. Every command follows the same pattern:") +
        CODE("komut  -seçenekler  argümanlar\nls     -lh          data/16s/reads/") +
        P("İlk komut olarak <code>echo</code>'yu dene: kendisine verilen metni ekrana yazar. Basit görünür ama ileride bir dosyaya satır eklemek ya da bir betiğin ne yaptığını ekrana yazdırmak için sürekli kullanacaksın.",
          "Try <code>echo</code> as your first command: it prints the text you give it. It looks trivial, but later you'll use it all the time to add a line to a file or to print what a script is doing.") +
        CODE('echo "Merhaba terminal"\necho "Bugün $(date +%F)"      # $( ) içindeki komutun çıktısı metne yerleşir; date +%F tarihi yıl-ay-gün yazar', 'echo "Hello terminal"\necho "Today is $(date +%F)"   # the output of the command inside $( ) goes into the text; date +%F prints the date as year-month-day') +
        UL([("<strong>Seçenekler</strong> davranışı değiştirir: <code>-l</code> uzun liste, <code>-h</code> okunabilir boyut. Tek tire tek harf, çift tire uzun ad: <code>--help</code>.", "<strong>Options</strong> change behaviour: <code>-l</code> long listing, <code>-h</code> human-readable sizes. Single dash for one letter, double dash for long names: <code>--help</code>."),
            ("<strong>Yardım</strong> her zaman yanında: <code>ls --help</code>, <code>man ls</code> (çıkmak için <kbd>q</kbd>). Uzun bir komutu anlamak için <a href='https://explainshell.com' target='_blank'>explainshell.com</a>.", "<strong>Help</strong> is always there: <code>ls --help</code>, <code>man ls</code> (press <kbd>q</kbd> to quit). To decode a long command: <a href='https://explainshell.com' target='_blank'>explainshell.com</a>."),
            ("Linux <strong>büyük/küçük harfe duyarlıdır</strong>: <code>Data</code> ile <code>data</code> farklı klasörlerdir. Dosya adlarında boşluk ve Türkçe karakter kullanma; <code>alt_cizgi</code> kullan.", "Linux is <strong>case-sensitive</strong>: <code>Data</code> and <code>data</code> are different folders. Avoid spaces and non-ASCII letters in file names; use <code>under_scores</code>.")]) +
        H4("Yollar", "Paths") +
        CT([("/", "Kök dizin, her şeyin başladığı yer", "Root directory, where everything starts"),
            ("~", "Ev dizinin (ör. /home/ayse)", "Your home directory (e.g. /home/ayse)"),
            (".", "Bulunduğun dizin", "The current directory"),
            ("..", "Bir üst dizin", "The parent directory"),
            ("/home/ayse/projects", "Mutlak yol: / ile başlar, nereden çağırırsan çağır aynı yeri gösterir", "Absolute path: starts with /, means the same place from anywhere"),
            ("data/16s", "Göreli yol: bulunduğun yere göre yorumlanır", "Relative path: interpreted from where you are")])
    ),
    LESSON("l1-nav", "Gezinme ve dosya işlemleri", "Navigation and file operations",
        CT([("pwd", "Şu an hangi dizindesin?", "Where am I?"),
            ("ls", "Dizindeki dosyaları listele", "List files in the directory"),
            ("ls -lh", "Ayrıntılı liste, okunabilir boyutlarla", "Detailed list with readable sizes"),
            ("ls -a", "Gizli dosyalar dahil (. ile başlayanlar)", "Include hidden files (starting with .)"),
            ("cd data/16s", "Dizine gir", "Change into a directory"),
            ("cd ..", "Bir üst dizine çık", "Go up one level"),
            ("cd ~   (ya da sadece cd)", "Ev dizinine dön", "Go back home"),
            ("cd -", "Bir önceki dizine dön", "Go back to the previous directory"),
            ("mkdir -p results/qc", "Dizin oluştur (-p: ara dizinleri de)", "Make a directory (-p: parents too)"),
            ("touch notes.txt", "Boş dosya oluştur", "Create an empty file"),
            ("cp a.txt b.txt", "Kopyala (klasör için cp -r)", "Copy (cp -r for folders)"),
            ("mv eski.txt yeni.txt", "Taşı ya da yeniden adlandır", "Move or rename"),
            ("rm dosya.txt", "Sil (çöp kutusu yok!)", "Delete (there is no trash!)"),
            ("rm -r klasor/", "Klasörü içeriğiyle sil", "Delete a folder and its contents"),
            ("tree -L 2", "Dizin ağacını 2 seviye göster", "Show the directory tree 2 levels deep")]) +
        P("Alıştırma klasöründe dene. Her komuttan sonra <code>pwd</code> ile nerede olduğuna bak:", "Try it in the exercise folder. After each command, check where you are with <code>pwd</code>:") +
        CODE("cd ~/projects/starterpack-data\npwd                      # /home/kullanici/projects/starterpack-data\nls                       # data  envs  workflows\ncd data/16s\nls -lh                   # dosyalar, boyutlarıyla\ncd ..                    # bir üst klasöre: data\ncd ~/projects/starterpack-data   # mutlak yolla geri dön\nmkdir -p deneme\ncp data/16s/metadata.tsv deneme/\nls deneme\nrm -r deneme             # alıştırma klasörünü sil",
             "cd ~/projects/starterpack-data\npwd                      # /home/user/projects/starterpack-data\nls                       # data  envs  workflows\ncd data/16s\nls -lh                   # files, with sizes\ncd ..                    # up one level: data\ncd ~/projects/starterpack-data   # go back with an absolute path\nmkdir -p practice\ncp data/16s/metadata.tsv practice/\nls practice\nrm -r practice           # delete the practice folder") +
        NOTE("<code>rm</code> geri alınamaz. Özellikle <code>rm -r</code> ve <code>*</code> birlikteyse komutu çalıştırmadan önce aynı deseni <code>ls</code> ile dene: <code>ls data/*.tmp</code> → doğruysa <code>rm data/*.tmp</code>. Ham veriyi (<code>raw/</code>) asla değiştirme; kopyası üzerinde çalış.",
             "<code>rm</code> cannot be undone. Especially with <code>rm -r</code> and <code>*</code>, try the same pattern with <code>ls</code> first: <code>ls data/*.tmp</code> → if right, <code>rm data/*.tmp</code>. Never modify raw data (<code>raw/</code>); work on a copy.", "🚫", "warn") +
        H4("Joker karakterler", "Wildcards") +
        CT([("*", "Herhangi bir şey: *.fastq.gz", "Anything: *.fastq.gz"),
            ("?", "Tek bir karakter: S0?_R1.fastq.gz", "Exactly one character: S0?_R1.fastq.gz"),
            ("[12]", "Listedekilerden biri: *_R[12].fastq.gz", "One of the listed: *_R[12].fastq.gz"),
            ("{a,b}", "Genişletme: S0{1,2}_R1.fastq.gz → iki ad", "Expansion: S0{1,2}_R1.fastq.gz → two names")])
    ),
    LESSON("l1-view", "Dosyalara bakmak (sıkıştırılmışlar dahil)", "Looking at files (compressed ones too)",
        CT([("cat dosya.txt", "Tüm içeriği ekrana bas (küçük dosyalar için)", "Print the whole file (small files only)"),
            ("less dosya.txt", "Sayfa sayfa gez; / ile ara, q ile çık", "Page through; / to search, q to quit"),
            ("less -S tablo.tsv", "Satırları kaydırmadan göster (geniş tablolar)", "Don't wrap lines (wide tables)"),
            ("head -n 5 dosya", "İlk 5 satır", "First 5 lines"),
            ("tail -n 5 dosya", "Son 5 satır", "Last 5 lines"),
            ("tail -n +2 dosya", "2. satırdan itibaren (başlığı atla)", "From line 2 onwards (skip the header)"),
            ("tail -f log.txt", "Dosyaya eklenenleri canlı izle", "Follow a growing file live"),
            ("wc -l dosya", "Satır sayısı", "Count lines"),
            ("zcat dosya.gz", ".gz dosyayı açmadan oku", "Read a .gz file without unpacking"),
            ("zless dosya.gz", ".gz için less", "less for .gz files"),
            ("nano dosya.txt", "Terminal içinde basit düzenleyici (Ctrl+O kaydet, Ctrl+X çık)", "Simple terminal editor (Ctrl+O save, Ctrl+X exit)")]) +
        H4("FASTQ dosyası nasıl görünür?", "What does a FASTQ file look like?") +
        P("Sekanslama okumaları FASTQ formatında gelir. Her okuma <strong>tam 4 satırdır</strong>; okuma sayısını bulmak için satır sayısını 4'e bölersin.",
          "Sequencing reads come as FASTQ. Each read is <strong>exactly 4 lines</strong>; to count reads, divide the line count by 4.") +
        CODE("@M05412:118:000000000-LBX7K:1:1101:16992:8623 1:N:0:1   # 1: okuma kimliği / read ID\nGGTGTGATAAGCAAACCACCCTACTGGCACGAAG...                       # 2: dizi / sequence\n+                                                           # 3: ayırıcı / separator\nFFFFFFF:FFF:FFFFFFFFFFF,FFFFF,FFFF...                       # 4: kalite / quality (Phred+33)") +
        P("Dördüncü satırdaki her karakter, dizideki aynı konumdaki bazın <strong>kalite skorunu</strong> (Phred skoru, Q) kodlar. Q, bazın yanlış okunma olasılığını gösterir: Q20 yüzde bir, Q30 binde bir hata demektir. Sekanslama raporlarında gördüğün \"Q30 oranı\", Q30 ve üstü bazların yüzdesidir. <code>F</code> gibi harfler yüksek, <code>#</code> gibi işaretler düşük kalite demektir.",
          "Each character on line four encodes the <strong>quality score</strong> (Phred score, Q) of the base at the same position. Q tells you how likely the base is wrong: Q20 means one error in a hundred, Q30 one in a thousand. The \"Q30 rate\" in sequencing reports is the percentage of bases at Q30 or above. Letters like <code>F</code> mean high quality, symbols like <code>#</code> low quality.") +
        NOTE("Sekanslama dosyaları neredeyse her zaman <code>.fastq.gz</code> olarak sıkıştırılmış gelir. <strong>Açma!</strong> Boyutu 4–5 kat büyütür. <code>zcat</code>, <code>zless</code>, <code>zgrep</code> ile sıkıştırılmış hâlde çalış; araçların çoğu da <code>.gz</code>'yi doğrudan okur.",
             "Sequencing files almost always arrive compressed as <code>.fastq.gz</code>. <strong>Don't unpack them!</strong> It makes them 4–5× bigger. Use <code>zcat</code>, <code>zless</code>, <code>zgrep</code>; most tools read <code>.gz</code> directly too.", "📦")
    ),
    LESSON("l1-grep", "Dosyada metin aramak: grep'e ilk bakış", "Searching inside files: a first look at grep",
        P("<code>grep</code>, bir dosyada aradığın metni içeren satırları gösterir. Büyük bir tabloyu açmadan içinde bir örneği ya da bir taksonu bulmanın en hızlı yolu budur. Metin işleme kursunda daha ayrıntılı kullanacaksın; şimdilik bu seçenekler yeterli:",
          "<code>grep</code> shows the lines of a file that contain the text you're looking for. It's the quickest way to find a sample or a taxon in a big table without opening it. You'll use it in more depth in the Text processing course; for now these options are enough:") +
        CT([("grep Treatment metadata.tsv", "Treatment içeren satırları göster", "Show lines containing Treatment"),
            ("grep -c Treatment metadata.tsv", "Bu satırların sayısını ver (count)", "Give the number of such lines (count)"),
            ("grep -i treatment metadata.tsv", "Büyük/küçük harfi önemseme", "Ignore upper/lower case"),
            ("grep -v Treatment metadata.tsv", "Treatment İÇERMEYEN satırlar", "Lines that do NOT contain Treatment"),
            ("grep -w Bacteroides taxonomy.tsv", "Yalnızca tam kelime eşleşmesi: Bacteroidales'i saymaz", "Whole-word matches only: doesn't count Bacteroidales"),
            ("grep -n S04 metadata.tsv", "Satır numarasıyla birlikte", "With line numbers"),
            ("zgrep S04 dosya.gz", "Sıkıştırılmış dosyada ara", "Search a compressed file")]) +
        CODE("cd ~/projects/starterpack-data\ngrep S04 data/16s/metadata.tsv\ngrep -c Bacteroid data/16s/taxonomy.tsv      # Bacteroidota, Bacteroidales... hepsi sayılır\ngrep -cw Bacteroides data/16s/taxonomy.tsv   # yalnızca tam olarak Bacteroides",
             "cd ~/projects/starterpack-data\ngrep S04 data/16s/metadata.tsv\ngrep -c Bacteroid data/16s/taxonomy.tsv      # Bacteroidota, Bacteroidales... all counted\ngrep -cw Bacteroides data/16s/taxonomy.tsv   # only exactly Bacteroides")
    ),
    LESSON("l1-pipes", "Borular ve yönlendirme", "Pipes and redirection",
        P("Küçük komutları art arda bağlayarak çoğu işi tek satırda yapabilirsin. <code>|</code> (boru) bir komutun çıktısını diğerine girdi olarak verir; <code>&gt;</code> çıktıyı dosyaya yazar.",
          "By chaining small commands you can do most jobs in a single line. <code>|</code> (pipe) feeds one command's output into the next; <code>&gt;</code> writes output to a file.") +
        CT([("komut > cikti.txt", "Çıktıyı dosyaya yaz (dosya varsa ÜZERİNE YAZAR)", "Write output to a file (OVERWRITES if it exists)"),
            ("komut >> cikti.txt", "Dosyanın sonuna ekle", "Append to the file"),
            ("komut 2> hata.log", "Hata mesajlarını ayrı dosyaya yaz", "Write error messages to a separate file"),
            ("komut > out.txt 2>&1", "Çıktı ve hataları aynı dosyaya", "Output and errors to the same file"),
            ("komut1 | komut2", "komut1'in çıktısı → komut2'nin girdisi", "command1's output → command2's input")]) +
        P("Örnek: bir FASTQ dosyasında kaç okuma var?", "Example: how many reads are in a FASTQ file?") +
        CODE("zcat data/16s/reads/S01_R1.fastq.gz | wc -l          # satır sayısı / line count\necho $(( $(zcat data/16s/reads/S01_R1.fastq.gz | wc -l) / 4 ))   # okuma sayısı / read count") +
        P("<code>$( ... )</code> içindeki komutun çıktısını yerine koyar; <code>$(( ... ))</code> tam sayı aritmetiği yapar.",
          "<code>$( ... )</code> substitutes the output of the command inside; <code>$(( ... ))</code> does integer arithmetic.")
    ),
    LESSON("l1-shortcuts", "Kısayollar ve sistem durumu", "Shortcuts and system status",
        TBL(["Kısayol", "Ne yapar"], ["Shortcut", "What it does"], [
            ("Tab", "Dosya/komut adını tamamla. Yazım hatalarını önler; iki kez basınca seçenekleri gösterir.", "Autocomplete names. Prevents typos; press twice to list options."),
            ("↑ / ↓", "Komut geçmişinde gez", "Scroll through command history"),
            ("Ctrl+R", "Geçmişte ara: yazdığın kelimeyi içeren eski komutu bulur", "Search history: finds an earlier command containing what you type"),
            ("Ctrl+C", "Çalışan komutu durdur", "Stop the running command"),
            ("Ctrl+L", "Ekranı temizle", "Clear the screen"),
            ("Ctrl+A / Ctrl+E", "Satır başına / sonuna git", "Jump to start / end of line"),
            ("Ctrl+U / Ctrl+K", "İmleçten başa / sona kadar sil", "Delete to start / end of line"),
            ("history", "Geçmişi listele; !42 ile 42. komutu tekrar çalıştır", "List history; rerun command 42 with !42")]) +
        CT([("df -h", "Disklerde ne kadar boş yer var?", "How much disk space is free?"),
            ("du -sh klasor/", "Bir klasör ne kadar yer kaplıyor?", "How big is a folder?"),
            ("htop  (ya da top)", "Çalışan işlemler, CPU ve bellek kullanımı", "Running processes, CPU and memory use"),
            ("free -h", "Bellek (RAM) durumu", "Memory (RAM) status"),
            ("nproc", "Kaç CPU çekirdeği var?", "How many CPU cores?"),
            ("ps aux | grep kraken2", "Belirli bir işlemi bul", "Find a specific process"),
            ("kill PID", "İşlemi durdur (PID'yi htop/ps'den al)", "Stop a process (PID from htop/ps)"),
            ("which python", "Hangi python çalışacak? Komutun diskteki tam yolunu verir; ortam kontrolü için çok kullanışlı", "Which python will run? Gives the command's full path on disk; great for checking environments"),
            ("echo $PATH", "Kabuğun komutları aradığı klasörlerin listesi (<code>:</code> ile ayrılmış). Bir komut \"command not found\" veriyorsa ya kurulu değildir ya da bulunduğu klasör PATH'te yoktur", "The list of folders where the shell looks for commands (separated by <code>:</code>). If a command gives \"command not found\", it is either not installed or its folder isn't on the PATH"),
            ("chmod +x betik.sh", "Dosyayı çalıştırılabilir yap", "Make a file executable")]) +
        NOTE("Paylaşılan bir sunucuda çalışırken önce <code>htop</code> ve <code>df -h</code> ile kimin neyi kullandığına bak. Tüm çekirdekleri ya da diski doldurmak başkalarının işini durdurur.",
             "On a shared server, check <code>htop</code> and <code>df -h</code> first to see who is using what. Filling all cores or the disk stops everyone else's work.", "🤝", "lab")
    ),
    EX("l1_nfiles", "Kaç FASTQ dosyası var?", "How many FASTQ files?",
       "<code>data/16s/reads/</code> dizininde uzantısı <code>.fastq.gz</code> olan kaç dosya var?",
       "How many files ending in <code>.fastq.gz</code> are in <code>data/16s/reads/</code>?",
       "Önce <code>ls</code> ile joker karakter kullan, sonra çıktıyı satır sayan komuta boru ile ver.", "Use <code>ls</code> with a wildcard, then pipe the output into the line-counting command.",
       "ls data/16s/reads/*.fastq.gz | wc -l", ph=("sayı", "number")),
    EX("l1_meta_rows", "Kaç örnek var?", "How many samples?",
       "<code>data/16s/metadata.tsv</code> dosyasında başlık satırı hariç kaç örnek var?",
       "Excluding the header line, how many samples are in <code>data/16s/metadata.tsv</code>?",
       "<code>tail -n +2</code> başlığı atlar.", "<code>tail -n +2</code> skips the header.",
       "tail -n +2 data/16s/metadata.tsv | wc -l", ph=("sayı", "number")),
    EX("l1_treat", "Treatment grubu", "Treatment group",
       "Metadata'da <code>Treatment</code> grubunda kaç örnek var?",
       "How many samples in the metadata are in the <code>Treatment</code> group?",
       "<code>grep</code>'in eşleşen satırları <em>sayan</em> bir seçeneği var.", "<code>grep</code> has an option that <em>counts</em> matching lines.",
       "grep -c Treatment data/16s/metadata.tsv", ph=("sayı", "number")),
    EX("l1_s01reads", "Okuma sayısı", "Read count",
       "<code>S01_R1.fastq.gz</code> dosyasında kaç <strong>okuma</strong> var? (satır değil!)",
       "How many <strong>reads</strong> are in <code>S01_R1.fastq.gz</code>? (not lines!)",
       "Dosya sıkıştırılmış: önce <code>zcat</code>. Her okuma 4 satır.", "The file is compressed: <code>zcat</code> first. Each read is 4 lines.",
       "zcat data/16s/reads/S01_R1.fastq.gz | wc -l\n# çıkan sayıyı 4'e böl / divide by 4", ph=("sayı", "number")),
    EX("l1_header", "İlk okumanın kimliği", "The first read's ID",
       "<code>S03_R2.fastq.gz</code> dosyasındaki <strong>ilk satırı</strong> olduğu gibi yaz (başındaki <code>@</code> dahil).",
       "Write the <strong>first line</strong> of <code>S03_R2.fastq.gz</code> exactly (including the leading <code>@</code>).",
       "<code>zcat</code> ve <code>head</code>'i boruyla birleştir. Kopyala-yapıştır serbest.", "Pipe <code>zcat</code> into <code>head</code>. Copy-paste is allowed.",
       "zcat data/16s/reads/S03_R2.fastq.gz | head -n 1", ph=("@M05412:...", "@M05412:...")),
    EX("l1_bacteroides", "Kaç Bacteroides ASV'si?", "How many Bacteroides ASVs?",
       "<code>data/16s/taxonomy.tsv</code> dosyasında cinsi (Genus) tam olarak <code>Bacteroides</code> olan kaç ASV var? Dikkat: <em>Bacteroidota</em>, <em>Bacteroidales</em> gibi kelimeler de aynı harflerle başlıyor.",
       "In <code>data/16s/taxonomy.tsv</code>, how many ASVs have genus exactly <code>Bacteroides</code>? Careful: <em>Bacteroidota</em>, <em>Bacteroidales</em> start with the same letters.",
       "<code>grep -w</code> yalnızca tam kelime eşleşmelerini sayar.", "<code>grep -w</code> matches whole words only.",
       "grep -cw Bacteroides data/16s/taxonomy.tsv\n# kontrol için: grep -w Bacteroides data/16s/taxonomy.tsv", ph=("sayı", "number")),
    QUIZ("q1", "Terminal sınavı", "Terminal quiz", [
        ("<code>komut &gt; sonuc.txt</code> çalıştırdın ve <code>sonuc.txt</code> zaten vardı. Ne olur?", "You run <code>command &gt; result.txt</code> and <code>result.txt</code> already exists. What happens?",
         [("Sonuna eklenir", "It is appended"), ("Üzerine yazılır, eski içerik gider", "It is overwritten; old content is gone"), ("Hata verir", "It errors")], 1,
         "<code>&gt;</code> üzerine yazar, <code>&gt;&gt;</code> ekler.", "<code>&gt;</code> overwrites, <code>&gt;&gt;</code> appends."),
        ("Bir FASTQ.gz dosyasının satır sayısı 8000. Kaç okuma var?", "A FASTQ.gz file has 8000 lines. How many reads?",
         [("8000", "8000"), ("4000", "4000"), ("2000", "2000"), ("Okuma uzunluğuna bağlı", "Depends on read length")], 2,
         "Her okuma 4 satırdır: 8000 / 4 = 2000.", "Each read is 4 lines: 8000 / 4 = 2000."),
        ("<code>cd ..</code> ne yapar?", "What does <code>cd ..</code> do?",
         [("Ev dizinine gider", "Goes home"), ("Bir üst dizine çıkar", "Goes up one level"), ("Önceki dizine döner", "Returns to the previous directory")], 1,
         "<code>..</code> üst dizin demek. Önceki dizine dönmek için <code>cd -</code>.", "<code>..</code> means the parent directory. For the previous directory, use <code>cd -</code>."),
        ("<code>rm *.fastq.gz</code> çalıştırmadan önce en iyi alışkanlık nedir?", "What's the best habit before running <code>rm *.fastq.gz</code>?",
         [("Önce <code>ls *.fastq.gz</code> ile neyin silineceğini görmek", "Run <code>ls *.fastq.gz</code> first to see what would be deleted"), ("<code>sudo</code> eklemek", "Add <code>sudo</code>"), ("Hiçbiri, rm geri alınabilir", "None, rm can be undone")], 0,
         "Linux'ta çöp kutusu yok. Aynı deseni önce <code>ls</code> ile dene.", "There's no trash on Linux. Try the same pattern with <code>ls</code> first."),
    ]),
    ])

# =====================================================================
# SEVİYE 2 — Metin işleme, betikler, Git
# =====================================================================
L2 = LEVEL(2, "level-2", "Metin işleme, betikler ve Git", "Text processing, scripts and Git",
    "grep, cut, sort, awk; döngüler, betikler, uzun işler, veri transferi, Git.",
    "grep, cut, sort, awk; loops, scripts, long jobs, data transfer, Git.",
    "Tabloları Excel'e açmadan süzmek, onlarca örneği tek döngüyle işlemek ve işini Git ile güvene almak.",
    "Filter tables without opening Excel, process dozens of samples with one loop, and keep your work safe with Git.",
    "5–6 saat", "5–6 hours",
    [("TSV tablolarından sütun çekip filtreleyecek, sayacaksın.", "Extract, filter and count columns in TSV tables."),
     ("Örnekler üzerinde <code>for</code> döngüsüyle aynı komutu çalıştıracaksın.", "Run the same command over samples with a <code>for</code> loop."),
     ("Veri transferini <code>rsync</code> ve <code>md5sum</code> ile güvenli yapacaksın.", "Transfer data safely with <code>rsync</code> and <code>md5sum</code>."),
     ("Kodunu Git ile sürümleyip GitHub'a göndereceksin.", "Version your code with Git and push it to GitHub.")],
    [
    LESSON("l2-text", "grep, cut, sort, uniq", "grep, cut, sort, uniq",
        P("Biyoinformatikteki dosyaların çoğu düz metin tablodur: TSV (sekmeyle ayrılmış), CSV, GTF, Kraken raporu... Bu dört komut ile çoğu soruyu bir satırda cevaplarsın.",
          "Most bioinformatics files are plain-text tables: TSV, CSV, GTF, Kraken reports... With these four commands you answer most questions in one line.") +
        CT([("grep 'desen' dosya", "Deseni içeren satırlar", "Lines containing the pattern"),
            ("grep -c / -v / -i / -w", "say / tersini al / büyük-küçük harf önemsiz / tam kelime", "count / invert / ignore case / whole word"),
            ("zgrep 'desen' dosya.gz", "Sıkıştırılmış dosyada ara", "Search a compressed file"),
            ("cut -f 2,4 tablo.tsv", "2. ve 4. sütunları al (varsayılan ayırıcı sekme)", "Take columns 2 and 4 (tab is the default delimiter)"),
            ("cut -d ',' -f 1 tablo.csv", "Virgülle ayrılmış dosyada 1. sütun", "Column 1 of a comma-separated file"),
            ("sort", "Alfabetik sırala", "Sort alphabetically"),
            ("sort -k2,2nr", "2. sütuna göre, sayısal, büyükten küçüğe", "By column 2, numeric, descending"),
            ("sort -u", "Sırala ve tekrarları at", "Sort and drop duplicates"),
            ("uniq -c", "Ardışık tekrarları say (önce sort!)", "Count consecutive duplicates (sort first!)"),
            ("column -t -s $'\\t' tablo.tsv", "Sekmeli tabloyu hizalı göster", "Pretty-print a tab-separated table"),
            ("tr '\\t' '\\n'", "Karakter değiştir: burada her sekmeyi satır sonuna çevirir, başlık satırını alt alta yazmak için kullanışlı", "Translate characters: here every tab becomes a line break, handy for listing a header vertically"),
            ("cat -n dosya", "Dosyayı satır numaralarıyla göster", "Show a file with line numbers")]) +
        P("Örnek: metadata'da her grupta kaç örnek var?", "Example: how many samples per group in the metadata?") +
        CODE("tail -n +2 data/16s/metadata.tsv | cut -f 2 | sort | uniq -c") +
        P("Uzun bir boru hattını anlamanın en iyi yolu onu parça parça çalıştırmaktır. Her adımı tek tek dene ve çıktının nasıl değiştiğine bak:",
          "The best way to understand a long pipeline is to run it piece by piece. Try each step on its own and watch how the output changes:") +
        CODE("tail -n +2 data/16s/metadata.tsv                              # başlıksız tablo\ntail -n +2 data/16s/metadata.tsv | cut -f 2                    # yalnızca grup sütunu\ntail -n +2 data/16s/metadata.tsv | cut -f 2 | sort             # aynı değerler yan yana\ntail -n +2 data/16s/metadata.tsv | cut -f 2 | sort | uniq -c   # her değerden kaç tane",
             "tail -n +2 data/16s/metadata.tsv                              # table without the header\ntail -n +2 data/16s/metadata.tsv | cut -f 2                    # only the group column\ntail -n +2 data/16s/metadata.tsv | cut -f 2 | sort             # identical values side by side\ntail -n +2 data/16s/metadata.tsv | cut -f 2 | sort | uniq -c   # how many of each value") +
        UL([("<code>sort -k2,2nr</code> şöyle okunur: <code>-k2,2</code> yalnızca 2. sütuna bak, <code>n</code> sayı olarak sırala (yoksa 10, 9'dan önce gelir), <code>r</code> ters, yani büyükten küçüğe.", "<code>sort -k2,2nr</code> reads as: <code>-k2,2</code> look only at column 2, <code>n</code> sort as numbers (otherwise 10 comes before 9), <code>r</code> reversed, i.e. largest first."),
            ("<code>$'\\t'</code> kabukta sekme karakteri demektir. <code>sort -t$'\\t'</code> ya da <code>column -s $'\\t'</code> gibi, bir komuta ayırıcının sekme olduğunu söylemek için kullanılır.", "<code>$'\\t'</code> is the tab character in the shell. It's how you tell a command such as <code>sort -t$'\\t'</code> or <code>column -s $'\\t'</code> that the separator is a tab.")])
    ),
    LESSON("l2-awk", "awk: sütunlarla düşünmek", "awk: thinking in columns",
        P("<strong>awk</strong> satır satır okur ve her satırı sütunlara böler: <code>$1</code> birinci sütun, <code>$NF</code> son sütun, <code>NR</code> satır numarası. Filtreleme, sütun seçme ve hesaplamayı tek adımda yapar; çok büyük dosyalarda bile hızlıdır.",
          "<strong>awk</strong> reads line by line and splits each line into columns: <code>$1</code> first column, <code>$NF</code> last, <code>NR</code> line number. It filters, selects and computes in one step, and stays fast on huge files.") +
        CODE("awk '{print $1}' dosya.txt                     # 1. sütun / column 1\nawk -F'\\t' '{print $1, $3}' tablo.tsv          # sekmeli dosyada 1. ve 3. sütun\nawk -F'\\t' '$3 > 100' tablo.tsv                 # 3. sütunu 100'den büyük satırlar\nawk -F'\\t' 'NR > 1 {s += $2} END {print s}' t.tsv   # başlığı atla, 2. sütunu topla\nawk -F'\\t' '$7 == \"Bacteroides\"' data/16s/taxonomy.tsv   # tam eşleşme") +
        P("Bir awk komutu tek tırnak içinde yazılır ve <code>koşul {eylem}</code> biçimindedir. Koşulu doğru olan her satırda eylem çalışır; eylem yazılmazsa satır olduğu gibi basılır.",
          "An awk program is written in single quotes and has the form <code>condition {action}</code>. The action runs on every line where the condition is true; with no action the line is printed as is.") +
        TBL(["Parça", "Anlamı"], ["Piece", "Meaning"], [
            ("-F'\\t'", "Sütun ayırıcı sekme", "Column separator is a tab"),
            ("== / != / > / <", "Eşit / eşit değil / büyük / küçük", "Equal / not equal / greater / less"),
            ("&& / ||", "Ve / veya: iki koşulu birleştirir", "And / or: combines two conditions"),
            ("s += $2", "s değişkenine 2. sütunu ekle (değişkenler 0'dan başlar)", "Add column 2 to the variable s (variables start at 0)"),
            ("END {print s}", "Bütün satırlar okunduktan sonra bir kez çalışır: toplamı basmak için", "Runs once after all lines are read: for printing a total"),
            ("NR % 4", "Satır numarasının 4'e bölümünden kalan: 1, 2, 3, 0, 1, 2...", "Remainder of the line number divided by 4: 1, 2, 3, 0, 1, 2..."),
            ("length($0)", "<code>$0</code> satırın tamamı; <code>length</code> karakter sayısı", "<code>$0</code> is the whole line; <code>length</code> counts its characters")]) +
        H4("FASTQ ile awk", "awk with FASTQ") +
        P("FASTQ'da dizi her zaman 4'lü grubun 2. satırıdır: <code>NR % 4 == 2</code>. Okuma uzunluklarını görmek için:",
          "In FASTQ the sequence is always line 2 of each group of 4: <code>NR % 4 == 2</code>. To see read lengths:") +
        CODE("zcat data/16s/reads/S01_R1.fastq.gz | awk 'NR % 4 == 2 {print length($0)}' | sort -n | uniq -c | tail") +
        NOTE("<code>-F'\\t'</code> yazmayı unutma: awk varsayılan olarak <em>herhangi bir boşlukta</em> böler. Taksonomi adlarında boşluk varsa (\"Escherichia coli\") sütunlar kayar.",
             "Don't forget <code>-F'\\t'</code>: by default awk splits on <em>any whitespace</em>. If taxon names contain spaces (\"Escherichia coli\"), your columns shift.", "⚠️", "warn") +
        P("Sık kullanılan bir tane daha: <code>sed</code> ile bul-değiştir. <code>sed 's/eski/yeni/g' dosya</code> ekrana basar; dosyanın kendisini değiştirmek için <code>-i</code> ekle (önce yedeğin olsun).",
          "One more you'll use often: find-and-replace with <code>sed</code>. <code>sed 's/old/new/g' file</code> prints to screen; add <code>-i</code> to edit the file itself (have a backup first).")
    ),
    LESSON("l2-loops", "Değişkenler, döngüler ve betikler", "Variables, loops and scripts",
        P("Sekiz örnekte aynı komutu sekiz kez yazmak yerine döngü kurarsın. Dosya adından örnek adını çıkarmak için <code>basename</code> kullan.",
          "Instead of typing the same command for eight samples, write a loop. Use <code>basename</code> to get the sample name from the file name.") +
        CODE('for f in data/16s/reads/*_R1.fastq.gz; do\n    sample=$(basename "$f" _R1.fastq.gz)\n    n=$(( $(zcat "$f" | wc -l) / 4 ))\n    echo -e "${sample}\\t${n}"\ndone') +
        P("Döngüyü satır satır okuyalım:", "Let's read the loop line by line:") +
        UL([("<code>for f in ...; do</code> ... <code>done</code>: joker karakterin bulduğu her dosya için aradaki satırları bir kez çalıştırır. Her turda dosyanın adı <code>f</code> değişkenine yazılır; değişkenin değerine <code>$f</code> ile ulaşılır.", "<code>for f in ...; do</code> ... <code>done</code>: runs the lines in between once for each file the wildcard finds. In each round the file name is stored in the variable <code>f</code>; you read its value with <code>$f</code>."),
            ("<code>basename</code> bir yoldan klasörleri atar; ikinci argüman verilirse o eki de atar: <code>basename data/16s/reads/S01_R1.fastq.gz _R1.fastq.gz</code> → <code>S01</code>.", "<code>basename</code> strips the folders from a path, and also a suffix if you give one: <code>basename data/16s/reads/S01_R1.fastq.gz _R1.fastq.gz</code> → <code>S01</code>."),
            ("<code>echo -e</code>, metindeki <code>\\t</code> (sekme) ve <code>\\n</code> (yeni satır) gibi özel işaretleri yorumlar. Çıktı böylece sekmeli bir tablo olur.", "<code>echo -e</code> interprets special sequences such as <code>\\t</code> (tab) and <code>\\n</code> (new line) in the text, so the output is a tab-separated table.")]) +
        UL([("Değişken tanımlarken <code>=</code> etrafında <strong>boşluk olmaz</strong>: <code>x=5</code> doğru, <code>x = 5</code> hata.", "No <strong>spaces</strong> around <code>=</code> when setting a variable: <code>x=5</code> works, <code>x = 5</code> fails."),
            ("Değişkeni her zaman tırnakla kullan: <code>\"$f\"</code>. Dosya adında boşluk varsa tırnaksız hâli bozulur.", "Always quote variables: <code>\"$f\"</code>. Unquoted, a space in a file name breaks things."),
            ("<code>${sample}_trimmed.fq.gz</code> gibi süslü parantez, değişken adının nerede bittiğini belirtir.", "Curly braces as in <code>${sample}_trimmed.fq.gz</code> mark where the variable name ends.")]) +
        H4("Betik dosyası", "A script file") +
        P("Bir kereden fazla çalıştıracağın her şeyi betiğe yaz. <code>scripts/</code> altında tut ve Git ile sürümle. Betik, komutların yazıldığı düz bir metin dosyasıdır. Oluşturmak için alıştırma klasöründe:", "Anything you'll run more than once goes into a script. Keep it under <code>scripts/</code> and version it with Git. A script is a plain text file of commands. To create one, in the exercise folder:") +
        CODE("cd ~/projects/starterpack-data\nmkdir -p scripts\nnano scripts/count_reads.sh     # aşağıdaki kodu yapıştır, Ctrl+O, Enter ile kaydet, Ctrl+X ile çık",
             "cd ~/projects/starterpack-data\nmkdir -p scripts\nnano scripts/count_reads.sh     # paste the code below, save with Ctrl+O, Enter, exit with Ctrl+X") +
        CODE('#!/usr/bin/env bash\n# count_reads.sh — her örnekteki okuma sayısını yazar\nset -euo pipefail     # hata olursa dur, tanımsız değişkende dur\n\nindir="${1:-data/16s/reads}"\nfor f in "$indir"/*_R1.fastq.gz; do\n    s=$(basename "$f" _R1.fastq.gz)\n    echo -e "$s\\t$(( $(zcat "$f" | wc -l) / 4 ))"\ndone') +
        UL([("<code>#!/usr/bin/env bash</code> (\"shebang\") ilk satırdır ve dosyanın hangi programla çalıştırılacağını söyler.", "<code>#!/usr/bin/env bash</code> (the \"shebang\") is the first line and says which program runs the file."),
            ("<code>$1</code> betiğe verilen ilk argümandır. <code>${1:-data/16s/reads}</code>: argüman verildiyse onu, verilmediyse <code>data/16s/reads</code>'i kullan.", "<code>$1</code> is the first argument given to the script. <code>${1:-data/16s/reads}</code>: use the argument if given, otherwise <code>data/16s/reads</code>.")]) +
        CODE("chmod +x scripts/count_reads.sh                          # çalıştırma izni ver\n./scripts/count_reads.sh data/16s/reads > read_counts.tsv   # ./ : bulunduğun klasörden başlayan yol\ncat read_counts.tsv",
             "chmod +x scripts/count_reads.sh                          # make it executable\n./scripts/count_reads.sh data/16s/reads > read_counts.tsv   # ./ : a path starting from the current folder\ncat read_counts.tsv") +
        P("Uzun bir komutu satır sonuna <code>\\</code> koyarak birkaç satıra bölebilirsin; kabuk onları tek satır gibi okur. <code>\\</code>'den sonra boşluk bırakma.", "You can split a long command over several lines by ending each line with <code>\\</code>; the shell reads them as one line. Leave no space after the <code>\\</code>.") +
        NOTE("<code>set -euo pipefail</code> her betiğin ikinci satırı olsun. Olmazsa bir adım sessizce başarısız olur ve sonraki adımlar boş dosyalarla devam eder; saatler sonra anlamsız sonuçlarla karşılaşırsın.",
             "Make <code>set -euo pipefail</code> the second line of every script. Without it a step fails silently and the next steps carry on with empty files; hours later you face meaningless results.", "🛡️")
    ),
    LESSON("l2-long", "Uzun süren işler: tmux ve nohup", "Long-running jobs: tmux and nohup",
        P("SSH bağlantın koparsa o oturumda çalışan komut da ölür. Saatler süren bir işi korumak için iki yol:",
          "If your SSH connection drops, commands running in that session die with it. Two ways to protect a job that takes hours:") +
        CT([("tmux new -s analiz", "Yeni, adı 'analiz' olan oturum başlat", "Start a new session named 'analysis'"),
            ("Ctrl+B, sonra D", "Oturumdan ayrıl (iş çalışmaya devam eder)", "Detach (the job keeps running)"),
            ("tmux ls", "Açık oturumları listele", "List sessions"),
            ("tmux attach -t analiz", "Oturuma geri dön", "Re-attach to the session"),
            ("nohup ./betik.sh > log.txt 2>&1 &", "Arka planda, bağlantıdan bağımsız çalıştır (sondaki <code>&amp;</code> komutu arka plana atar, istem hemen geri gelir)", "Run in the background, independent of the connection (the trailing <code>&amp;</code> sends it to the background so the prompt returns at once)")]) +
        P("<code>tmux</code> kurulu değilse: <code>sudo apt install tmux</code>. Kümelerde genelde hazır gelir.", "If <code>tmux</code> isn't installed: <code>sudo apt install tmux</code>. Clusters usually have it.") +
        NOTE("TRUBA gibi kümelerde uzun işler için tmux değil <strong>Slurm</strong> kullanılır (HPC kursu). Giriş sunucusunda ağır iş çalıştırmak yasaktır.",
             "On clusters like TRUBA, long jobs go through <strong>Slurm</strong>, not tmux (HPC course). Running heavy work on the login node is not allowed.", "ℹ️")
    ),
    LESSON("l2-transfer", "Veri indirme ve taşıma: wget, rsync, md5sum", "Downloading and moving data: wget, rsync, md5sum",
        P("Sekanslama verisi gigabaytlarca tutar ve transfer sırasında bozulabilir. Bozuk bir dosyayı analizden önce yakalamak, sonradan saatlerce hata aramaktan iyidir.",
          "Sequencing data runs to gigabytes and can get corrupted in transit. Catching a broken file before the analysis beats hunting for the error hours later.") +
        CODE('wget -c "https://ornek.org/buyuk_dosya.tar.gz"          # -c: yarıda kalan indirmeyi sürdür\n\nrsync -avP raw/ kullanici@sunucu:/yol/raw/            # yerelden sunucuya\nrsync -avP kullanici@sunucu:/yol/results/ ./results/  # sunucudan yerele\n# -a: izin/zaman korunur, -v: ayrıntılı, -P: ilerleme + yarıda kalanı sürdür\n\nmd5sum *.fastq.gz > checksums.md5     # gönderen taraf\nmd5sum -c checksums.md5               # alan taraf: her dosya OK olmalı') +
        UL([("<code>rsync</code>, <code>cp</code>/<code>scp</code>'den iyidir: yalnızca değişen dosyaları gönderir ve kopan transferi kaldığı yerden sürdürür.", "<code>rsync</code> beats <code>cp</code>/<code>scp</code>: it sends only changed files and resumes broken transfers."),
            ("Kaynak klasörün sonundaki <code>/</code> önemlidir: <code>raw/</code> içeriği kopyalar, <code>raw</code> klasörün kendisini.", "The trailing <code>/</code> on the source matters: <code>raw/</code> copies the contents, <code>raw</code> copies the folder itself."),
            ("Sekanslama firmaları genelde MD5 listesi verir. Veriyi aldığında önce <code>md5sum -c</code> çalıştır.", "Sequencing providers usually ship an MD5 list. Run <code>md5sum -c</code> before anything else when data arrives.")])
    ),
    LESSON("l2-git", "Git ve GitHub", "Git and GitHub",
        P("Git, kodunun anlık görüntülerini (commit) saklar; bir şey bozulursa geri dönersin. GitHub bu geçmişin çevrimiçi kopyasıdır. Labın kodu <a href='https://github.com/arikanlab' target='_blank'>arikanlab</a> organizasyonunda durur: yayınlanan makalelerin kodları ve ortak projeler.",
          "Git stores snapshots (commits) of your code; if something breaks, you go back. GitHub hosts an online copy of that history. Lab code lives in the <a href='https://github.com/arikanlab' target='_blank'>arikanlab</a> organisation: code for published papers and shared projects.") +
        H4("Günlük akış", "Everyday workflow") +
        CODE('git pull                         # 1. başlamadan önce son hâli al\n# ... çalış ...\ngit status                       # 2. ne değişti?\ngit add scripts/count_reads.sh   # 3. kaydedilecekleri seç\ngit commit -m "Okuma sayma betiği eklendi"   # 4. anlamlı bir mesajla kaydet\ngit push                         # 5. GitHub\'a gönder') +
        H4("Dallar ve hataları düzeltmek", "Branches and fixing mistakes") +
        CODE('git switch -c yeni-analiz       # yeni dal aç ve ona geç\ngit push -u origin yeni-analiz  # dalı GitHub\'a gönder, sonra Pull Request aç\n\ngit restore dosya.R             # kaydedilmemiş değişiklikleri geri al\ngit reset HEAD~1                # son commit\'i geri al, değişiklikler dosyada kalsın\ngit log --oneline --graph       # geçmişe bak') +
        H4(".gitignore: Git'e girmemesi gerekenler", ".gitignore: what must stay out of Git") +
        CODE("# .gitignore\n*.fastq.gz\n*.bam\nwork/\nresults/\n.nextflow*\n*.sif") +
        NOTE("<strong>Ham veri, büyük çıktılar ve hasta bilgisi Git'e girmez.</strong> GitHub kod içindir. Bir kere gönderilen dosya, silsen bile geçmişte kalır. Gizli repo bile olsa kişisel veri içeren metadata'yı commit etme.",
             "<strong>Raw data, large outputs and patient information never go into Git.</strong> GitHub is for code. Once pushed, a file stays in history even after you delete it. Even in a private repo, don't commit metadata containing personal data.", "🔒", "warn")
    ),
    EX("l2_total_reads", "Toplam okuma", "Total reads",
       "Tüm <code>*_R1.fastq.gz</code> dosyalarındaki okumaların <strong>toplamı</strong> kaç?",
       "What is the <strong>total</strong> number of reads across all <code>*_R1.fastq.gz</code> files?",
       "Ya bir <code>for</code> döngüsü ya da <code>zcat</code>'e birden çok dosya ver: <code>zcat a.gz b.gz</code> hepsini art arda okur.", "Either a <code>for</code> loop, or give <code>zcat</code> several files: <code>zcat a.gz b.gz</code> reads them all in sequence.",
       "echo $(( $(zcat data/16s/reads/*_R1.fastq.gz | wc -l) / 4 ))", ph=("sayı", "number")),
    EX("l2_min_sample", "En az okumalı örnek", "Sample with the fewest reads",
       "R1 dosyalarına göre <strong>en az okumaya</strong> sahip örnek hangisi? (ör. <code>S07</code>)",
       "Based on the R1 files, which sample has the <strong>fewest reads</strong>? (e.g. <code>S07</code>)",
       "Derste yazdığın döngü örnek adı ve sayı basıyor. Çıktıyı 2. sütuna göre sayısal sırala.", "The loop from the lesson prints sample and count. Sort its output numerically by column 2.",
       'for f in data/16s/reads/*_R1.fastq.gz; do\n    echo -e "$(basename "$f" _R1.fastq.gz)\\t$(( $(zcat "$f" | wc -l) / 4 ))"\ndone | sort -k2,2n | head -n 1', ph=("örnek adı", "sample name")),
    EX("l2_md5", "Bozuk dosyayı bul", "Find the corrupted file",
       "<code>data/16s/reads/checksums.md5</code> sekanslama firmasından gelen MD5 listesi. Transfer sırasında bir dosya bozulmuş. <strong>Hangi dosya?</strong>",
       "<code>data/16s/reads/checksums.md5</code> is the MD5 list from the sequencing provider. One file got corrupted in transit. <strong>Which one?</strong>",
       "<code>md5sum -c</code> dosyadaki yollara göre çalışır, önce o klasöre gir.", "<code>md5sum -c</code> resolves paths relative to where you are, so cd into that folder first.",
       "cd data/16s/reads\nmd5sum -c checksums.md5 | grep -v ': OK'\ncd -", ph=("dosya adı", "file name")),
    EX("l2_phyla", "Kaç farklı şube?", "How many distinct phyla?",
       "<code>taxonomy.tsv</code> dosyasında kaç <strong>farklı</strong> şube (Phylum, 3. sütun) var?",
       "How many <strong>distinct</strong> phyla (Phylum, column 3) are in <code>taxonomy.tsv</code>?",
       "Başlığı atla → 3. sütunu kes → tekrarsızlaştır → say.", "Skip header → cut column 3 → deduplicate → count.",
       "tail -n +2 data/16s/taxonomy.tsv | cut -f 3 | sort -u | wc -l", ph=("sayı", "number")),
    EX("l2_short", "Kısa okumalar", "Short reads",
       "<code>S05_R1.fastq.gz</code> dosyasında uzunluğu <strong>200 bazdan kısa</strong> (&lt; 200) kaç okuma var?",
       "How many reads in <code>S05_R1.fastq.gz</code> are <strong>shorter than 200 bases</strong> (&lt; 200)?",
       "Dizi satırları <code>NR % 4 == 2</code>; <code>length($0)</code> satır uzunluğunu verir.", "Sequence lines are <code>NR % 4 == 2</code>; <code>length($0)</code> gives the line length.",
       "zcat data/16s/reads/S05_R1.fastq.gz | awk 'NR % 4 == 2 && length($0) < 200' | wc -l", ph=("sayı", "number")),
    EX("l2_sum_s02", "Bir örneğin toplam sayımı", "Total count for one sample",
       "<code>asv_table.tsv</code>'de <code>S02</code> sütunundaki tüm sayımların toplamı (o örneğin sekanslama derinliği) kaç?",
       "In <code>asv_table.tsv</code>, what is the sum of all counts in the <code>S02</code> column (that sample's sequencing depth)?",
       "Önce <code>head -1</code> ile S02'nin kaçıncı sütun olduğuna bak. Sonra awk ile başlığı atlayıp topla.", "Check which column S02 is with <code>head -1</code>. Then sum it in awk, skipping the header.",
       "head -n 1 data/16s/asv_table.tsv | tr '\\t' '\\n' | cat -n     # S02 kaçıncı sütun?\nawk -F'\\t' 'NR > 1 {s += $3} END {print s}' data/16s/asv_table.tsv", ph=("sayı", "number")),
    QUIZ("q2", "Seviye 2 sınavı", "Level 2 quiz", [
        ("<code>sort | uniq -c</code> içinde <code>sort</code> neden gerekli?", "Why is <code>sort</code> needed in <code>sort | uniq -c</code>?",
         [("uniq yalnızca <em>ardışık</em> tekrarları birleştirir", "uniq only merges <em>adjacent</em> duplicates"), ("Çıktı güzel görünsün diye", "To make output look nicer"), ("Gerekli değil", "It isn't")], 0,
         "Sıralanmamış listede aynı değer farklı yerlerde olabilir; uniq onları ayrı sayar.", "In an unsorted list the same value may appear in different places; uniq would count them separately."),
        ("Bir betikte <code>set -euo pipefail</code> ne sağlar?", "What does <code>set -euo pipefail</code> give you in a script?",
         [("Betiği hızlandırır", "Makes the script faster"), ("Bir komut başarısız olunca betiği durdurur", "Stops the script when a command fails"), ("Hataları gizler", "Hides errors")], 1,
         "Sessizce yanlış sonuç üretmek yerine hatada durur.", "It stops on error instead of silently producing wrong results."),
        ("SSH ile bağlısın ve 6 saat sürecek bir işi uzak bir sunucuda başlatacaksın. En güvenlisi?", "You are connected over SSH and starting a 6-hour job on a remote server. Safest option?",
         [("Doğrudan çalıştır, bilgisayarı açık bırak", "Run it directly and leave the laptop on"), ("tmux içinde çalıştır", "Run it inside tmux"), ("İki terminal aç", "Open two terminals")], 1,
         "Bağlantı koparsa tmux oturumu ve içindeki iş yaşamaya devam eder.", "If the connection drops, the tmux session and the job inside it survive."),
        ("Hangisi Git reposuna <strong>girmemeli</strong>?", "Which should <strong>not</strong> go into a Git repo?",
         [("Analiz betikleri", "Analysis scripts"), ("environment.yml", "environment.yml"), ("Ham FASTQ dosyaları", "Raw FASTQ files"), ("README.md", "README.md")], 2,
         "Ham veri büyük ve çoğu zaman kişisel veridir. Yeri arşiv depolaması, Git değil.", "Raw data is large and often personal data. It belongs in archive storage, not Git."),
    ]),
    ])

LEVELS_A = [L0, L1, L2]
