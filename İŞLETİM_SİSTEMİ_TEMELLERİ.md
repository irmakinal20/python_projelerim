#İŞLETİM SİSTEMİ TEMELLERİ


##İŞLETİM SİSTEMİ NEDİR?
Bilgisayarın donanım kaynaklarını yöneten ve kullanıcı ile bilgisayar donanımı arasında iletişim sağlayan temel sistem yazılımıdır
Bilgisayarımızda kullandığımız uygulamalar doğrudan donanımla iletişim kurmak yerine genellikle işletim sistemi üzerinden işlem yapar.

##İŞLETİM SİSTEMİ TÜRLERİ

1.MASAÜSTÜ İŞLETİM SİSTEMLERİ:
Kişisel bilgisayarlarda kullanılır 
Örnek:Windows,macOs,Linux.

2. MOBİL İŞLETİM SİSTEMLERİ:
Akıllı telefon ve tabletlerde kullanılır.
Örnek: Android, iOS.

3.SUNUCU İŞLETİM SİSTEMLERİ:
Sunucu bilgisayarların ve ağ hizmetlerinin yönetiminde kullanılır.
Örnek: Linux Server, Windows Server.

4.GÖMÜLÜ İŞLETİM SİSTEMLERİ:
Belirli bir görevi yerine getiren cihazlarda kullanılır.
Örnek: Akıllı televizyonlar, otomotiv kontrol sistemleri, endüstriyel cihazlar.

5.GERÇEK ZAMANLI İŞLETİM SİSTEMLERİ(RTOS)
Belirli işlemlerin belirlenen zaman sınırları içerisinde tamamlanmasını hedefler.
Örnek: Robotik sistemler, otomotiv kontrol üniteleri, tıbbi cihazlar.


##KERNEL(ÇEKİRDEK)
Kernel (Çekirdek), işletim sisteminin en temel bileşenidir. Donanım kaynaklarını yönetir ve uygulamalar ile donanım arasındaki iletişimi sağlar.

KERNEL'İN GÖREVLERİ:
- İşlemci kaynaklarını yönetmek.
- Bellek yönetimini gerçekleştirmek.
- Süreçlerin çalışmasını düzenlemek.
- Donanım aygıtlarıyla iletişimi sağlamak.
- Dosya sistemi işlemlerini desteklemek.
- Sistem güvenliğini ve erişim kontrolünü sağlamak.
- Donanım kesmelerini (Interrupt) yönetmek.

##KERNEL TÜRLERİ

1.MONOLİTHİC KERNEL(TEK PARÇALI ÇEKİRDEK):
İşletim sisteminin birçok temel hizmeti çekirdek alanında çalışır.

Özellikleri:
- Performans açısından avantaj sağlayabilir.
- Çekirdek bileşenleri birbirleriyle doğrudan iletişim kurabilir.
- Bir çekirdek bileşenindeki hata sistemi etkileyebilir.
Örnek: Linux çekirdeği.


2.MİCROKERNEL(MİKRO ÇEKİRDEK)
Çekirdek içerisinde yalnızca temel işlevler tutulur. Diğer hizmetler kullanıcı alanında çalışabilir.

Özellikleri:
- Daha küçük çekirdek yapısına sahiptir.
- Bileşenler arasında daha fazla yalıtım sağlayabilir.
- İletişim maliyeti performansı etkileyebilir.
Örnek: MINIX 3.

3.HYBRİD KERNEL(HİBİRTİ ÇEKİRDEK)
Monolitik ve mikro çekirdek yaklaşımlarının bazı özelliklerini bir arada kullanır.

Örnek: Windows NT ailesi ve XNU (macOS/iOS).

##USER MODE VE KERNEL MODE

USER MODE:
Normal uygulamaların çalıştığı sınırlı yetkili çalışma alanıdır.

Örneğin:
- Google Chrome
- Microsoft Word
- Hesap makinesi
- Oyunlar
Bu uygulamalar donanımın tüm kaynaklarına doğrudan erişemez.


KERNEL MODE:
İşletim sistemi çekirdeğinin çalıştığı ayrıcalıklı çalışma modudur.
Donanım üzerinde daha geniş yetkilere sahiptir.
Örnek: Bir uygulamanın dosya açmak istediğini düşün. Uygulama bu isteği işletim sistemine iletir. Gerekli sistem çağrısı aracılığıyla çekirdek devreye girer ve dosya erişimini gerçekleştirir.

##SYSTEM CALL(SİSTEM ÇAĞRISI)
Sistem çağrıları, kullanıcı modunda çalışan uygulamaların işletim sisteminin çekirdek hizmetlerinden yararlanmasını sağlayan mekanizmalardır.

Örnek:
- Dosya açmak.
- Dosyaya veri yazmak.
- Yeni süreç oluşturmak.
- Bellek ayırmak.
- Programı sonlandırmak.
Yazılımcılar açısından önemlidir çünkü uygulamaların işletim sistemiyle iletişim kurmasının temel yollarından biridir.


##PROCESS(SÜREÇ) VE  THREAD(İŞ PARÇAÇIĞI)

##PROCESS(SÜREÇ):
Process, çalıştırılmakta olan bir programın işletim sistemi tarafından yönetilen örneğidir.

Burada program ve süreç arasındaki farkı anlamalısın.
- Program: Bilgisayarda bulunan ve henüz çalıştırılmamış kod dosyasıdır.
- Süreç: Bu programın çalıştırılmasıyla oluşan aktif örnektir.
Örneğin bilgisayarında bir Python dosyası olduğunu düşün:

hesaplama.py

Bu dosya henüz çalıştırılmadığında bir programdır.

Dosyayı çalıştırdığında işletim sistemi ona gerekli kaynakları ayırır ve bir süreç oluşturur.

Her sürecin kendisine ait bazı bilgileri bulunur:
- Process ID (PID): Sürecin benzersiz kimliği.
- Bellek alanı.
- Program kodu.
- Açık dosyalar.
- Kullanılan kaynaklar.
- Çalışma durumu.

##PROCESS STATE(SÜREÇ DURUMLARI):
Bir süreç çalışması sırasında farklı durumlardan geçer.

New (Yeni):	Süreç oluşturulmaktadır.
Ready (Hazır):	İşlemciye atanmayı beklemektedir.
Running (Çalışıyor):İşlemci üzerinde çalışmaktadır.
Waiting / Blocked (Bekliyor):	Bir olayın veya giriş-çıkış işleminin tamamlanmasını beklemektedir.
Terminated (Sonlandı):Süreç çalışmasını bitirmiştir.

Günlük hayattan örnek:

Bilgisayarında bir video izlediğini düşün.
- Video oynatıcı açılır: New.
- Çalışmak için işlemci bekler: Ready.
- Video oynatılmaya başlar: Running.
- İnternet verisinin gelmesini bekler: Waiting.
- Video oynatıcı kapatılır: Terminated.

##PCB(PROCESS CONTROL BLOCK)
PCB, işletim sisteminin her süreç hakkında tuttuğu bilgileri içeren veri yapısıdır.
Türkçesi Süreç Kontrol Bloğu'dur.

PCB içerisinde genellikle şunlar bulunur:
- Süreç kimliği (PID).
- Süreç durumu.
- Program sayacı.
- CPU kayıtları.
- Bellek yönetimi bilgileri.
- Zamanlama bilgileri.
- Açık dosya ve kaynak bilgileri.
Neden önemlidir?

İşletim sistemi, çalışan süreçleri takip etmek ve yönetmek için PCB bilgilerinden yararlanır.

##THREAD(İŞ PARÇACIĞI)
Thread, bir süreç içerisinde çalışabilen en küçük işlem yürütme birimidir.
Bir süreçte bir veya birden fazla thread bulunabilir.

Örneğin bir müzik uygulamasını düşün:
- Bir thread müziğin çalınmasıyla ilgilenir.
- Bir thread kullanıcı arayüzünü yönetir.
- Bir thread internetten müzik verilerini alır.
Böylece uygulamanın farklı işleri eş zamanlı veya dönüşümlü olarak yürütülebilir.

##PROCESS VE THREAD ARASINDAKİ FARKLAR

ÖZELLİK                               PROCESS                                                                THREAD
Tanım	                        Çalışan program örneği	                                          Süreç içindeki yürütme birimi
Bellek	                      Genellikle kendine ait adres alanı	                                Sürecin belleğini diğer threadlerle paylaşır
Kaynak kullanımı	          Daha fazla yönetim maliyeti olabilir	                              Genellikle daha hafiftir
İletişim	                  Süreçler arası iletişim gerekir	                                Paylaşılan bellek üzerinden iletişim kurabilir
Hata etkisi	                  Genellikle diğer süreçlerden yalıtılmıştır	                      Aynı süreçteki diğer threadleri etkileyebilir


Önemli: Thread'ler aynı süreç içerisindeki kod, veri ve kaynakları paylaşabilir; ancak her thread'in kendi stack (yığın) alanı ve işlemci kayıtları gibi kendisine ait yürütme bilgileri vardır.


##MULTİTHREADİNG(ÇOKLU İŞ PARÇACIĞI)
Bir programın birden fazla thread kullanarak farklı görevleri yürütebilmesidir.

Örneğin:
- Bir indirme programında dosyanın indirilmesi.
- İndirme hızının ekranda gösterilmesi.
- Kullanıcının yeni indirme başlatabilmesi.
Bu işlemlerin birbirinden bağımsız yürütülmesi kullanıcı deneyimini iyileştirebilir.

Yazılımcı neden bilmelidir?

Çünkü multithreading kullanırken:
- Veri çakışmaları yaşanabilir.
- İşlemler birbirini bekleyebilir.
- Senkronizasyon problemleri oluşabilir.
- Performans sorunları ortaya çıkabilir.




##MEMORY MANAGEMENT(BELLEK YÖNETİMİ)
Bellek yönetimi, işletim sisteminin RAM ve diğer bellek kaynaklarını düzenlemesidir.
Bir program çalıştığında işlemci komutları yürütürken ihtiyaç duyduğu verileri bellekten kullanır.
İşletim sistemi bu kaynakların süreçler arasında düzenli ve güvenli biçimde paylaşılmasını sağlar.

##BELLEK TÜRLERİ
BELLEK	                                        GÖREVİ                                                                  ÖZELLİĞİ
Register (Yazmaç)	                        CPU'nun anlık verilerini tutar.	                                         Çok hızlı ve küçük
Cache (Önbellek)	                        Sık kullanılan verilere hızlı erişim sağlar.	                            Çok hızlı
RAM	                                        Çalışan programların verilerini tutar.	                                      Geçici
ROM	                                        Kalıcı sistem yazılımlarını saklayabilir.	                                   Kalıcı
SSD/HDD                                    	Dosyaları ve programları saklar.	                                     Kalıcı depolama

Burada özellikle RAM ile SSD arasındaki farkı öğrenilmeli.

RAM: Bilgisayar çalışırken programların kullandığı geçici bellektir. Elektrik kesildiğinde içindeki veriler normal koşullarda korunmaz.

SSD/HDD: Dosyaların, programların ve işletim sisteminin kalıcı olarak saklandığı depolama birimleridir.

Örneğin bilgisayarına bir oyun indirdiğinde oyun SSD'ye kaydedilir. Oyunu açtığında çalışması için gerekli veriler RAM'e yüklenir.

##VİRTUAL MEMORY(SANAL BELLEK)
Sanal bellek, her sürecin kendisine ait geniş ve düzenli bir bellek adres alanı varmış gibi çalışmasını sağlayan bellek yönetimi yaklaşımıdır.

İşletim sistemi ve donanım bellek yönetimi mekanizmaları sayesinde programların fiziksel belleğe erişimi düzenlenir.

Sanal bellek, fiziksel RAM'in kapasitesini aşan bellek taleplerinin yönetilmesine de yardımcı olur.

Örneğin:
- Bilgisayarında RAM 8 GB olsun.
- Birden fazla büyük uygulama aç.
- RAM dolmaya yaklaşsın.
- İşletim sistemi bazı bellek sayfalarını depolama alanına aktarabilir.
Windows'ta bu mekanizmayla ilişkili depolama alanına Page File denir.

Linux'ta ise Swap alanı kullanılabilir.

Önemli: Sanal bellek, RAM ile aynı hızda değildir. Depolama birimine başvurmak performansı düşürebilir.


##PAGİNG(SAYFALAMA)
Paging, sanal belleğin sabit boyutlu sayfalara (Page), fiziksel belleğin ise sabit boyutlu çerçevelere (Frame) ayrılması yöntemidir.

Bu sistemde:
- Page: Sanal bellek parçasıdır.
- Frame: Fiziksel RAM'deki bellek parçasıdır.
- Page Table: Sanal sayfaların fiziksel bellekle eşleştirilmesini sağlayan tablodur.
Örneğin bir programın bellek alanı dört sayfaya ayrılmış olabilir. Bu sayfaların RAM'de yan yana bulunması gerekmez.

Bu yöntem bellek kullanımını daha esnek hâle getirir.

##SEGMENTATİON(BÖLÜMLEME)
Belleğin programın mantıksal bölümlerine ayrılmasıdır.

Örneğin:
- Kod bölümü.
- Veri bölümü.
- Stack bölümü.
Paging sabit boyutlu sayfalar kullanırken segmentation mantıksal ve değişken boyutlu bölümler kullanır.

Modern işletim sistemlerinde sayfalama çok yaygın olarak kullanılır.

##STACK VE HEAP NEDİR?
STACK(YIĞIN):
Fonksiyon çağrıları, yerel değişkenler ve fonksiyonların yürütülmesiyle ilgili bazı bilgilerin tutulduğu bellek alanıdır.

HEAP(ÖBEK):
Program çalışırken dinamik bellek ayırmak için kullanılan bellek alanıdır.

##MEMORY LEAK(BELLEK SIZINTISI)
Programın ihtiyaç duymadığı bellek alanlarını serbest bırakmaması sonucu belleğin gereksiz şekilde kullanılmaya devam etmesidir.

Örneğin bir program sürekli bellek ayırıyor ancak artık ihtiyaç duymadığı alanları bırakmıyorsa zamanla bellek tüketimi artabilir.

Sonuçları:
- Programın yavaşlaması.
- RAM kullanımının artması.
- Uygulamanın çökmesi.
- Sistem performansının düşmesi.

##GARBAGE COLLECTİON (ÇÖP TOPLAMA)
Artık program tarafından kullanılmayan bazı nesnelerin belleğinin otomatik olarak geri kazanılması işlemidir.

Örneğin C# dilinde .NET Garbage Collector, erişilemeyen nesnelerin kullandığı belleği uygun zamanda geri kazanabilir.

Ancak Garbage Collector kullanılması bellek sızıntısı yaşanmayacağı anlamına gelmez. Çünkü kullanılmayan nesnelere hâlâ referans tutuluyorsa bellek geri kazanılamayabilir.

##CPU SCHEDULİNG(İŞLEMCİ ZAMANLAMA)
CPU Scheduling, işletim sisteminin çalışmaya hazır süreçler arasından hangisinin işlemciyi ne zaman kullanacağını belirlemesidir.

Bir bilgisayarda aynı anda birçok program çalışıyor gibi görünür. Ancak işlemci kaynakları sınırlıdır.

İşletim sistemi bu kaynakları belirli algoritmalar doğrultusunda süreçlere dağıtır.


##CPU SCHEDULER NEDİR?
CPU Scheduler, hazır durumdaki süreçler arasından işlemciye atanacak süreci seçen işletim sistemi bileşenidir.

Örneğin:
- Chrome açık.
- Spotify açık.
- Visual Studio açık.
- Bir oyun çalışıyor.
İşletim sistemi bunların işlemciyi kullanmasını düzenler.

##CPU SCHEDULİNG ALGORİTMALARI

1.FCFS(FİRST COME FİRST SERVED):
lk gelen süreç, ilk çalıştırılır.

Örneğin:
- P1: 5 ms
- P2: 3 ms
- P3: 2 ms
Çalışma sırası P1 → P2 → P3 olur.

Avantajı: Basit ve uygulanması kolaydır.
Dezavantajı: Uzun süren süreçler kısa süreçleri bekletebilir.


2.SJF(SHORTEST JOB FİRST):
Çalışma süresi en kısa olan süreç önce seçilir.

Örneğin:
- P1: 5 ms
- P2: 3 ms
- P3: 2 ms
Çalışma sırası P3 → P2 → P1 olur.

Avantajı: Uygun koşullarda ortalama bekleme süresini azaltabilir.
Dezavantajı: Süreçlerin çalışma sürelerini önceden bilmek zordur.


3.PRİORİTY SCHEDULİNG(ÖNCELİK ZAMANLAMA):
Süreçler öncelik değerlerine göre çalıştırılır.

Örneğin acil bir sistem işlemi, düşük öncelikli bir işten önce çalıştırılabilir.

Avantajı: Önemli süreçlere öncelik verir.
Dezavantajı: Düşük öncelikli süreçler uzun süre bekleyebilir. Buna Starvation denir.


4.ROUND ROBİN(DÖNGÜSEL ZAMANLAMA):
Her sürece belirli bir zaman dilimi (Time Quantum) verilir.

Örneğin her sürece 4 ms işlemci süresi verildiğini düşünelim.
Süre tamamlandığında işlem bitmemişse süreç hazır kuyruğuna geri alınır ve sıradaki sürece geçilir.

Avantajı: Süreçlere sırayla işlemci zamanı sağlar.
Dezavantajı: Zaman diliminin yanlış belirlenmesi performansı olumsuz etkileyebilir.


##PREEMPTİVE VE NON-PREEMPTİVE SCHEDULİNG

##PREEMPTİVE(KESİLEBİLİR ZAMANLAMA):
şletim sistemi, çalışan bir sürecin işlemci kullanımını keserek başka bir süreci çalıştırabilir.

##NON-PREEMPTİVE(KESİLEMEYEN ZAMANLAMA):
Süreç işlemciyi aldıktan sonra bitene veya bekleme durumuna geçene kadar işlemciyi kullanmaya devam eder.

PREEMPTİVE                                            NON-PREEMPTİVE
Süreç kesilebilir.	                           Süreç normal şartlarda kendiliğinden bırakana kadar çalışır.
Tepki süresi daha iyi olabilir.               	Daha basit yönetim sağlayabilir.
Context Switch daha sık olabilir.	             Context Switch daha az olabilir.

##CONTEXT SWİTCH(BAĞLAM DEĞİŞTİRME)
Context Switch, işlemcinin bir süreçten başka bir sürece geçerken mevcut sürecin durum bilgilerini kaydetmesi ve diğer sürecin durum bilgilerini yüklemesidir.

Örneğin:
1. Chrome işlemciyi kullanıyor.
2. İşletim sistemi Chrome'un mevcut durumunu kaydediyor.
3. Visual Studio'nun durumunu yüklüyor.
4. İşlemci Visual Studio'nun komutlarını yürütmeye başlıyor.
Bu geçişe Context Switch denir.

Önemli bir nokta: Context Switch gerekli bir işlemdir ancak belirli bir maliyeti vardır. Çok sık gerçekleşmesi performansı olumsuz etkileyebilir.

##CONCURRENCY VE PARALLELİSM

##CONCURRENCY(EŞ ZAMANLILIK):
Birden fazla görevin belirli bir zaman aralığında ilerlemesidir.

##PARALLELİSM(PARELLİLİK):
Birden fazla görevin gerçekten aynı anda, farklı işlemci çekirdeklerinde yürütülmesidir.

Örnek:
- Tek çekirdekli işlemci, iki süreç arasında hızlıca geçiş yaparak eş zamanlılık sağlayabilir.
- Çok çekirdekli işlemci, iki süreci farklı çekirdeklerde gerçekten paralel yürütebilir.

##SYNCHRONİZATİON(SENKRONİZASYON)
Birden fazla süreç veya thread aynı veriye eriştiğinde işlemlerin kontrollü biçimde yürütülmesi gerekir. Buna senkronizasyon denir.

##RACE CONDİTİON(YARIŞ DURUMU):
Birden fazla thread'in ortak bir veriyi kontrolsüz şekilde değiştirmesi sonucunda beklenmeyen sonuçların ortaya çıkmasıdır.

Örneğin banka hesabında 1.000 TL olduğunu düşün.

İki işlem aynı anda gerçekleşiyor:
- Birinci işlem 500 TL çekiyor.
- İkinci işlem 300 TL çekiyor.
İki işlem de başlangıçtaki 1.000 TL değerini okursa güncelleme sırasında yanlış sonuç oluşabilir.

Bu problem Race Condition olarak adlandırılır.

##CRİTİCAL SECTİON(KRİTİK BÖLGE):

Birden fazla thread'in ortak veriye eriştiği ve dikkatli yönetilmesi gereken kod bölümüdür.
bakiye = bakiye - 500;
Bu işlem ortak bir banka hesabı üzerinde yapılıyorsa eş zamanlı erişim kontrol edilmelidir.

##MUTEX VE SEMAPHORE:

MUTEX(MUTUAL EXCLUSİON):
Bir kaynağa aynı anda yalnızca bir thread'in erişmesini sağlayan kilitleme mekanizmasıdır.

SEMAPHORE:
Bir kaynağa aynı anda kaç thread'in erişebileceğini sınırlamak için kullanılan senkronizasyon mekanizmasıdır.

MUTEX                                                         SEMAPHORE
Genellikle tek erişim izni verir.	                    Birden fazla erişim izni verebilir.
Kilit mantığıyla çalışır.	                            Sayaç mantığıyla çalışır.
Ortak veriyi korumada kullanılır.	                    Sınırlı sayıda kaynağı yönetebilir.

##DEADLOCK(KİLİTLENME)
Deadlock, iki veya daha fazla sürecin birbirinin sahip olduğu kaynakları beklemesi nedeniyle hiçbirinin ilerleyemediği durumdur.

Örneğin:
- P1 süreci A kaynağını kullanıyor ve B kaynağını bekliyor.
- P2 süreci B kaynağını kullanıyor ve A kaynağını bekliyor.
İki süreç de diğerinin kaynağı bırakmasını beklediği için ilerleyemez.


DEADLOCK OLMA KOŞULLARI:
Deadlock oluşması için dört koşulun birlikte bulunması gerekir:
1. Mutual Exclusion: Bir kaynak aynı anda yalnızca bir süreç tarafından kullanılabilir.
2. Hold and Wait: Süreç elindeki kaynağı bırakmadan başka kaynak bekler.
3. No Preemption: Kaynak zorla süreçten alınamaz.
4. Circular Wait: Süreçler birbirlerini döngüsel olarak bekler.

Deadlock Nasıl Önlenir?
- Kaynakların kullanım sırası düzenlenebilir.
- Gereksiz kilit kullanımından kaçınılabilir.
- Kaynaklar kontrollü biçimde dağıtılabilir.
- Kilitlerin belirli sürelerde serbest bırakılması sağlanabilir.
- Deadlock tespiti ve kurtarma mekanizmaları kullanılabilir.

##FİLE SYSTEM(DOSYA SİSTEMİ)
Dosya sistemi, verilerin depolama aygıtlarında nasıl düzenleneceğini, saklanacağını ve erişileceğini belirleyen yapıdır.

Örneğin bilgisayarında:
- Belgeler
- Resimler
- Videolar
- Program dosyaları
gibi klasörler bulunur.

Bunların düzenlenmesi ve erişilmesi dosya sistemi aracılığıyla gerçekleştirilir.

##DOSYA SİSTEMİ TÜRLERİ
DOSYA SİSTEMİ	                            KULLANIM ALANLARI
NTFS	                                Windows sistemleri
FAT32	                                USB bellekler ve çeşitli cihazlar
exFAT	                                Harici depolama aygıtları
ext4	                                Linux sistemleri
APFS	                                Apple cihazları


##DEVİCE MANGEMENT VE I/O MANAGEMENT
İşletim sistemi yalnızca programları değil, bilgisayara bağlı donanım aygıtlarını da yönetir.

I/O, Input/Output yani Giriş/Çıkış anlamına gelir.

Input (Giriş):
- Klavye.
- Fare.
- Mikrofon.
- Kamera.


Output (Çıkış):
- Ekran.
- Yazıcı.
- Hoparlör.

##DEVİCE DRİVER(AYGIT SÜRÜCÜSÜ):
Donanım aygıtlarının işletim sistemiyle iletişim kurmasını sağlayan yazılımdır.

Örneğin ekran kartı sürücüsü, işletim sisteminin ekran kartıyla doğru şekilde iletişim kurmasına yardımcı olur.

Sürücü olmadan veya uygun sürücü bulunmadığında bazı donanımlar doğru çalışmayabilir

##INTERRUPT(KESME):
İşlemcinin devam eden işleyişine dikkat etmesini gerektiren olayların bildirilmesidir.

Örneğin klavyede bir tuşa bastığında donanım kesmesi oluşabilir. İşletim sistemi bu olayı işler ve ilgili girdiyi uygun programa iletir.

##BUFFERİNG VE CACHİNG:
- Buffering: Verilerin aktarım sırasında geçici olarak tutulmasıdır.
- Caching: Sık kullanılan verilerin daha hızlı erişilebilecek bir yerde saklanmasıdır.
İkisi de performansı artırabilir ancak amaçları farklıdır.

##İŞLETİM SİSTEMİ GÜVENLİĞİ
KAVRAM	                                           AÇIKLAMA
Authentication	                               Kullanıcının kimliğini doğrulama
Authorization	                               Kullanıcının yetkilerini belirleme
Access Control	                               Kaynaklara erişimi kontrol etme
Encryption	                                   Verileri şifreleme
Firewall	                                   Ağ trafiğini belirli kurallara göre filtreleme
Privilege	                                   Kullanıcının veya sürecin yetki seviyesi
Isolation	                                   Süreçleri birbirinden yalıtma

Authentication ve Authorization farkı:
- Authentication: Sen kimsin?
- Authorization: Neleri yapmaya yetkilisin?
Örneğin bir hastane otomasyonunda doktor sisteme giriş yapabilir. Ancak bu, hastanedeki bütün yönetim işlemlerini yapabileceği anlamına gelmez.