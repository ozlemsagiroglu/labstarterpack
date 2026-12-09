"""Git kursu: sıfırdan ileriye / Git course: from zero upwards."""
from helpers import *

G_WHAT = LESSON("g-what", "Git nedir, ne işe yarar?", "What is Git and what is it for?",
    P("Bir analiz betiğini düzenlerken \"dünkü hâli çalışıyordu\" dediğin an olur. Git, dosyalarının belirli anlardaki kopyalarını, yani <strong>commit</strong>'leri, kimin neyi ne zaman neden değiştirdiğiyle birlikte saklayan bir sürüm kontrol programıdır. İstediğin anki hâline geri dönebilir, iki hâli karşılaştırabilir ve aynı kod üzerinde başkalarıyla çalışabilirsin.",
      "While editing an analysis script there comes a moment when you think \"yesterday's version worked\". Git is a version control program that stores snapshots of your files, called <strong>commits</strong>, together with who changed what, when and why. You can go back to any snapshot, compare two of them and work on the same code with others.") +
    H4("Üç alan", "Three areas") +
    P("Git ile çalışırken dosyaların üç yerden birinde durur. Komutların çoğu bir dosyayı bu alanlar arasında taşır:",
      "When you work with Git, your files sit in one of three places. Most commands move a file between them:") +
    MINIS([("1. Çalışma klasörü", "1. Working directory", "Bilgisayarındaki normal klasör. Dosyaları burada düzenlersin. Git değişiklikleri görür ama henüz kaydetmez.", "The ordinary folder on your computer. You edit files here. Git notices changes but doesn't save them yet."),
           ("2. Hazırlık alanı (staging)", "2. Staging area", "Bir sonraki commit'e girecek değişikliklerin listesi. <code>git add</code> bir değişikliği buraya koyar.", "The list of changes that will go into the next commit. <code>git add</code> puts a change here."),
           ("3. Depo (repository)", "3. Repository", "Commit'lerin saklandığı yer: klasördeki gizli <code>.git</code> dizini. <code>git commit</code> hazırlık alanındakileri buraya kalıcı olarak yazar.", "Where commits are stored: the hidden <code>.git</code> directory in the folder. <code>git commit</code> writes what's staged here permanently.")]) +
    H4("Git ve GitHub aynı şey değil", "Git and GitHub are not the same thing") +
    P("<strong>Git</strong> kendi bilgisayarında çalışan programdır; internete ihtiyacı yoktur. <strong>GitHub</strong> ise depoların internette saklandığı bir sitedir: yedek görevi görür ve başkalarıyla paylaşmayı sağlar. Bu kursta önce yalnızca Git'i kendi bilgisayarında kullanacaksın; GitHub en sondaki derste.",
      "<strong>Git</strong> is a program that runs on your own computer; it doesn't need the internet. <strong>GitHub</strong> is a website that stores repositories online: it acts as a backup and lets you share with others. In this course you first use Git on your own computer only; GitHub comes in the last lesson."))

G_SETUP = LESSON("g-setup", "Git'i hazırlamak", "Setting up Git",
    P("Önce Git'in kurulu olup olmadığına bak:", "First check whether Git is installed:") +
    CODE("git --version") +
    P("Bir sürüm numarası görüyorsan kurulu. \"command not found\" hatası alırsan Ubuntu/WSL'de <code>sudo apt install git</code> ile, macOS'ta <code>xcode-select --install</code> ile kur.",
      "If you see a version number, it's installed. If you get \"command not found\", install it with <code>sudo apt install git</code> on Ubuntu/WSL, or <code>xcode-select --install</code> on macOS.") +
    P("Her commit, onu kimin yaptığı bilgisini taşır. Bu bilgiyi bir kez, bilgisayar başına ayarlarsın:", "Every commit records who made it. You set this once per computer:") +
    CODE('git config --global user.name "Adın Soyadın"\ngit config --global user.email "adin.soyadin@ornek.edu.tr"\ngit config --global init.defaultBranch main\ngit config --global core.editor nano\ngit config --list        # ayarları kontrol et',
         'git config --global user.name "Your Name"\ngit config --global user.email "name.surname@example.edu"\ngit config --global init.defaultBranch main\ngit config --global core.editor nano\ngit config --list        # check the settings') +
    UL([("<code>--global</code> ayarın bu bilgisayardaki bütün depolar için geçerli olmasını sağlar.", "<code>--global</code> makes the setting apply to every repository on this computer."),
        ("E-posta olarak GitHub hesabındaki adresi kullan; böylece commit'lerin GitHub'da senin hesabınla eşleşir.", "Use the e-mail address on your GitHub account so your commits are linked to your account on GitHub."),
        ("<code>init.defaultBranch main</code>, yeni depolardaki ana dalın adını <code>main</code> yapar. Dalları ileride anlatıyoruz.", "<code>init.defaultBranch main</code> names the main branch of new repositories <code>main</code>. Branches come later."),
        ("<code>core.editor nano</code>: Git bir mesaj yazman gerektiğinde (ör. <code>-m</code> vermeyi unuttuğunda) nano'yu açar. Bu ayar yoksa genelde vim açılır; vim'den kaydetmeden çıkmak için <kbd>Esc</kbd>, sonra <code>:q!</code> yazıp Enter.", "<code>core.editor nano</code>: Git opens nano when it needs a message from you (e.g. when you forget <code>-m</code>). Without it vim usually opens; to leave vim without saving press <kbd>Esc</kbd>, type <code>:q!</code> and Enter.")]))

G_FIRST = LESSON("g-first", "İlk deponu oluşturmak", "Creating your first repository",
    P("Alıştırma için boş bir klasör aç ve onu bir Git deposuna çevir. Komutları sırayla çalıştır ve her birinin çıktısını oku:",
      "For practice, create an empty folder and turn it into a Git repository. Run the commands in order and read each output:") +
    CODE('mkdir -p ~/git-practice\ncd ~/git-practice\ngit init                    # klasörü depoya çevirir (.git dizinini oluşturur)\ngit status                  # "nothing to commit": henüz dosya yok',
         'mkdir -p ~/git-practice\ncd ~/git-practice\ngit init                    # turns the folder into a repository (creates .git)\ngit status                  # "nothing to commit": no files yet') +
    P("Şimdi bir dosya oluştur ve Git'in onu nasıl gördüğüne bak:", "Now create a file and see how Git sees it:") +
    CODE('echo "Deney notları" > notlar.txt\ngit status                  # notlar.txt "Untracked": Git dosyayı görüyor ama izlemiyor\n\ngit add notlar.txt          # dosyayı hazırlık alanına koy\ngit status                  # "Changes to be committed": bir sonraki commit\'e girecek\n\ngit commit -m "Not dosyası eklendi"\ngit log --oneline           # commit geçmişi: kısa kimlik + mesaj',
         'echo "Experiment notes" > notes.txt\ngit status                  # notes.txt is "Untracked": Git sees it but doesn\'t track it\n\ngit add notes.txt           # put the file in the staging area\ngit status                  # "Changes to be committed": goes into the next commit\n\ngit commit -m "Add notes file"\ngit log --oneline           # commit history: short ID + message') +
    UL([("<code>git status</code> en sık kullanacağın komut. Ne yapacağından emin olmadığında önce onu çalıştır; çıktısı bir sonraki adımı da önerir.", "<code>git status</code> is the command you'll use most. When unsure what to do, run it first; its output often suggests the next step."),
        ("<code>-m</code> ile verilen commit mesajı, değişikliği <em>neden</em> yaptığını anlatmalı. \"düzeltme\" ya da \"asdf\" yerine \"DADA2 truncLen 240/160 olarak değiştirildi\" gibi.", "The commit message given with <code>-m</code> should say <em>why</em> you made the change. Instead of \"fix\" or \"asdf\", write something like \"Set DADA2 truncLen to 240/160\"."),
        ("<code>git log --oneline</code> çıktısındaki harf-rakam dizisi (ör. <code>3f6d0b4</code>) commit'in kimliğidir. Geri dönerken bu kimliği kullanacaksın.", "The letters and digits in <code>git log --oneline</code> (e.g. <code>3f6d0b4</code>) are the commit ID. You'll use it to go back.")]) +
    H4("git status --short", "git status --short") +
    P("Kısa çıktıda her dosyanın başında iki karakterlik bir durum kodu olur:", "The short output puts a two-character status code before each file:") +
    TBL(["Kod", "Anlamı"], ["Code", "Meaning"], [
        ("??", "Git'in izlemediği yeni dosya", "A new file Git isn't tracking"),
        ("A", "Hazırlık alanına eklenmiş yeni dosya", "A new file added to the staging area"),
        (" M", "İzlenen dosya değişmiş ama henüz hazırlık alanında değil (baştaki boşluk önemli)", "A tracked file changed but not yet staged (the leading space matters)"),
        ("M", "Değişiklik hazırlık alanına eklenmiş", "The change has been staged"),
        ("D", "Dosya silinmiş", "The file was deleted")]))

G_EX_STATUS = EX("g_status", "Değişen dosyanın durumu", "Status of a changed file",
    "<code>~/git-practice</code> deposunda <code>notlar.txt</code> dosyasına ikinci bir satır ekle: <code>echo \"İkinci deney\" &gt;&gt; notlar.txt</code>. Ardından <code>git status --short</code> çalıştır. Dosya adının önündeki harf ne?",
    "In the <code>~/git-practice</code> repository, add a second line to <code>notes.txt</code>: <code>echo \"Second experiment\" &gt;&gt; notes.txt</code>. Then run <code>git status --short</code>. Which letter appears before the file name?",
    "<code>&gt;&gt;</code> dosyanın sonuna ekler. Harfin anlamı yukarıdaki tabloda.", "<code>&gt;&gt;</code> appends to the file. The letter's meaning is in the table above.",
    'cd ~/git-practice\necho "İkinci deney" >> notlar.txt\ngit status --short', ph=("harf", "letter"),
    sol_note=("Sonra bu değişikliği commit'le; sonraki derslerdeki adımlar <code>notlar.txt</code>'nin iki satırlı hâlinin commit'lenmiş olduğunu varsayıyor: <code>git add notlar.txt</code> ve <code>git commit -m \"İkinci deney eklendi\"</code>.", "Then commit this change; the next lessons assume the two-line <code>notes.txt</code> is committed: <code>git add notes.txt</code> and <code>git commit -m \"Add second experiment\"</code>."))

G_CHANGES = LESSON("g-changes", "Değişiklikleri görmek ve geri almak", "Seeing and undoing changes",
    P("Bir dosyayı düzenledikten sonra commit'lemeden önce neyi değiştirdiğine bakmak iyi bir alışkanlık:", "After editing a file, it's a good habit to look at what you changed before committing:") +
    CT([("git diff", "Henüz hazırlık alanına eklenmemiş değişiklikler (<code>+</code> eklenen, <code>-</code> silinen satırlar)", "Changes not yet staged (<code>+</code> added, <code>-</code> removed lines)"),
        ("git diff --staged", "Hazırlık alanındaki, yani commit'e girecek değişiklikler", "Staged changes, i.e. what will go into the commit"),
        ("git log --oneline", "Commit geçmişi, satır başına bir commit", "Commit history, one commit per line"),
        ("git show 3f6d0b4", "Bir commit'te tam olarak ne değiştiği", "Exactly what changed in one commit")]) +
    H4("Geri almak", "Undoing") +
    P("Neyi geri almak istediğine göre komut değişir. En güvenliden en tehlikeliye doğru:", "The command depends on what you want to undo. From safest to riskiest:") +
    TBL(["Durum", "Komut ve etkisi"], ["Situation", "Command and effect"], [
        ("Yanlış dosyayı add'ledin", "<code>git restore --staged dosya</code>: dosyayı hazırlık alanından çıkarır, içindeki değişikliğe dokunmaz.", "<code>git restore --staged file</code>: takes the file out of the staging area without touching its changes.", "You added the wrong file"),
        ("Son commit mesajı yanlış", "<code>git commit --amend -m \"yeni mesaj\"</code>: son commit'i yeniden yazar. Yalnızca henüz GitHub'a göndermediğin commit için kullan.", "<code>git commit --amend -m \"new message\"</code>: rewrites the last commit. Use it only on a commit you haven't pushed to GitHub yet.", "The last commit message is wrong"),
        ("Paylaşılmış bir commit'i geri almak", "<code>git revert 3f6d0b4</code>: o commit'in tersini yapan yeni bir commit ekler; geçmiş bozulmaz. GitHub'a gönderilmiş commit'ler için doğru yol bu.", "<code>git revert 3f6d0b4</code>: adds a new commit that undoes that one; history stays intact. This is the right way for commits already on GitHub.", "Undo a commit that's already shared"),
        ("Son commit'i hiç yapılmamış say (henüz push edilmediyse)", "<code>git reset HEAD~1</code>: son commit'i siler ama dosyalardaki değişikliklere dokunmaz; değişiklikler commit'lenmemiş hâle döner. <code>HEAD~1</code> \"son commit'ten bir önceki\" demektir. GitHub'a gönderilmiş commit'lerde kullanma.", "<code>git reset HEAD~1</code>: removes the last commit but leaves the changes in your files, uncommitted. <code>HEAD~1</code> means \"one before the latest commit\". Don't use it on commits already pushed to GitHub.", "Undo the last commit (not pushed yet)"),
        ("Kaydedilmemiş düzenlemeleri çöpe atmak", "<code>git restore dosya</code>: dosyayı son commit'teki hâline döndürür. <strong>Geri alınamaz</strong>; yaptığın düzenlemeler kaybolur.", "<code>git restore file</code>: returns the file to its last committed state. <strong>Irreversible</strong>; your edits are lost.", "Throw away unsaved edits")]) +
    NOTE("Git'te kaydettiğin (commit'lediğin) bir şeyi kaybetmek zordur; kaybedilen hemen her şey hiç commit'lenmemiş değişikliklerdir. Sık ve küçük commit'ler at.",
         "In Git it's hard to lose something you've committed; nearly everything that gets lost was never committed. Commit small and often.", "💾"))

G_IGNORE = LESSON("g-ignore", "Git'e girmeyecek dosyalar: .gitignore", "Files that stay out of Git: .gitignore",
    P("Bir analiz klasöründe her şey Git'e girmemeli. Git, kod ve küçük metin dosyaları için tasarlandı: büyük dosyalar depoyu şişirir ve bir kez commit'lenen dosya, sonradan silsen bile geçmişte kalır.",
      "Not everything in an analysis folder belongs in Git. Git is designed for code and small text files: large files bloat the repository, and a file committed once stays in history even if you delete it later.") +
    UL([("<strong>Girmesi gerekenler:</strong> betikler, config dosyaları, <code>environment.yml</code>, README, küçük özet tabloları.", "<strong>Belongs in Git:</strong> scripts, config files, <code>environment.yml</code>, READMEs, small summary tables."),
        ("<strong>Girmemesi gerekenler:</strong> ham ve ara veri (FASTQ, BAM), büyük sonuç klasörleri, konteyner imajları, Nextflow'un <code>work/</code> klasörü ve kişisel bilgi içeren her şey.", "<strong>Stays out:</strong> raw and intermediate data (FASTQ, BAM), large result folders, container images, Nextflow's <code>work/</code> folder and anything containing personal information.")]) +
    P("Deponun kökündeki <code>.gitignore</code> dosyasına yazdığın desenlere uyan dosyaları Git görmezden gelir. Her satır bir desen:",
      "Git ignores files matching the patterns in a <code>.gitignore</code> file at the root of the repository. One pattern per line:") +
    CODE("# .gitignore\n*.fastq.gz          # bu uzantıdaki bütün dosyalar\n*.bam\nwork/               # bu adlı bütün klasörler\nresults/\n.nextflow*\n*.sif",
         "# .gitignore\n*.fastq.gz          # every file with this extension\n*.bam\nwork/               # every folder with this name\nresults/\n.nextflow*\n*.sif") +
    CT([("git ls-files", "Git'in izlediği dosyaların listesi", "List of files Git is tracking"),
        ("git status --ignored", "Yok sayılan dosyaları da gösterir", "Also shows ignored files"),
        ("git rm --cached dosya", "Yanlışlıkla eklenmiş bir dosyayı izlemeyi bırakır, diskteki dosyayı silmez", "Stops tracking an accidentally added file without deleting it from disk")]) +
    NOTE("<code>.gitignore</code> yalnızca henüz izlenmeyen dosyaları etkiler. Bir dosyayı zaten commit'lediysen önce <code>git rm --cached</code> ile izlemeyi bırak.",
         "<code>.gitignore</code> only affects files that aren't tracked yet. If you already committed a file, stop tracking it first with <code>git rm --cached</code>.", "ℹ️"))

G_EX_IGNORE = EX("g_ignore", ".gitignore'u dene", "Try .gitignore",
    "Alıştırma verisi klasöründe (<code>~/projects/starterpack-data</code>) bir depo başlat, içine yalnızca <code>*.fastq.gz</code> satırını içeren bir <code>.gitignore</code> yaz, sonra <code>git add .gitignore data workflows envs</code> çalıştır. Git kaç dosyayı izliyor?",
    "In the exercise data folder (<code>~/projects/starterpack-data</code>), start a repository, write a <code>.gitignore</code> containing only the line <code>*.fastq.gz</code>, then run <code>git add .gitignore data workflows envs</code>. How many files is Git tracking?",
    "<code>echo '*.fastq.gz' &gt; .gitignore</code> dosyayı oluşturur. İzlenen dosyaları <code>git ls-files</code> listeler; satırları <code>wc -l</code> sayar. <code>.gitignore</code>'un kendisi de sayılır.", "<code>echo '*.fastq.gz' &gt; .gitignore</code> creates the file. <code>git ls-files</code> lists tracked files; <code>wc -l</code> counts the lines. The <code>.gitignore</code> itself counts too.",
    "cd ~/projects/starterpack-data\ngit init\necho '*.fastq.gz' > .gitignore\ngit add .gitignore data workflows envs\ngit ls-files | wc -l", ph=("sayı", "number"))

G_BRANCH = LESSON("g-branch", "Dallar: denemeyi ana koddan ayırmak", "Branches: keeping experiments apart from the main code",
    P("Çalışan bir betikte yeni bir şey denemek istediğinde, çalışan hâli bozmadan bir <strong>dal</strong> (branch) açarsın. Dal, commit geçmişinin ayrı bir kolu gibidir: o dalda yaptığın commit'ler, sen birleştirene kadar ana dalı (<code>main</code>) etkilemez.",
      "When you want to try something new in a working script, you open a <strong>branch</strong> so the working version stays intact. A branch is like a separate line of the commit history: commits on it don't affect the main branch (<code>main</code>) until you merge them.") +
    CT([("git branch", "Dalları listeler; içinde bulunduğun dalın önünde <code>*</code> olur", "Lists branches; the current one is marked with <code>*</code>"),
        ("git switch -c dal-adi", "Yeni dal oluşturur ve ona geçer", "Creates a new branch and switches to it"),
        ("git switch main", "Var olan bir dala geçer; klasördeki dosyalar o dalın hâline döner", "Switches to an existing branch; the files in the folder change to that branch's version"),
        ("git merge dal-adi", "O dalın commit'lerini içinde bulunduğun dala katar", "Brings that branch's commits into the current branch"),
        ("git branch -d dal-adi", "Birleştirilmiş bir dalı siler", "Deletes a branch that has been merged")]) +
    P("<code>~/git-practice</code> deposunda dene (<code>notlar.txt</code>'nin iki satırlı hâli commit'lenmiş olmalı):", "Try it in <code>~/git-practice</code> (the two-line <code>notes.txt</code> should be committed):") +
    CODE('git switch -c filtre-denemesi\necho "Filtre: maxEE=2" >> notlar.txt\ngit add notlar.txt\ngit commit -m "Filtre ayarı eklendi"\n\ngit switch main\ncat notlar.txt              # yeni satır yok: o değişiklik diğer dalda\n\ngit merge filtre-denemesi\ncat notlar.txt              # şimdi var\ngit branch -d filtre-denemesi',
         'git switch -c filter-test\necho "Filter: maxEE=2" >> notes.txt\ngit add notes.txt\ngit commit -m "Add filter setting"\n\ngit switch main\ncat notes.txt               # the new line is missing: that change is on the other branch\n\ngit merge filter-test\ncat notes.txt               # now it\'s there\ngit branch -d filter-test') +
    NOTE("Eski eğitimlerde <code>git checkout -b dal</code> ve <code>git checkout dal</code> görürsen, <code>git switch -c</code> ve <code>git switch</code> ile aynı işi yaparlar.",
         "If older tutorials use <code>git checkout -b branch</code> and <code>git checkout branch</code>, they do the same as <code>git switch -c</code> and <code>git switch</code>.", "ℹ️"))

G_EX_MERGE = EX("g_merge", "Birleştirmeden sonra", "After the merge",
    "Yukarıdaki dal adımlarını <code>~/git-practice</code> deposunda uyguladıktan sonra <code>notlar.txt</code> kaç satır?",
    "After following the branch steps above in <code>~/git-practice</code>, how many lines does <code>notes.txt</code> have?",
    "Satır saymayı Terminal kursunda gördün.", "You saw line counting in the Terminal course.",
    "cd ~/git-practice\nwc -l notlar.txt", ph=("sayı", "number"),
    sol_note=("Sayı beklenenden farklıysa <code>git log --oneline</code> ile hangi commit'lerin yapıldığına bak.", "If the number isn't what you expect, check which commits exist with <code>git log --oneline</code>."))

G_CONFLICT = REPLAY("rg_conflict", "Çakışma (conflict) nasıl çözülür?", "How to resolve a merge conflict",
    "İki dalda aynı satır farklı şekilde değiştirilince Git hangisini tutacağını bilemez ve karar vermeni ister. Bu ilk seferde ürkütücü görünür ama çözümü birkaç adımdır.",
    "When the same line is changed differently on two branches, Git can't tell which to keep and asks you to decide. It looks alarming the first time, but the fix takes a few steps.",
    [("git switch -c esik-3", "Switched to a new branch 'esik-3'",
      "Yeni bir dal açtık.", "We opened a new branch."),
     ("nano notlar.txt", "(düzenleyicide üçüncü satırı \"Filtre: maxEE=3\" yaptık ve kaydettik)",
      "Bu dalda üçüncü satırı <code>maxEE=3</code> yaptık.", "On this branch we changed line three to <code>maxEE=3</code>."),
     ("git add notlar.txt", "", "Değişikliği hazırlık alanına koyduk.", "We staged the change."),
     ("git commit -m \"maxEE 3 yapıldı\"", "[esik-3 a41c2e9] maxEE 3 yapıldı\n 1 file changed, 1 insertion(+), 1 deletion(-)",
      "Commit'ledik.", "And committed."),
     ("git switch main", "Switched to branch 'main'",
      "Ana dala döndük. Bu dalda üçüncü satır hâlâ <code>maxEE=2</code>.", "Back on the main branch, where line three still says <code>maxEE=2</code>."),
     ("nano notlar.txt", "(düzenleyicide üçüncü satırı \"Filtre: maxEE=1\" yaptık ve kaydettik)",
      "Aynı satırı bu kez <code>maxEE=1</code> yaptık.", "This time we changed the same line to <code>maxEE=1</code>."),
     ("git add notlar.txt", "", "Hazırlık alanına koyduk.", "Staged it."),
     ("git commit -m \"maxEE 1 yapıldı\"", "[main 7be0d13] maxEE 1 yapıldı\n 1 file changed, 1 insertion(+), 1 deletion(-)",
      "Artık iki dal aynı satırda farklı şey söylüyor.", "The two branches now disagree on that line."),
     ("git merge esik-3",
      "Auto-merging notlar.txt\n[[CONFLICT (content): Merge conflict in notlar.txt]]\nAutomatic merge failed; fix conflicts and then commit the result.",
      "Git birleştirmeyi durdurdu ve çakışan dosyayı söyledi. Hiçbir şey kaybolmadı; vazgeçmek istersen <code>git merge --abort</code> her şeyi birleştirme öncesine döndürür.", "Git stopped the merge and named the conflicting file. Nothing is lost; to give up, <code>git merge --abort</code> returns everything to before the merge."),
     ("cat notlar.txt",
      "Deney notları\nİkinci deney\n[[<<<<<<< HEAD]]\nFiltre: maxEE=1\n[[=======]]\nFiltre: maxEE=3\n[[>>>>>>> esik-3]]",
      "Git iki hâli de dosyaya yazdı. <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> ile <code>=======</code> arası içinde bulunduğun dalın (main) hâli, <code>=======</code> ile <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code> arası birleştirmek istediğin dalın hâli.", "Git wrote both versions into the file. Between <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> and <code>=======</code> is your current branch (main); between <code>=======</code> and <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code> is the branch you're merging."),
     ("nano notlar.txt",
      "Deney notları\nİkinci deney\nFiltre: maxEE=2",
      "Dosyayı bir düzenleyiciyle aç, istediğin son hâli yaz ve işaret satırlarını (<code>&lt;&lt;&lt;</code>, <code>===</code>, <code>&gt;&gt;&gt;</code>) sil. Burada ikisini de değil, eski değeri tutmaya karar verdik. Doğru hâlin hangisi olduğuna sen karar verirsin; Git karar vermez.", "Open the file in an editor, write the final version you want and delete the marker lines (<code>&lt;&lt;&lt;</code>, <code>===</code>, <code>&gt;&gt;&gt;</code>). Here we decided to keep the old value rather than either change. You decide what's correct; Git doesn't."),
     ("git add notlar.txt", "", "Çözdüğün dosyayı <code>git add</code> ile işaretlersin.", "You mark the resolved file with <code>git add</code>."),
     ("git commit -m \"maxEE çakışması çözüldü\"",
      "[main 5d29f8a] maxEE çakışması çözüldü",
      "Commit'lediğinde birleştirme tamamlanır.", "Committing completes the merge.")],
    term="~/git-practice")

G_REMOTE = LESSON("g-remote", "GitHub: depoyu internete koymak ve birlikte çalışmak", "GitHub: putting a repository online and working together",
    P("Şimdiye kadar her şey kendi bilgisayarındaydı. Depoyu GitHub'a koymak hem yedek sağlar hem de başkalarının kodunu görmesini ve katkı vermesini mümkün kılar. Bilgisayarındaki depo ile GitHub'daki kopyası arasındaki bağlantıya <strong>remote</strong> denir; varsayılan adı <code>origin</code>.",
      "So far everything was on your own computer. Putting the repository on GitHub gives you a backup and lets others see and contribute to the code. The link between your local repository and its copy on GitHub is called a <strong>remote</strong>; its default name is <code>origin</code>.") +
    P("GitHub hesabın yoksa <a href='https://github.com/signup' target='_blank'>github.com</a> üzerinden ücretsiz açabilirsin. Kullanıcı adın commit'lerinde ve depo adreslerinde görüneceği için sade bir ad seç.", "If you don't have a GitHub account, create a free one at <a href='https://github.com/signup' target='_blank'>github.com</a>. Your username appears in your commits and repository addresses, so pick a plain one.") +
    H4("Var olan bir depoyu GitHub'a göndermek", "Pushing an existing repository to GitHub") +
    OL([("GitHub'da sağ üstteki <strong>+</strong> → <strong>New repository</strong>. Bir ad ver, görünürlüğü seç (Public/Private) ve README ekleme seçeneğini <strong>boş bırak</strong>; depo zaten bilgisayarında var.", "On GitHub, top right <strong>+</strong> → <strong>New repository</strong>. Give it a name, choose visibility (Public/Private) and <strong>leave</strong> the add-README option unticked; the repository already exists on your computer."),
        ("GitHub'ın gösterdiği adresi kopyala ve bağlantıyı kur:", "Copy the address GitHub shows and connect:")]) +
    CODE("cd ~/git-practice\ngit remote add origin git@github.com:KULLANICI_ADIN/git-practice.git\ngit remote -v                 # bağlantıyı kontrol et\ngit push -u origin main       # ilk gönderim; -u bu dalı origin'e bağlar",
         "cd ~/git-practice\ngit remote add origin git@github.com:YOUR_USERNAME/git-practice.git\ngit remote -v                 # check the connection\ngit push -u origin main       # first push; -u links this branch to origin") +
    P("<code>git@github.com:</code> ile başlayan adres SSH anahtarı ister (Kurulum kursundaki isteğe bağlı ders). GitHub, HTTPS adresleriyle gönderimde hesap şifresini kabul etmiyor; SSH anahtarın yoksa <code>gh auth login</code> komutuyla GitHub CLI üzerinden giriş yapabilirsin.",
      "An address starting with <code>git@github.com:</code> needs an SSH key (the optional lesson in the Setup course). GitHub doesn't accept your account password for pushing over HTTPS; without an SSH key you can log in through the GitHub CLI with <code>gh auth login</code>.") +
    H4("Gönderme, alma, kopyalama", "Push, pull, clone") +
    CT([("git push", "Yerel commit'lerini GitHub'a gönderir", "Sends your local commits to GitHub"),
        ("git pull", "GitHub'daki yeni commit'leri alır ve kendi dalına katar", "Gets new commits from GitHub and merges them into your branch"),
        ("git fetch", "Yeni commit'leri indirir ama dalına katmaz; önce bakmak için", "Downloads new commits without merging them; for looking first"),
        ("git clone ADRES", "GitHub'daki bir deponun tamamını yeni bir klasöre indirir; remote kendiliğinden ayarlanır", "Downloads a whole repository from GitHub into a new folder; the remote is set up automatically")]) +
    H4("Başkalarıyla çalışmak: Pull Request", "Working with others: Pull Requests") +
    P("Ortak bir depoda doğrudan <code>main</code>'e göndermek yerine kendi dalında çalışıp bir <strong>Pull Request</strong> (PR) açarsın. PR, \"bu dalı main'e katmayı öneriyorum\" demektir; ekip arkadaşların değişikliği GitHub'da görüp yorumlayabilir.",
      "In a shared repository, instead of pushing straight to <code>main</code> you work on your own branch and open a <strong>Pull Request</strong> (PR). A PR says \"I propose merging this branch into main\"; teammates can review and comment on GitHub.") +
    CODE('git pull                                  # 1. main\'in son hâlini al\ngit switch -c yeni-analiz                 # 2. kendi dalını aç\n# ... düzenle, add, commit ...\ngit push -u origin yeni-analiz            # 3. dalı GitHub\'a gönder\n# 4. GitHub\'da "Compare & pull request" düğmesiyle PR aç\n# 5. PR birleştirildikten sonra:\ngit switch main && git pull && git branch -d yeni-analiz',
         'git pull                                  # 1. get the latest main\ngit switch -c new-analysis                # 2. open your own branch\n# ... edit, add, commit ...\ngit push -u origin new-analysis           # 3. push the branch to GitHub\n# 4. open a PR on GitHub with the "Compare & pull request" button\n# 5. after the PR is merged:\ngit switch main && git pull && git branch -d new-analysis') +
    P("Labın ortak depoları <a href='https://github.com/arikanlab' target='_blank'>github.com/arikanlab</a> altında. Erişim için GitHub kullanıcı adını lab sorumlusuna ilet.",
      "The lab's shared repositories are under <a href='https://github.com/arikanlab' target='_blank'>github.com/arikanlab</a>. Send your GitHub username to the lab admin for access.") +
    NOTE("Gizli bir depo bile olsa kişisel ya da klinik bilgi içeren metadata'yı commit'leme. GitHub'a giden bir dosya, silinse bile geçmişte kalır.",
         "Even in a private repository, don't commit metadata containing personal or clinical information. A file that reaches GitHub stays in history even after deletion.", "🔒", "warn"))

GIT_LESSONS = [G_WHAT, G_SETUP, G_FIRST, G_EX_STATUS, G_CHANGES, G_IGNORE, G_EX_IGNORE, G_BRANCH, G_EX_MERGE, G_CONFLICT, G_REMOTE]

GIT_QUIZ_Q = [
    ("<code>git add notlar.txt</code> ne yapar?", "What does <code>git add notes.txt</code> do?",
     [("Dosyayı GitHub'a gönderir", "Sends the file to GitHub"), ("Değişikliği bir sonraki commit için hazırlık alanına koyar", "Puts the change in the staging area for the next commit"), ("Commit'i oluşturur", "Creates the commit")], 1,
     "Commit'i <code>git commit</code>, gönderimi <code>git push</code> yapar.", "<code>git commit</code> creates the commit; <code>git push</code> sends it."),
    ("<code>git status --short</code> çıktısında <code>??</code> görüyorsun. Bu ne demek?", "<code>git status --short</code> shows <code>??</code>. What does it mean?",
     [("Dosyada çakışma var", "The file has a conflict"), ("Git dosyayı izlemiyor", "Git isn't tracking the file"), ("Dosya silinmiş", "The file was deleted")], 1,
     "Yeni dosyalar <code>git add</code> edilene kadar izlenmez.", "New files aren't tracked until you <code>git add</code> them."),
    ("GitHub'a gönderdiğin bir commit'i geri almak istiyorsun. Hangisi doğru?", "You want to undo a commit you've already pushed to GitHub. Which is right?",
     [("<code>git revert</code> ile tersini yapan yeni bir commit eklemek", "Add a new commit that undoes it with <code>git revert</code>"), ("<code>git commit --amend</code>", "<code>git commit --amend</code>"), ("Klasörü silip yeniden klonlamak", "Delete the folder and clone again")], 0,
     "<code>revert</code> geçmişi değiştirmez; başkalarının deposuyla uyum bozulmaz.", "<code>revert</code> doesn't rewrite history, so others' copies stay consistent."),
    ("Birleştirme sırasında dosyada <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> satırı belirdi. Ne yaparsın?", "A <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code> line appeared in a file during a merge. What do you do?",
     [("Dosyayı olduğu gibi commit'lerim", "Commit the file as is"), ("Doğru hâli yazıp işaret satırlarını silerim, sonra add ve commit", "Write the correct version, delete the marker lines, then add and commit"), ("Depoyu silerim", "Delete the repository")], 1,
     "İşaretlerle commit'lenen dosya bozuk olur; çözüm senin kararın.", "A file committed with markers is broken; the resolution is your decision."),
    "gitbig", "gitpull",
]
