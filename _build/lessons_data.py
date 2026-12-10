"""Python ve R temelleri / Python and R basics."""
from helpers import *

# ============================================================ Python
PY_BASICS = LESSON("p-basics", "Python'a ilk adım", "First steps in Python",
    P("Python kodunu iki şekilde çalıştırırsın: terminalde <code>python3</code> yazıp açılan etkileşimli kabukta satır satır (çıkmak için <code>exit()</code>), ya da kodu <code>.py</code> uzantılı bir dosyaya yazıp <code>python3 betik.py</code> ile. Denemeler için kabuk, tekrar çalıştıracağın her şey için dosya.",
      "You run Python code in two ways: line by line in the interactive shell you get by typing <code>python3</code> in the terminal (leave with <code>exit()</code>), or by writing it into a <code>.py</code> file and running <code>python3 script.py</code>. Use the shell for trying things out and a file for anything you'll run again.") +
    P("İlk betiğini yaz: alıştırma klasöründe bir dosya aç, içine tek satır yaz ve çalıştır.", "Write your first script: open a file in the exercise folder, put one line in it and run it.") +
    CODE('cd ~/projects/starterpack-data\nnano ilk.py          # içine print("Merhaba Python") yaz, Ctrl+O, Enter, Ctrl+X\npython3 ilk.py       # Merhaba Python',
         'cd ~/projects/starterpack-data\nnano first.py        # write print("Hello Python") in it, Ctrl+O, Enter, Ctrl+X\npython3 first.py     # Hello Python') +
    H4("Değişkenler ve türler", "Variables and types") +
    CODE('ornek = "S01"          # metin (str)\nokuma = 2140           # tam sayı (int)\nkalite = 0.91          # ondalıklı sayı (float)\nkontrol = True         # doğru/yanlış (bool)\n\nprint(ornek, okuma)\nprint(f"{ornek} örneğinde {okuma} okuma var")   # f-string: metnin içine değer yerleştirir\nprint(okuma / 4, okuma // 4)                     # bölme ve tam sayı bölmesi',
         'sample = "S01"         # text (str)\nreads = 2140           # whole number (int)\nquality = 0.91         # decimal number (float)\ncontrol = True         # true/false (bool)\n\nprint(sample, reads)\nprint(f"Sample {sample} has {reads} reads")    # f-string: puts values into text\nprint(reads / 4, reads // 4)                   # division and integer division') +
    H4("Listeler ve sözlükler", "Lists and dictionaries") +
    CODE('ornekler = ["S01", "S02", "S03"]\nprint(ornekler[0])         # ilk eleman: sayım 0\'dan başlar\nprint(ornekler[-1])        # son eleman\nprint(len(ornekler))       # eleman sayısı\nornekler.append("S04")     # sona ekle\n\nderinlik = {"S01": 2140, "S02": 1876}    # sözlük: anahtar → değer\nprint(derinlik["S02"])\nderinlik["S03"] = 2532',
         'samples = ["S01", "S02", "S03"]\nprint(samples[0])          # first element: counting starts at 0\nprint(samples[-1])         # last element\nprint(len(samples))        # number of elements\nsamples.append("S04")      # add to the end\n\ndepth = {"S01": 2140, "S02": 1876}       # dictionary: key → value\nprint(depth["S02"])\ndepth["S03"] = 2532') +
    H4("Döngüler, koşullar ve fonksiyonlar", "Loops, conditions and functions") +
    P("Python'da bir bloğun hangi satırlardan oluştuğunu <strong>girinti</strong> belirler (genelde 4 boşluk). Girintiyi karıştırmak en sık görülen hatadır.",
      "In Python, <strong>indentation</strong> (usually 4 spaces) decides which lines belong to a block. Mixing up indentation is the most common error.") +
    CODE('for s in ornekler:\n    print(s)\n\nfor s, n in derinlik.items():\n    if n < 2000:\n        print(s, "düşük derinlik")\n    elif n < 2500:\n        print(s, "orta")\n    else:\n        print(s, "yüksek")\n\ndef okuma_sayisi(satir_sayisi):\n    """FASTQ satır sayısından okuma sayısını hesaplar."""\n    return satir_sayisi // 4\n\nprint(okuma_sayisi(8560))',
         'for s in samples:\n    print(s)\n\nfor s, n in depth.items():\n    if n < 2000:\n        print(s, "low depth")\n    elif n < 2500:\n        print(s, "medium")\n    else:\n        print(s, "high")\n\ndef read_count(line_count):\n    """Returns the number of reads from a FASTQ line count."""\n    return line_count // 4\n\nprint(read_count(8560))') +
    H4("Dosya okumak", "Reading a file") +
    P("Bir metin dosyasını satır satır okumak için <code>with open(...)</code> kullanılır; blok bitince dosya kendiliğinden kapanır. Sekmeyle ayrılmış bir satırı sütunlara bölmek için <code>split(\"\\t\")</code>:",
      "To read a text file line by line use <code>with open(...)</code>; the file is closed automatically when the block ends. To split a tab-separated line into columns use <code>split(\"\\t\")</code>:") +
    CODE('with open("data/16s/metadata.tsv") as f:\n    baslik = f.readline()                      # ilk satır: sütun adları\n    for satir in f:\n        sutunlar = satir.rstrip("\\n").split("\\t")  # satır sonunu at, sekmeden böl\n        ornek, grup, yas = sutunlar[0], sutunlar[1], int(sutunlar[3])\n        print(ornek, grup, yas)',
         'with open("data/16s/metadata.tsv") as f:\n    header = f.readline()                      # first line: column names\n    for line in f:\n        cols = line.rstrip("\\n").split("\\t")      # drop the line end, split on tabs\n        sample, group, age = cols[0], cols[1], int(cols[3])\n        print(sample, group, age)') +
    P("Dosyadan okunan her şey metindir; sayı olarak kullanmak için <code>int()</code> ya da <code>float()</code> ile çevirirsin. <code>import</code> ise başka bir modülün (ör. <code>math</code>, <code>pandas</code>) fonksiyonlarını kullanmanı sağlar.",
      "Everything read from a file is text; convert it with <code>int()</code> or <code>float()</code> to use it as a number. <code>import</code> lets you use functions from another module (e.g. <code>math</code>, <code>pandas</code>).") +
    H4("Hata mesajlarını okumak", "Reading error messages") +
    P("Python bir hatada <code>Traceback</code> ile başlayan birkaç satır basar. Önce <strong>son satıra</strong> bak: hatanın türü ve kısa açıklaması orada. Bir üstteki satır, hatanın hangi satırda olduğunu söyler.",
      "On an error Python prints a few lines starting with <code>Traceback</code>. Look at the <strong>last line</strong> first: it gives the error type and a short explanation. The line above tells you where it happened.") +
    TBL(["Hata", "Genelde nedeni"], ["Error", "Usual cause"], [
        ("FileNotFoundError", "Dosya yolu yanlış ya da Python'u başka bir klasörden başlattın.", "Wrong file path, or you started Python from another folder."),
        ("IndentationError", "Girinti tutarsız: bir blokta 4 boşluk, ötekinde 2 ya da sekme.", "Inconsistent indentation: 4 spaces in one block, 2 or a tab in another."),
        ("NameError", "Tanımlanmamış bir değişken ya da yazım hatası; ya da gereken satırı (ör. <code>import</code>) çalıştırmadın.", "An undefined variable or a typo; or you skipped a needed line (e.g. an <code>import</code>)."),
        ("KeyError", "Sözlükte ya da tabloda o adla bir anahtar ya da sütun yok; büyük/küçük harfe bak.", "No key or column with that name in the dictionary or table; check upper/lower case."),
        ("ModuleNotFoundError", "Paket bu ortamda kurulu değil ya da conda ortamını etkinleştirmedin.", "The package isn't installed in this environment, or you didn't activate the conda env.")]))

PY_EX_AGE = EX("p_age", "Python ile dosya okumak", "Reading a file with Python",
    "pandas kullanmadan, yalnızca yukarıdaki dosya okuma kalıbıyla <code>data/16s/metadata.tsv</code> dosyasını oku. Yaşı (4. sütun) <strong>40'tan büyük</strong> kaç örnek var?",
    "Without pandas, using only the file-reading pattern above, read <code>data/16s/metadata.tsv</code>. How many samples are <strong>older than 40</strong> (column 4)?",
    "Bir sayaç değişkeni tanımla (<code>n = 0</code>), döngüde koşul sağlanınca bir artır (<code>n += 1</code>). Yaşı <code>int()</code> ile sayıya çevirmeyi unutma.", "Define a counter (<code>n = 0</code>) and increase it in the loop when the condition holds (<code>n += 1</code>). Don't forget to convert age with <code>int()</code>.",
    'n = 0\nwith open("data/16s/metadata.tsv") as f:\n    f.readline()\n    for satir in f:\n        if int(satir.split("\\t")[3]) > 40:\n            n += 1\nprint(n)', where="python", ph=("sayı", "number"))

PD_INTRO = LESSON("p-pandas", "pandas'a giriş: tablolarla çalışmak", "Introduction to pandas: working with tables",
    P("<strong>pandas</strong>, tabloları (DataFrame) okumak ve işlemek için kullanılan kütüphane. Bir DataFrame'in satırları ve sütunları adlandırılmıştır: satır adlarına <strong>index</strong>, sütun adlarına <strong>columns</strong> denir.",
      "<strong>pandas</strong> is the library for reading and working with tables (DataFrames). A DataFrame's rows and columns have names: the row names are the <strong>index</strong>, the column names are the <strong>columns</strong>.") +
    CODE('import pandas as pd\n\nmeta = pd.read_csv("data/16s/metadata.tsv", sep="\\t", index_col=0)   # ilk sütun satır adı olsun\nprint(meta.head())          # ilk 5 satır\nprint(meta.shape)           # (satır, sütun)\nprint(meta.columns)         # sütun adları\nprint(meta.dtypes)          # her sütunun türü',
         'import pandas as pd\n\nmeta = pd.read_csv("data/16s/metadata.tsv", sep="\\t", index_col=0)   # use the first column as row names\nprint(meta.head())          # first 5 rows\nprint(meta.shape)           # (rows, columns)\nprint(meta.columns)         # column names\nprint(meta.dtypes)          # type of each column') +
    H4("Seçmek ve süzmek", "Selecting and filtering") +
    CODE('meta["age"]                          # tek sütun\nmeta[["group", "age"]]               # birden çok sütun\nmeta.loc["S03"]                      # adıyla bir satır\nmeta.loc["S03", "bmi"]               # satır ve sütun adıyla tek değer\nmeta.iloc[0]                         # sırasıyla ilk satır\n\nmeta[meta["age"] > 40]                                    # koşula uyan satırlar\nmeta[(meta["group"] == "Treatment") & (meta["sex"] == "F")]   # iki koşul birlikte: &\nmeta[~(meta["group"] == "Control")]                       # ~ koşulu tersine çevirir',
         'meta["age"]                          # one column\nmeta[["group", "age"]]               # several columns\nmeta.loc["S03"]                      # one row by name\nmeta.loc["S03", "bmi"]               # one value by row and column name\nmeta.iloc[0]                         # first row by position\n\nmeta[meta["age"] > 40]                                    # rows matching a condition\nmeta[(meta["group"] == "Treatment") & (meta["sex"] == "F")]   # two conditions together: &\nmeta[~(meta["group"] == "Control")]                       # ~ inverts a condition') +
    P("Koşulları birleştirirken <code>and</code>/<code>or</code> yerine <code>&amp;</code>/<code>|</code> kullanılır ve her koşul parantez içine alınır.",
      "When combining conditions, use <code>&amp;</code>/<code>|</code> instead of <code>and</code>/<code>or</code>, and put each condition in parentheses.") +
    H4("Özetlemek", "Summarising") +
    CODE('meta["group"].value_counts()               # her değerden kaç tane\nmeta["bmi"].mean()                          # ortalama\nmeta.groupby("group")["bmi"].mean()         # gruba göre ortalama\nmeta.sort_values("age", ascending=False)    # yaşa göre büyükten küçüğe sırala\nmeta["bmi_yuvarlak"] = meta["bmi"].round()  # yeni sütun',
         'meta["group"].value_counts()               # how many of each value\nmeta["bmi"].mean()                          # mean\nmeta.groupby("group")["bmi"].mean()         # mean per group\nmeta.sort_values("age", ascending=False)    # sort by age, descending\nmeta["bmi_rounded"] = meta["bmi"].round()   # new column') +
    P("Sayısal bir tabloda <code>sum()</code> ve <code>mean()</code> varsayılan olarak her <strong>sütunu</strong> özetler (<code>axis=0</code>). Her <strong>satırı</strong> özetlemek için <code>axis=1</code> verirsin. ASV tablosunda sütunlar örnek olduğu için <code>counts.sum()</code> her örneğin toplam okumasını verir.",
      "On a numeric table, <code>sum()</code> and <code>mean()</code> summarise each <strong>column</strong> by default (<code>axis=0</code>). To summarise each <strong>row</strong>, pass <code>axis=1</code>. In the ASV table the columns are samples, so <code>counts.sum()</code> gives each sample's total reads."))

PD_EX = EX("p_filter", "pandas ile süzmek", "Filtering with pandas",
    "pandas ile <code>metadata.tsv</code>'yi oku. <code>Treatment</code> grubunda olup cinsiyeti <code>M</code> olan kaç örnek var?",
    "Read <code>metadata.tsv</code> with pandas. How many samples are in the <code>Treatment</code> group <strong>and</strong> have sex <code>M</code>?",
    "İki koşulu <code>&amp;</code> ile birleştir, her birini paranteze al. Satır sayısını <code>len()</code> verir.", "Combine two conditions with <code>&amp;</code>, each in parentheses. <code>len()</code> gives the number of rows.",
    'import pandas as pd\nmeta = pd.read_csv("data/16s/metadata.tsv", sep="\\t", index_col=0)\nsecim = meta[(meta["group"] == "Treatment") & (meta["sex"] == "M")]\nprint(len(secim))', where="python", ph=("sayı", "number"))

# ============================================================ R
R_BASICS = LESSON("r-basics", "R'a ilk adım", "First steps in R",
    P("R kodunu RStudio'da, VS Code'da ya da terminalde <code>R</code> yazıp açılan konsolda satır satır çalıştırabilirsin (çıkmak için <code>q()</code>). Kodu <code>.R</code> uzantılı bir dosyaya yazıp <code>Rscript analiz.R</code> ile de çalıştırabilirsin. Herhangi bir fonksiyonun yardımına <code>?mean</code> gibi bakarsın.",
      "You can run R code line by line in RStudio, in VS Code, or in the console you get by typing <code>R</code> in the terminal (leave with <code>q()</code>). You can also write it in a <code>.R</code> file and run <code>Rscript analysis.R</code>. Look up any function's help with e.g. <code>?mean</code>.") +
    H4("Değişkenler ve vektörler", "Variables and vectors") +
    P("R'da değer atamak için <code>&lt;-</code> kullanılır. En temel veri yapısı <strong>vektör</strong>: aynı türden değerlerin sırası. Python'dan farklı olarak R'da sayım <strong>1'den</strong> başlar.",
      "In R you assign values with <code>&lt;-</code>. The most basic structure is the <strong>vector</strong>: an ordered set of values of the same type. Unlike Python, counting in R starts at <strong>1</strong>.") +
    CODE('okuma <- c(2140, 1876, 2532)        # c(): vektör oluşturur\nnames(okuma) <- c("S01", "S02", "S03")\nokuma[1]                 # ilk eleman\nokuma["S02"]             # adıyla\nlength(okuma); sum(okuma); mean(okuma)\nokuma / sum(okuma)       # işlem her elemana ayrı uygulanır\nokuma[okuma > 2000]      # koşula uyanlar',
         'reads <- c(2140, 1876, 2532)        # c(): creates a vector\nnames(reads) <- c("S01", "S02", "S03")\nreads[1]                 # first element\nreads["S02"]             # by name\nlength(reads); sum(reads); mean(reads)\nreads / sum(reads)       # the operation applies to each element\nreads[reads > 2000]      # elements matching a condition') +
    H4("Tablolar: data.frame", "Tables: data.frame") +
    CODE('meta <- read.delim("data/16s/metadata.tsv", row.names = 1)   # sekmeli dosya, ilk sütun satır adı\nhead(meta)        # ilk satırlar\nstr(meta)         # sütunlar ve türleri\ndim(meta)         # satır ve sütun sayısı\n\nmeta$age                          # tek sütun\nmeta["S03", "bmi"]                # [satır, sütun]\nmeta[meta$age > 40, ]             # koşula uyan satırlar, bütün sütunlar\nmeta[meta$group == "Treatment", c("sex", "bmi")]\nmean(meta$bmi[meta$group == "Control"])',
         'meta <- read.delim("data/16s/metadata.tsv", row.names = 1)   # tab-separated file, first column as row names\nhead(meta)        # first rows\nstr(meta)         # columns and their types\ndim(meta)         # number of rows and columns\n\nmeta$age                          # one column\nmeta["S03", "bmi"]                # [row, column]\nmeta[meta$age > 40, ]             # rows matching a condition, all columns\nmeta[meta$group == "Treatment", c("sex", "bmi")]\nmean(meta$bmi[meta$group == "Control"])') +
    P("Köşeli parantezde virgülden önceki kısım satırları, sonraki kısım sütunları seçer; bir tarafı boş bırakmak \"hepsi\" demektir. Sayım tabloları için <strong>matris</strong> de sık kullanılır: <code>as.matrix()</code> çevirir, <code>t()</code> satırlarla sütunları yer değiştirir, <code>rowSums()</code> ve <code>colSums()</code> satır ve sütun toplamlarını verir.",
      "Inside square brackets, the part before the comma selects rows and the part after selects columns; leaving one side empty means \"all\". Count tables are often handled as <strong>matrices</strong>: <code>as.matrix()</code> converts, <code>t()</code> swaps rows and columns, and <code>rowSums()</code> and <code>colSums()</code> give row and column totals.") +
    H4("Paketler", "Packages") +
    P("Paketleri bir kez kurar, her oturumda <code>library()</code> ile yüklersin. RStudio kullanıyorsan R içinden kurarsın (ilk ders): CRAN paketleri için <code>install.packages(\"vegan\")</code>, Bioconductor paketleri için <code>BiocManager::install(\"phyloseq\")</code> kullanılır. Terminal ve conda kullanıyorsan paketleri ortamı kurarken conda ile eklemek daha tutarlı olur (ikinci ders).",
      "You install a package once and load it in each session with <code>library()</code>. If you use RStudio you install from within R (first lesson): use <code>install.packages(\"vegan\")</code> for CRAN packages and <code>BiocManager::install(\"phyloseq\")</code> for Bioconductor packages. If you use the terminal and conda, adding packages with conda when you create the environment keeps things consistent (second lesson)."))

R_EX_BMI = EX("r_bmi", "R ile grup ortalaması", "A group mean in R",
    "R'da <code>metadata.tsv</code>'yi oku. <code>Treatment</code> grubundaki örneklerin ortalama BMI değeri kaç? <strong>2 ondalık basamakla</strong> yaz.",
    "Read <code>metadata.tsv</code> in R. What is the mean BMI of the samples in the <code>Treatment</code> group? Give it with <strong>2 decimals</strong>.",
    "Önce koşulla BMI sütununu süz, sonra <code>mean()</code> uygula.", "Filter the BMI column with a condition first, then apply <code>mean()</code>.",
    'meta <- read.delim("data/16s/metadata.tsv", row.names = 1)\nmean(meta$bmi[meta$group == "Treatment"])', where="r", ph=("ör. 25.50", "e.g. 25.50"))

R_QUIZ_EXTRA = ("R'da <code>x &lt;- c(10, 20, 30)</code> ise <code>x[1]</code> nedir?", "In R, if <code>x &lt;- c(10, 20, 30)</code>, what is <code>x[1]</code>?",
    [("10", "10"), ("20", "20"), ("Hata", "An error")], 0,
    "R'da sayım 1'den başlar; Python'da <code>x[0]</code> ilk eleman olurdu.", "R counts from 1; in Python <code>x[0]</code> would be the first element.")
PY_QUIZ_EXTRA = ("Python'da <code>ornekler = [\"S01\", \"S02\", \"S03\"]</code> ise <code>ornekler[1]</code> nedir?", "In Python, if <code>samples = [\"S01\", \"S02\", \"S03\"]</code>, what is <code>samples[1]</code>?",
    [("\"S01\"", "\"S01\""), ("\"S02\"", "\"S02\""), ("Hata", "An error")], 1,
    "Python'da sayım 0'dan başlar.", "Python counts from 0.")

R_QUIZ_DF = ("<code>meta[meta$group == \"Control\", ]</code> ne döndürür?", "What does <code>meta[meta$group == \"Control\", ]</code> return?",
    [("Control grubundaki satırları, bütün sütunlarıyla", "The rows in the Control group, with all columns"), ("Yalnızca group sütununu", "Only the group column"), ("Bir hata", "An error")], 0,
    "Virgülden önceki koşul satırları seçer; virgülden sonrası boş olduğu için bütün sütunlar gelir.", "The condition before the comma selects rows; nothing after the comma means all columns.")
R_QUIZ_LIB = ("vegan'ı dün kurdun. Bugün yeni bir R oturumunda <code>vegdist</code> \"could not find function\" hatası veriyor. Ne yapmalısın?", "You installed vegan yesterday. Today, in a new R session, <code>vegdist</code> gives \"could not find function\". What should you do?",
    [("Paketi yeniden kurmak", "Reinstall the package"), ("<code>library(vegan)</code> ile paketi yüklemek", "Load the package with <code>library(vegan)</code>"), ("R'ı yeniden kurmak", "Reinstall R")], 1,
    "Paket bir kez kurulur ama her oturumda yüklenmesi gerekir.", "A package is installed once but must be loaded in every session.")
R_QUIZ_PROJ = ("RStudio'da <code>read.delim(\"data/16s/metadata.tsv\")</code> \"cannot open file\" hatası veriyor. En olası neden?", "In RStudio, <code>read.delim(\"data/16s/metadata.tsv\")</code> gives \"cannot open file\". Most likely cause?",
    [("Dosya bozuk", "The file is corrupted"), ("Çalışma klasörü starterpack-data değil; projeyi açmak ya da getwd() ile kontrol etmek gerekir", "The working folder isn't starterpack-data; open the project or check with getwd()"), ("vegan yüklü değil", "vegan isn't loaded")], 1,
    "Göreli yollar çalışma klasörüne göre okunur. RStudio projesi bunu kendiliğinden ayarlar.", "Relative paths are read from the working folder. An RStudio project sets it for you.")
