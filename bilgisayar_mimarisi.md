#Bilgisayar Bilimleri Kavramları

##COMPUTER ARCHİTECTURE
Bir bilgisayar sisteminin işlevselliğini, mantıksal yapısını, donanım bileşenlerini ve bu bileşenlerin yazılımla nasıl etkileşime gireceğini belirleyen kurallar, tasarım ve organizasyon bütünüdür.

##DİSTRİBUTED SYSTEM
Fiziksel olarak farklı konumlarda bulunan ve birbirine bir ağ (network) üzerinden bağlı olan birden fazla bağımsız bilgisayarın, kullanıcıya tek bir bütünleşik sistem gibi görünerek ortak bir amacı gerçekleştirmesini sağlayan bir bilgi işlem mimarisidir.

##CONCURRENCY
Bir programın veya sistemin birden fazla görevi aynı zaman diliminde yönetebilmesi ve ilerletebilmesi yeteneğidir.

##INPUT(GİRDİ)
Bir bilgisayar sistemine işlenmesi veya kaydedilmesi için dışarıdan gönderilen her türlü veri, sinyal veya komuttur.

##OUTPUT(ÇIKTI)
İşlenen verilerin ekran,yazıcı veya hoparlör gibi birimlerele kullanıcıya sunulmasıdır.

##CPU-Central Processing Unit
Bilgisayarların ve akıllı cihazların "beyni" olarak görev yapan, yazılım komutlarını işleyen ve temel matematiksel,mantıksal ile kontrol işlemlerini gerçekleştiren ana donanım birimidir.
Hızı, bilgisayarın genel performansını doğrudan etkiler

##GPU-Graphics Processing Unit
Grafik işlemlerini ve çok sayıda benzer hesaplamanın paralel yürütülmesini hızlandırmak için tasarlanmış işlem birimidir.
paralel işlem yapar,görüntü işler.

##ANAKART
Bilgisayarın tüm donanım bileşenlerini birbirine bağlayan, aralarındaki veri iletişimini sağlayan ve güç dağıtımını yöneten temel devre kartıdır.

##DİSK(DEPOLAMA)
Kalıcı veri depolamak için kullanılır.
HDD ve SSD olmak üzere iki ana türü vardır.

##RAM(BELLEK)
Bilgisayarların o anda çalıştırdığı programların ve ihtiyaç duyduğu verilerin tutulduğu,hızlı erişilebilen geçici bellektir.
Bilgisayar kapatıldığında RAM'daki veriler silinir.

##ROM(SALT OKUNUR BELLEK)
Cihaz kapatıldığında veya elektrik kesildiğinde içindeki veriler silinmez.
Cihazın açılması ve donanımların düzgün çalışması için gereken temel başlangıç komutlarını barındırır.

##SSD(KATI HAL SÜRÜCÜSÜ)
Verileri depolamak için hareketli mekanik parçalar yerşne flash bellek kullanan depolama aygıtıdır.
Verilere çok hızlı erişim sağlar.Bilgisayarların daha hızlı başlamasına,programların anında açılmasına ve dosya kopyalama işlemlerinin çok daha kısa sürede sürmesini sağlar.

##HDD(SABİT DİSK)
Bilgisayarlardaki işletim sistemini, programları, fotoğrafları, videoları ve tüm kişisel dosyaları kalıcı olarak depolayan elektromekanik bir donanım birimidir.

##İŞLEMCİ
Bilgisayarın "beyni" olarak kabul edilen; gelen tüm verileri işleyen, hesaplamaları yapan ve komutları yürüten temel elektronik çiptir.

##BİT
Bir bilgisayarın işleyebileceği ve saklayabileceği en küçük veri birimidir.
Sadece iki değer alabilir:0 veya 1

##BYTE
Genellikle 8 adet bitin bir araya gelmesiyle oluşan temel bellek birimidir.

##BİNARY - İKİLİ SAYI SİSTEMİ
Yalnızca 0 ve 1 rakamlarının kullanıldığı sayı sistemidir.

##MAKİNE DİLİ
Bir bilgisayarın işlemcisinin aracıya gerek duymadan doğrudan yürütebildiği,yalnızca 0 ve 1'lerden oluşan en alt düzey programlama dilidir.
Makine dili bir insan tarafından rahatça okunamaz.

##ASSEMBLY
Bilgisayarın işlemcisine ve donanımına doğrudan komutlar vererek en alt düzeyde program yazılmasını sağlar.
Kodlar en hızlı ve en yalın haliyle çalışır.

##İŞLETİM SİSTEMİ(OS)
Bilgisayarın donanım kaynaklarını yöneten ve uygulamalrın çalışmasını sağlayan temel sistem yazılımıdır.
Microsoft Windows,macOS,GNU/Linux gibi işletim sistemleri vardır.

##ÇEKİRDEK(KERNEL)
Bilgisayarın donanımı ile üzerinde çalışan yazılım uygulamaları ve işletim sistemi arasında köprü görevi gören merkezi yazılım bileşenidir.
Cihazın tüm kaynaklarını(işlemci,bellek,depolama ve çevre birimleri) doğrudan kontrol eder.

##BELLEK(MEMORY)
İşlemcinin anlık olarak işlem yapması gereken verileri ve programaları hızlıca okuyup yazabildiği elektornik depolama birimidir.

##ÖNBELLEK(CACHE)
Sık veya yakın zamanda ihtiyaç duyulabilecek verilerin daha hızlı erişilebilen bir yerde tutulmasını sağlayan mekanizmadır.
Veriye tekrar ulaşma maliyetini azaltabilir ve performansı arttırabilir.


##VERİABLE(DEĞİŞKEN)
Bir programın çalışırken verileri saklamak, çağırmak ve üzerinde değişiklik yapmak için bilgisayar belleğinde ayırdığı isimlendirilmiş bir depolama alanıdır.
Değişken içeriği güncellenebilir veya yenisiyle değiştirilebilir.

##DATA TYPE - VERİ TİPİ
Bir değişkenin veya bilginin hangi türden olduğunu ve bilgisayar belleğinde nasıl saklanıp yorumlanacağını belirten sınıflandırmadır
int,float,char,string,bool olabilir.

##DERLEYİCİ(COMPİLER)
Bir programlama diliyle yazılmış olan insan okunabilir kodui bilgisayar makine koduna dönüştüren özel bir bilgisayar programıdır.

##YORUMLAYICI(INTERPRETER)
Bir programlama dilinde yazılmış kaynak kodu önceden bir makine veya çalıştırılabilir dosya haline derlemeden önce,satır satır okuyup anlık olarak çalışan ve uygulayan bir bilgisayar yazılımıdr.

#SYNTAX(SÖZDİZİMİ)
Bir programlama dilinin kelimelerinin, operatörlerinin ve komutlarının bilgisyar tarfından anlaşılması için nasıl yazılması gerektiğini belirleyen kurallar bütünüdür.
Kodda kurallara aykırı bir hata yapıldığında kod çalışmaz ve Syntax Error hatası verir.


##KAYNAK KOD(SOURCE CODE)
Programcının bir programalama diliyle yazdığı, insanlar tarafından okunabilir kod.

##KÜTÜPHANE
Programlarda tekrar kullanabilecek hazır fonksiyonları,sınıfları veya başka bileşenleri içeren yazılım koleksiyonudur.

##FRAMEWORK
Programlama yazılımcıların sıfırdan her şeyi yazmak yerine hazır kod yapılarını kullanarak hızlı ve düzenli uygulama geliştirmesini sağlayan bir altyapıdır.

##API
Farklı bilgisayar programlarının, yazılımların veya sistemlerin birbirleriyle iletişim kurmasını ve veri alışverişi yapmasını sağlayan bir kurallar ve protokoller bütünüdür.
Yalnızca internet servisleri için kullanılmaz; kütüphanelerin ve işletim sistemlerinin de API'leri vardır.

##OOP(NESNE YÖNELİMLİ PROGRAMLAMA)
Yazılım tasarımını fonksiyonlar veya karmaşık mantık adımları yerine gerçek dünyadaki nesneler ve veriler etrafında düzenleyen bir programlama yaklaşımıdır.

##ARRAY-DİZİ
Aynı türdeki birden fazla veriyi bellekte ardışık (yan yana) bir blok halinde saklayan temel bir veri yapısıdır.

##LİNKED LİST-BAĞLI LİSTE
Verilerin bellekte artarda (doğrusal) ama fiziksel olarak dağınık şekilde saklanmasına olanak tanıyan temel bir veri yapısıdır.

##STACK-YIĞIN
Verilerin LIFO (Last In, First Out - Son Giren İlk Çıkar) prensibiyle saklandığı temel bir veri yapısıdır.

##QUEUE-KUYRUK
Verilerin FIFO (First-In, First-Out / İlk Giren, İlk Çıkar) prensibine göre sıralandığı doğrusal bir veri yapısıdır.

##HASH TABLE
Verileri anahtar-değer (İngilizce: key-value) çiftleri halinde saklayan bir veri yapısıdır.
Bir hash fonksiyonu kullanır
Çakışmaların yönetilmesi gerekir.

##TREE-AĞAÇ
Verileri kök ve alt düğümler arasındaki hiyerarşik bağlantılarla temsil eden veri yapısıdır.

##GRAPH-ÇİZGE
Düğümlerin ve bu düğümler arasındaki bağlantılardan oluşan yapıdır.

##SORTİNG-SIRALAMA
Bir liste veya veri kümesindeki öğelerin sayısal veya alfabetik (sözlükbilimsel) olarak belirli bir mantıksal düzene (artan veya azalan) sokulması işlemidir.

##BİG O NOTİON
Bilgisayar bilimlerinde bir algoritmanın zaman karmaşıklığını (time complexity) ve alan/bellek karmaşıklığını (space complexity) ölçmek ve sınıflandırmak için kullanılan matematiksel bir gösterimdir.

##DATABASE
Bilgisayar sistemlerinde bilgilerin düzenli, güvenli ve kolayca erişilebilir bir şekilde saklandığı dijital bir veri koleksiyonudur

##DBMS
Veri tabanlarının oluşturulmasını,sorgulanmasını,güncellenmesini ve yönetilmesini sağlayan yazılımdır.

##SQL
İlişkisel veri tabanlarında verileri depolamak,sorgulamak,yönetmek,güncellemek ve analiz etmek  için kullanılan dildir.

##NoSQL
Klasik satır ve sütunlardan oluşan ilişkisel (SQL) veritabanı modellerinin aksine, esnek şemalar ve yatay ölçeklenebilirlik sunan bir veritabanı yönetim sistemidir.
Her NoSQL sistem iaynı şekilde çalışmaz.

##PRİMARY KEY
İlişkisel veritabanı tablolarındaki her bir satırı veya kaydı benzersiz şekilde tanımlayan sütun veya sütun kombinasyonudur.
Milyonlarca satırlık bir tabloda, aynı adı taşıyan iki müşteriyi veya ürünü birbirinden kesin olarak ayırmayı sağlar.


#FOREİGN KEY 
Bir tablodaki değerin başka bir tablodaki anhtarla ilişkili olmasını sağlayan kısıttır.

##INDEX 
Veri tabanındaki belirli kayıtlara daha hızlı ulaşmayı sağlayabilen yardımcı veri yapısıdır.


##IP 
İnternete veya bir bilgisayar ağına bağlanan her cihaza (bilgisayar, telefon, modem vb.) atanan benzersiz bir sayısal kimlik numarasıdır. 

##DNS
Alan adlarını IP adresleriyle ve diğer ilgili kayıtlarla eşleştirmeye yardımcı olan sistemlerdir.

##HTTP
Web işlemcileriyle sunucular arasında kaynakların ve verilerin aktarılması için kullanılan işletim protokolüdür.
Tek başına şifrelem sağlamaz

##HTTPS
HTTP işletiminin TLS kullanılarak korunmuş biçimidir.

##TCP
İki uç arasında bağlantı kurarak verilerin güvenilir ve sıralı biçimde aktarılmasını sağlayan taşıma katmanı protokolüdür.
TCP, kaybolan verilerin yeniden iletilmesi gibi mekanizmalar içerir.

##UDP
Verileri datagramlar halinde gönderen,bağlantı kurma ve teslim garantisi gibi TCP'nin sağladığı özellikleri zorunlu olarak sunmayan taşıma katmanı protokolüdür.

##URL
Bir kaynağın nerede bulunduğunu ve ona nasıl erişileceğini belirten adrestir.

##DOMAİN-ALAN ADI
İnternette bir hizmeti veya web sitesini tanımlamak için kullanılan,insanlar tarafından okunabilir adır.

##HOSTİNG-BARINDIRMA
Bir web sitesinin veya uygulamanın çalışması için gereken dosya ve hizmetlerin bir sunucu ya da barındırma ortamında tutulmasıdır.

#CLİENT-İSTEMCİ
Bir sunucunun veri veya hizmmet talep eden program ya da cihazdır.

##SERVER-SUNUCU
Bir ağ üzerindeki diğer bilgisayarlara, cihazlara veya kullanıcılara (istemcilere) veri, dosya, uygulama ve hizmet sağlayan yüksek performanslı bir bilgisayar sistemidir.

##REST
Bilgisayar sistemlerinin ve web servislerinin internet üzerinden birbiriyle kurduğu iletişimi düzenleyen bir mimari stildir.

##JSON
Sistemler ve programlama dilleri arasında veri alışverişi yapmak için kullanılan, hafif, metin tabanlı ve insan ile makine tarafından kolayca okunabilen bir veri formatıdır.

##COOKİE
Web tarayıcısında bir siteyle ilişkilendirilerek saklanan küçük veri parçasıdır.
Güvenli biçimde yapılandırılmalı ve gerektiğinde gizlilik kurallarına uygun yönetilmelidir.

##SDLC
Yüksek kaliteli yazılımları en verimli şekilde planlamak, geliştirmek, test etmek ve dağıtmak için izlenen yapılandırılmış bir süreçtir.

##CLASS
Nesne yönelimli programlama yaklaşımında nesneler  üretmek için kullanılan bir şablon, kalıp veya plandır.

##OBJECT
Verileri (özellikleri) ve bu veriler üzerinde işlem yapan işlevleri (davranışları) tek bir yapı içinde barındıran anlamsal bir varlıktır.

##INHERİTANCE
Bir sınıfın (class), başka bir sınıftaki özellik ve davranışları devralmasını sağlayan temel bir mekanizmadır.

##ABSTRACTİON
Karmaşık sistemleri ve gereksiz detayları gizleyerek sadece önemli ve gerekli kısımları (arayüzü) ön plana çıkarma prensibidir.

##REFACTORİNG
Bir bilgisayar programının dıştaki çalışma şeklini veya kullanıcıya sunduğu işlevselliği değiştirmeden, kaynak kodunun iç yapısını daha temiz, okunabilir ve sürdürülebilir hale getirme sürecidir.

##DATASET
Bilgisayar bilimlerinde belirli bir amaç doğrultusunda bir araya getirilmiş, analiz, işleme ve depolama için düzenlenmiş veri koleksiyonudur.

