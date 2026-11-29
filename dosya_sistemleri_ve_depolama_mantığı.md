#DOSYA SİSTEMLERİ VE DEPOLAMA MANTIĞI

##Dosya Sistemi (File System) Nedir?
Dosya sistemi, bir depolama cihazında bulunan verilerin nasıl düzenleneceğini, saklanacağını, bulunacağını ve yönetileceğini belirleyen yapıdır.
Bilgisayarımızda oluşturduğumuz her dosyanın bir adı, boyutu, konumu ve bazı özellikleri bulunur.

DOSYA SİSTEMİNİ GÖREVLERİ
Bir dosya sistemi temel olarak şu görevleri yerine getirir:
1. Dosya oluşturma: Yeni dosyaların depolama alanına kaydedilmesini sağlar.
2. Dosya silme: Silinen dosyaların kullandığı alanları yeniden kullanılabilir hale getirir.
3. Dosya okuma: İstenen dosyanın depolama alanındaki konumunu bulur ve verileri işletim sistemine aktarır.
4. Dosya yazma: Yeni verilerin diske kaydedilmesini sağlar.
5. Dosya düzenleme: Klasörleri ve dosyaların konum bilgilerini yönetir.
6. İzin yönetimi: Hangi kullanıcının hangi dosyaya erişebileceğini belirler.
7. Alan yönetimi: Hangi depolama alanlarının dolu, hangilerinin boş olduğunu takip eder.

Dosya sistemi tek başına çalışmaz. İşletim sistemi, dosya sistemi ve depolama donanımı birlikte çalışır.

## DOSYA SİSTEMLERİ

Her işletim sistemi depolama alanını yönetmek için aynı dosya sistemini kullanmaz. En yaygın dosya sistemlerinden üçü NTFS, ext4 ve APFS'tir.

##NTFS(NEW TECHNOLOGY FİLE SYSTEM)
Geliştirici: Microsoft
Kullanım alanı: Windows işletim sistemleri

NTFS, Windows işletim sistemlerinde yaygın olarak kullanılan dosya sistemidir. 1993 yılında Windows NT ile kullanılmaya başlanmıştır.

Önemli özellikleri:
- Büyük boyutlu dosyaları ve diskleri destekler.
- Dosya ve klasörler için erişim izinleri tanımlayabilir.
- Dosya sıkıştırma özelliğine sahiptir.
- Şifreleme desteği sunar.
- Günlükleme (Journaling) mekanizması bulunur.
- Dosyaların özelliklerini ve konumlarını MFT (Master File Table) adlı temel veri yapısında takip eder.

MFT NEDİR?
MFT, NTFS dosya sisteminin en önemli yapılarından biridir.

Depolama alanındaki dosyalarla ilgili bilgileri tutar.

Örneğin:
- Dosyanın adı
- Dosya boyutu
- Dosyanın disk üzerindeki konumu
- Dosya izinleri
- Dosyanın zaman bilgileri
Bir dosyayı açmak istediğimizde NTFS, dosyanın hangi alanlarda bulunduğunu belirlemek için MFT'deki kayıtları kullanır.
Yazılımcı açısından önemi: Windows üzerinde çalışan uygulamaların dosya oluşturma, silme, okuma ve izin işlemlerinin arka planında NTFS gibi dosya sistemleri bulunur.

##ext4(FOURTH EXTENDED FİLESYSTEM)
Geliştirici topluluğu: Linux çekirdeği geliştiricileri
Kullanım alanı: Linux dağıtımları

ext4, Linux sistemlerinde yaygın olarak kullanılan dosya sistemlerinden biridir. ext4, kendisinden önce gelen ext2 ve ext3 dosya sistemlerinin geliştirilmiş devamıdır.

Önemli özellikleri:
- Büyük dosya ve disk kapasitelerini destekler.
- Günlükleme (Journaling) özelliğine sahiptir.
- Extent yapısını kullanır.
- Dosya sistemi performansı ve kararlılığı için çeşitli iyileştirmeler içerir.
- Linux izin ve sahiplik sistemiyle çalışır.

INODE NEDİR?
ext4 dosya sisteminde önemli kavramlardan biri inode'dur. 
Inode, bir dosyanın adı dışındaki temel bilgilerini ve verilerinin nerede bulunduğuna ilişkin bilgileri tutan veri yapısıdır.

Örneğin:
- Dosya boyutu
- Dosya türü
- Erişim izinleri
- Dosyanın sahibi
- Oluşturulma/değiştirilme ve erişim zamanları
- Veri bloklarına ilişkin konum bilgileri
Önemli ayrıntı: Dosya adı, inode içerisinde tutulmaz. Dosya adı ile inode numarası arasındaki bağlantı dizinlerde (directory entries) saklanır.

##APFS(APPLE FİLE SYSTEM)
Geliştirici: Apple
Kullanım alanı: macOS, iOS ve diğer Apple işletim sistemleri


APFS, Apple tarafından geliştirilen modern dosya sistemidir. Özellikle SSD depolama cihazları düşünülerek tasarlanmıştır.

Önemli özellikleri:
- SSD depolama için optimize edilmiştir.
- Güçlü şifreleme desteği sunar.
- Snapshot özelliğine sahiptir.
- Copy-on-Write (Yazarken Kopyalama) mantığını kullanır.
- Dosya ve dizinlerin kopyalanmasını verimli hale getiren klonlama desteği vardır.
- Birden fazla mantıksal birimin aynı depolama alanını paylaşmasını sağlayabilir.

SNAPSHOT NEDİR?
Snapshot, dosya sisteminin belirli bir zamandaki durumunun görüntüsünü tutar.
Örneğin saat 10.00'da bilgisayarındaki dosyaların durumunu düşün. Daha sonra bazı dosyaları değiştirdin veya sildin. 
Snapshot sayesinde önceki durumun belirli bir görüntüsüne geri dönmek mümkün olabilir.

COPY-ON-WRİTE NEDİR?
Bir veri üzerinde değişiklik yapılacağı zaman mevcut veri doğrudan ezilmek yerine yeni veri yazılır ve ilgili metadata güncellenir. 
Bu yaklaşım özellikle dosya sistemi tutarlılığı ve snapshot işlemlerinde önemlidir.

##FAT (File Allocation Table - Dosya Ayırma Tablosu), FAT16, FAT32
FAT, ilk olarak MS-DOS için geliştirilmiş en eski ve en basit dosya sistemlerinden biridir. FAT32 en yaygın uyumlu sürümdür. Yani neredeyse her şeyde çalışır.
Sınırlamaları arasında maksimum 4GB dosya boyutu, dosyaların parçalı saklanmasına yatkınlık ve dosya izinleri, günlük kaydı, şifreleme ve sıkıştırma gibi modern özelliklerin bulunmaması sayılabilir. Ayrıca, birim adı karakterlerinde de kısıtlamaya sahiptir. 
Bu dezavantajlara rağmen, FAT32 küçük USB sürücüler ve SD kartlar için kullanışlı olmaya devam ediyor.

##exFAT (Extended File Allocation Table - Genişletilmiş Dosya Ayırma Tablosu)
2006 yılında Microsoft tarafından çıkarılan exFAT, aslen FAT32'nin günümüzün depolama ihtiyaçları için modern şekilde yükseltilmiş halidir. Çok büyük dosyaları ve büyük bölümleri alabilir, disk alanını verimli kullanır, Windows ve macOS'ta çalışır. 
exFAT, performansı artırıyor ve farklı platformlarda destekleniyor olsa da dosya düzeyinde izinler, günlük kaydı ve şifreleme gibi gelişmiş özellikleri içermez ve zamanla dosyaların parçalı saklanmasına neden olabilir.

##HFS, HFS+ (Hierarchical File System - Hiyerarşik Dosya Sistemi)
1986 yılında çıkarılan HFS ve HFS+ (1998), APFS'den önce Apple'ın kullandığı dosya sistemleriydi. Bu sistemde verileri meta veriler ve kaynak çatalları kullanarak hiyerarşik olarak düzenlenir.
Bu sistemler, günlük kaydı, şifreleme ve sıkıştırma gibi modern özellikleri içermez, dosya ve bölüm boyutu sınırlamaları vardır ve dosyalar sistemler arasında taşındığında kaynak çatal verilerini kaybedebilirler.
 
 ##ReFS (Resilient File System - Dayanıklı Dosya Sistemi)
ReFS Microsoft'un veri koruma ve güvenilirlik için tasarladığı yeni dosya sistemidir.
Ancak daha çok Windows Server ve kurumsal ortamlarda kullanılır ve günlük tüketici depolama gereksinimleri veya USB flash sürücüler için tasarlanmamıştır.


##Blok Yapısı (Block Structure) Nedir?
Bilgisayarlar dosyaları depolama cihazına tek parça halinde yerleştirmek zorunda değildir. Dosyalar, dosya sisteminin yönettiği belirli büyüklükteki alanlarda saklanabilir. Bu alanlara blok (Block) denir.
Bir diski çok sayıda küçük kutudan oluşan büyük bir depo gibi düşünebilirsin. Her kutu belirli miktarda veri saklayabilir.

BLOKLAR NASIL ÇALIŞIR?
Örneğin:
- Bir dosyanın boyutu: 10 KB
- Dosya sisteminin blok boyutu: 4 KB

Bu dosyanın saklanması için 3 blok gerekir.

Blok	            Saklanan veri	            Boş alan
1. blok              	4 KB	                  0 KB
2. blok	                4 KB                      0 KB
3. blok	                2 KB	                  2 KB
Toplam                 	10 KB	                  2 KB

Burada dikkat etmen gereken nokta, dosyanın 10 KB olmasına rağmen 12 KB'lık alan kullanmasıdır.
Son bloktaki kullanılmayan alana iç parçalanma (Internal Fragmentation) denir.

BLOK BOYUTU NEDEN ÖNEMLİDİR?
Blok boyutu, depolama alanının nasıl kullanılacağını ve dosya işlemlerinin nasıl yönetileceğini etkiler.

Örneğin:
- Küçük bloklar, küçük dosyalarda alan israfını azaltabilir.
- Büyük bloklar, büyük dosyaların yönetiminde bazı durumlarda verimlilik sağlayabilir.
- Yanlış iş yükü için seçilen blok boyutu alan kullanımını olumsuz etkileyebilir.
Ancak blok boyutunun büyümesi her zaman hız artışı anlamına gelmez.

BLOK,SEKTÖR VE KÜME(CLUSTER) ARASINDAKİ FARK

##SEKTÖR(SECTOR)
Depolama cihazının adreslenebilen temel alanlarından biridir. HDD'lerde fiziksel sektörler bulunur. Günümüzde birçok disk 512 bayt veya 4096 bayt sektör boyutları kullanır.

##BLOK(BLOCK)
Dosya sisteminin verileri yönetmek için kullandığı mantıksal birimdir.

##KÜME(CLUSTER)
Özellikle Windows ve NTFS terminolojisinde dosyalara alan ayırmak için kullanılan bir veya daha fazla sektörün oluşturduğu tahsis birimidir.

Örneğin NTFS üzerinde 4 KB'lık bir küme kullanılabilir.
Bu, her dosyanın en az 4 KB yer kaplayacağı anlamına gelir (boş dosyalar ve özel durumlar hariç). Linux'ta ext4 için de genellikle 4 KB blok boyutu kullanılır.

##Dosyalar diskte nasıl yerleştirilir?
Bir dosyanın verileri diskte farklı alanlarda bulunabilir.
Dosyanın parçalarının farklı konumlara dağılması parçalanma (Fragmentation) olarak adlandırılır.

FRAGMENTATİON NEDEN ÖNEMLİDİR?
Özellikle HDD'lerde okuma kafasının farklı konumlara gitmesi gerektiği için performans düşebilir.
SSD'lerde mekanik hareket olmadığı için bu durum HDD kadar büyük bir performans problemi oluşturmaz.
Ancak SSD'lerde de dosya sisteminin veri yerleşimi, metadata işlemleri ve depolama yönetimi performansı etkileyebilir.

##Günlükleme (Journaling) nedir?
Bir dosyayı kaydettiğini düşün. Tam kaydetme sırasında bilgisayar aniden kapanırsa ne olur?
Dosya sistemi, işlem sırasında bazı verilerin veya metadata bilgilerinin yarım kalması nedeniyle tutarsız hale gelebilir.
Journaling mekanizması, belirli dosya sistemi değişikliklerinin önceden bir günlüğe kaydedilmesini sağlar.

Örneğin:
1. Bir dosya üzerinde değişiklik yapılması planlanır.
2. Yapılacak işlem günlük kaydına alınır.
3. İşlem gerçekleştirilir.
4. İşlem tamamlandığında günlük kaydı güncellenir.
Bilgisayar beklenmedik şekilde kapanırsa dosya sistemi açılışta bu günlükten yararlanarak tutarlılığı yeniden sağlamaya çalışabilir.


##HDD (Hard Disk Drive) Çalışma Prensibi
HDD, bilgisayarlarda uzun yıllardır kullanılan mekanik bir depolama teknolojisidir. Verileri manyetik olarak dönen disk plakaları üzerinde saklar.

HDD'NİN TEMEL PARÇALARI

    Parça	                                             Görevi
Plaka (Platter)                              Verilerin manyetik olarak saklandığı disk
Motor (Spindle Motor)	                     Plakaları döndürür
Okuma/yazma kafası                           Verileri okur ve yazar
Aktüatör kolu	                             Kafayı istenen konuma hareket ettirir
Kontrol kartı	                             Diskin elektronik işlemlerini yönetir

##HDD NASIL VERİ OKUR?
Bir bilgisayarda fotoğraf açmak istediğini düşün.

HDD'de bu işlem şu şekilde gerçekleşir:
1. İşletim sistemi fotoğrafın okunmasını ister.
2. Disk kontrolcüsü verinin bulunduğu konumu belirler.
3. Plakalar dönmeye devam eder.
4. Okuma/yazma kafası ilgili konuma hareket eder.
5. Manyetik olarak saklanan veri okunur.
6. Veri bilgisayara aktarılır.

Burada iki önemli süre vardır:

- Seek Time (Arama süresi): Okuma/yazma kafasının doğru konuma gitmesi için geçen süre.
- Rotational Latency (Dönme gecikmesi): İstenen verinin kafanın altına gelmesi için diskin dönmesini bekleme süresi.
Bu iki mekanik işlem HDD'nin erişim gecikmesini artırır.

HDD'NİN AVANTAJLARI VE DEZAVANTAJLARI

AVANTAJLARI:
Genellikle daha uygun maliyetli yüksek kapasite sunar.
Büyük miktarda veriyi saklamak için tercih edilebilir.
Uzun süreli arşivleme gibi işlerde kullanılabilir.

DEZAVANTAJLARI
SSD'lerden daha yavaştır.
Hareketli mekanik parçaları vardır.
Darbe ve titreşimlerden etkilenebilir.
Çalışırken ses ve titreşim oluşturabilir.

##SSD (Solid State Drive) Çalışma Prensibi
SSD, verileri NAND Flash bellek hücrelerinde saklayan elektronik depolama teknolojisidir. 
HDD'nin aksine içerisinde dönen plakalar veya hareket eden okuma kafaları bulunmaz. Veriler elektriksel olarak programlanabilen ve okunabilen bellek hücrelerinde tutulur.

SSD£NİN TEMEL PARÇALARI
   Parça	                                Görevi
 NAND Flash bellek              	 Verilerin kalıcı olarak saklandığı alan
 Kontrolcü (Controller)	             Veri okuma, yazma ve yönetim işlemlerini gerçekleştirir
 DRAM Cache (varsa)	                 Adresleme ve yönetim işlemlerine yardımcı olur
 Firmware	                         SSD'nin çalışma mantığını yöneten yazılım
 Arayüz                           	 Bilgisayarla veri iletişimini sağlar.
 
 ##NAND FLASH NEDİR?
 NAND Flash, elektrik kesildiğinde de verileri saklayabilen bir bellek teknolojisidir. SSD'lerde veriler bu bellek hücrelerine kaydedilir.

Hücreler saklayabildikleri bit sayısına göre farklı türlere ayrılır:

Tür	     Hücre başına bit	            Genel özellik
SLC	          1	                  Yüksek dayanıklılık ve performans
MLC	          2	                  Daha fazla depolama yoğunluğu
TLC	          3	                  Yaygın kullanılan tür
QLC	          4	                  Daha yüksek kapasite, genellikle daha düşük yazma dayanıklılığı

 
## SSD NASIL VERİ OKUR?
 Bir bilgisayarda Python dosyanı açtığını düşün.
1. İşletim sistemi dosyanın okunmasını ister.
2. SSD kontrolcüsü verinin bulunduğu NAND Flash alanını belirler.
3. Bellek hücrelerinden veri okunur.
4. Kontrolcü gerekli hata düzeltme ve yönetim işlemlerini gerçekleştirir.
5. Veri bilgisayara aktarılır.
SSD'de mekanik hareket olmadığı için erişim gecikmesi HDD'ye göre çok daha düşüktür.

##SSD'DE VERİ YAZMA NASIL GERÇEKLEŞİR?
SSD'nin çalışma mantığında önemli bir detay vardır:

NAND Flash bellek, HDD gibi istenen herhangi bir veriyi doğrudan üzerine yazarak değiştirmez.

Genel olarak:
- Veriler sayfa (Page) birimlerinde okunur ve programlanır.
- Silme işlemi daha büyük blok (Erase Block) birimlerinde gerçekleştirilir.
- Kullanılmış bir alanın yeniden kullanılabilmesi için ilgili silme işleminin yapılması gerekir.
Bu nedenle SSD kontrolcüsü verilerin nereye yazılacağını, hangi alanların kullanılacağını ve hangi alanların silineceğini yönetir.

##WEAR LEVELİNG NEDİR?
NAND Flash bellek hücrelerinin sınırlı yazma/silme ömrü vardır. Wear Leveling, yazma ve silme işlemlerinin bellek hücrelerine dengeli şekilde dağıtılmasını sağlayan tekniktir.
Amaç, belirli bellek hücrelerinin diğerlerinden çok daha hızlı yıpranmasını önlemektir.


##TRIM NEDİR?
SSD'de bir dosyayı sildiğinde dosya sistemi o alanı boş olarak işaretler. Ancak SSD'nin kontrolcüsü bu alanın artık kullanılmadığını hemen öğrenemeyebilir.
TRIM komutu, işletim sisteminin SSD'ye hangi veri alanlarının artık geçerli olmadığını bildirmesini sağlar. 
Böylece SSD, gelecekteki yazma işlemleri için bellek alanlarını daha verimli yönetebilir.


##GARBAGE COLLECTİON NEDİR?
SSD kontrolcüsü, kullanılmayan veya geçersiz sayfaları içeren blokları yeniden kullanılabilir hale getirmek için gerekli veri taşıma ve silme işlemlerini gerçekleştirir. 
Bu işleme Garbage Collection denir.


##HDD ve SSD KARŞILAŞTIRILMASI
    Özellik	                 HDD	                           SSD
Çalışma prensibi	       Manyetik	                NAND Flash
Hareketli parça	             Var	                      Yok
Erişim süresi	         Daha yüksek	                 Daha düşük
Okuma/yazma          Genellikle daha yavaş    	   Genellikle daha hızlı
Ses	                Mekanik ses çıkarabilir	          Sessiz
Darbe dayanımı	           Daha düşük	           Genellikle daha yüksek
Enerji tüketimi       Genellikle daha yüksek	   Genellikle daha düşük
Veri saklama	      Elektrik olmadan	              Elektrik olmadan
Yazma ömrü	            Mekanik aşınma	            Sınırlı yazma/silme döngüsü

##SSD neden HDD'den daha hızlıdır?
Bu sorunun cevabı yalnızca SSD'nin yeni teknoloji olması değildir. Asıl fark çalışma prensiplerinden kaynaklanır.

HDD'de:
- Diskin dönmesi gerekir.
- Okuma kafasının hareket etmesi gerekir.
- Verinin bulunduğu konuma ulaşılması beklenir.

SSD'de:
- Mekanik hareket bulunmaz.
- Veriye elektronik olarak erişilir.
- Erişim gecikmesi çok daha düşüktür.
Bu nedenle özellikle küçük ve birbirinden farklı konumlarda bulunan dosyaların okunmasında SSD önemli bir avantaj sağlar.

##SATA SSD VE NVMe SSD FARKI
SSD'lerin hepsi aynı hızda değildir.
SATA SSD:
- SATA arayüzünü kullanır.
- Genellikle 2,5 inç biçiminde karşımıza çıkar.
- SATA III bağlantısının teorik bant genişliği yaklaşık 600 MB/s'dir.

NVMe SSD:
- PCIe üzerinden çalışır.
- Genellikle M.2 biçiminde bulunur.
- Çok daha yüksek veri aktarım hızlarına ulaşabilir.
- Paralel veri işlemlerini daha verimli yönetir.

##VERİ OKUMA VE YAZMA HIZ NEYE BAĞLIDIR?
Depolama performansını etkileyen birkaç önemli kavram vardır.

##READ SPEED(OKUMA HIZI)
Depolama cihazının sakladığı verileri ne kadar hızlı okuyabildiğini ifade eder.

Örneğin:
- Bir fotoğrafı açmak
- Bir Python dosyasını okumak
- Bir programı başlatırken gerekli dosyaları yüklemek
Bu işlemlerde okuma performansı önemlidir.

##WRİTE SPEED(YAZMA HIZI)
Depolama cihazının yeni verileri ne kadar hızlı kaydedebildiğini ifade eder.

Örneğin:
- Yeni bir dosya oluşturmak
- Büyük bir video dosyasını kaydetmek
- Veritabanına kayıt eklemek
- Programın oluşturduğu çıktıları diske yazmak
Bu işlemlerde yazma performansı önemlidir.

##SEQUENTİAL VE RANDOM READ/WRİTE
Sequential (Sıralı okuma/yazma):
Verilerin birbirini takip eden konumlardan okunması veya yazılmasıdır.

Örneğin 10 GB boyutunda bir video dosyasını başka bir diske kopyalamak.

Random (Rastgele okuma/yazma):
Verilerin birbirinden farklı konumlardan okunması veya yazılmasıdır.

Örneğin bir veritabanında farklı konumlarda bulunan küçük kayıtların okunması.

##IOPS NEDİR?
IOPS (Input/Output Operations Per Second), depolama cihazının saniyede gerçekleştirebildiği giriş/çıkış işlem sayısını ifade eder.
Örneğin bir SSD'nin saniyede 50.000 küçük okuma işlemi gerçekleştirdiğini düşün. Bu durumda ilgili test koşullarında 50.000 IOPS performansı göstermiş olur.

IOPS özellikle:
- Veritabanlarında
- Sunucularda
- Sanallaştırma sistemlerinde
- Çok sayıda küçük dosyayla çalışan uygulamalarda
önemlidir.

##LATENCY(GECİKME) NEDİR?
Bir veri isteğinin gönderilmesinden verinin alınmasına kadar geçen süredir.
Örneğin bir program diskteki bir dosyayı okumak istediğinde, isteğin karşılanması için geçen süre erişim gecikmesidir. 
Gecikme ne kadar düşükse veri isteği o kadar hızlı karşılanır.

Kavram	                Anlamı
Read Speed	       Veri okuma hızı
Write Speed	       Veri yazma hızı
IOPS	           Saniyedeki işlem sayısı
Latency	           Bir işlemin yanıtlanma gecikmesi
Throughput	       Birim zamanda aktarılan veri miktarı

##Partition, Format ve Mount Kavramları

##PARTİTİON(DİSK BÖLÜMÜ)
Bir fiziksel depolama cihazının mantıksal bölümlere ayrılmasıdır.
Örneğin bilgisayarında tek bir fiziksel SSD olduğunu düşün. Bu SSD'yi iki bölüme ayırabilirsin:
- C: Windows ve program dosyaları
- D: Kişisel dosyalar ve projeler
Bunlar ayrı fiziksel diskler olmak zorunda değildir. Aynı fiziksel diskin farklı bölümleri olabilir.

Neden kullanılır?
- İşletim sistemi ile kişisel verileri ayırmak.
- Birden fazla işletim sistemi kurmak.
- Depolama alanını farklı amaçlarla düzenlemek.

##FORMAT(BİÇİMLENDİRME)
Bir depolama bölümüne dosya sistemi oluşturulması işlemidir. Örneğin yeni bir disk aldığında onu NTFS veya ext4 olarak biçimlendirebilirsin.
Biçimlendirme işlemi dosya sisteminin gerekli yönetim yapılarını oluşturur.

Dikkat: Biçimlendirme, diskteki mevcut verileri kaybettirebilir. Özellikle yeni bir dosya sistemi oluşturulması sırasında eski verilere erişim kaybolabilir.

##MOUNT(BAĞLAMA)
Linux ve macOS gibi işletim sistemlerinde bir dosya sisteminin işletim sisteminin dizin ağacında erişilebilir hale getirilmesine Mount denir.
Windows'ta ise genellikle C: veya D: gibi sürücü harfleri kullanılır.

##DOSYA SİSTEMLERİ VE DEPOLAMA GÜVENLİĞİ

##File Permissions (Dosya İzinleri)
Dosyaları kimin okuyabileceğini, değiştirebileceğini veya çalıştırabileceğini belirler.

##Encryption (Şifreleme)
Verilerin yetkisiz kişiler tarafından okunmasını önlemek için kullanılır.
Örneğin BitLocker, Windows'ta disk şifreleme çözümlerinden biridir.

##Backup (Yedekleme)
Verilerin kaybolması durumunda tekrar elde edilebilmesini sağlar.
Örneğin bir yazılım projesinin hem bilgisayarda hem de GitHub'da bulunması farklı kopyalara sahip olmanı sağlar. Ancak GitHub tek başına bütün dosyaların ve verilerin eksiksiz yedeği anlamına gelmez.


##Data Recovery (Veri Kurtarma)
Silinen veya erişilemeyen verilerin yeniden elde edilmesi için kullanılan yöntemlerdir.
Bir dosya silindiğinde bazı durumlarda verinin kendisi hemen fiziksel olarak silinmez; dosya sistemindeki ilgili alan kullanılabilir olarak işaretlenebilir. Ancak SSD'lerde TRIM ve arka plan işlemleri nedeniyle kurtarma şansı azalabilir.
