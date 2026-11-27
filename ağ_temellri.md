##AĞ TEMELLERİ
Bilgisayar Ağı Nedir?
Bilgisayar ağı (Computer Network), iki veya daha fazla bilgisayarın ya da dijital cihazın birbirleriyle iletişim kurmasını ve veri paylaşmasını sağlayan sistemdir.

Bir ağ sayesinde cihazlar:
- Dosya paylaşabilir.
- Yazıcı gibi ortak donanımları kullanabilir.
- İnternet bağlantısını paylaşabilir.
- Birbirlerine mesaj ve veri gönderebilir.
- Uzak sunucularda bulunan uygulamalara erişebilir.


Ağların temel amaçları:
1. İletişim: Cihazların birbirleriyle veri alışverişi yapması.
2. Kaynak paylaşımı: Yazıcı, dosya ve internet gibi kaynakların ortak kullanılması.
3. Bilgi paylaşımı: Verilerin farklı cihazlara aktarılması.
4. Merkezi yönetim: Ağdaki kullanıcıların ve cihazların yönetilmesi.
5. Güvenlik: Verilere erişimin kontrol edilmesi.
6. Uzaktan erişim: Farklı konumlardaki sistemlere ulaşılması.


##Bilgisayar Ağlarının Türleri
1-LAN (Local Area Network) – Yerel Alan Ağı:
Ev, okul, ofis veya laboratuvar gibi sınırlı bir alandaki cihazları birbirine bağlar. Genellikle yüksek hızda veri aktarımı sağlar.

2-MAN (Metropolitan Area Network) – Metropol Alan Ağı:
Bir şehir veya büyük yerleşim alanı içerisindeki farklı yerel ağları birbirine bağlar.

3-PAN (Personal Area Network) – Kişisel Alan Ağı:
Bir kişinin çevresindeki kişisel cihazların kısa mesafede bağlantı kurmasını sağlar.


##Ağ Topolojileri
Ağ topolojisi, ağdaki cihazların fiziksel veya mantıksal olarak nasıl bağlandığını gösteren yapıdır.

1-Yıldız Topolojisi (Star Topology):
Bütün cihazlar merkezi bir switch veya hub üzerinden bağlanır. Yönetimi kolaydır. Merkezi cihaz arızalanırsa ağın tamamı etkilenebilir.

2-Halka Topolojisi (Ring Topology):
Cihazlar halka şeklinde birbirine bağlanır. Veri belirli bir düzen içerisinde dolaşır.
Bütün cihazlar ortak bir ana kabloya bağlanır. Ana kabloda oluşan arıza ağı etkileyebilir.


3-Örgü Topolojisi (Mesh Topology):
Cihazlar birden fazla bağlantı yoluna sahip olabilir. Yedeklilik ve dayanıklılık 
sağlar ancak kurulumu maliyetli ve karmaşıktır.

4-Ağaç Topolojisi (Tree Topology):
Birden fazla yıldız topolojisinin hiyerarşik olarak birleştirilmesiyle oluşturulur. Büyük kurumlarda kullanılabilir.

##Ağ Donanımları
Bir bilgisayar ağının çeşitli için çeşitli donanım bileşenleri kullanılır.

1-Router (Yönlendirici):
Farklı ağlar arasında veri paketlerinin hangi yoldan gönderileceğini belirler. Evlerde internet bağlantısını yerel ağa ulaştıran cihaz olarak sıkça kullanılır.
2-Switch (Ağ Anahtarı):
Aynı yerel ağdaki cihazları birbirine bağlar. Gelen veriyi genellikle hedef MAC adresine göre doğru porta iletir.
3-Modem:
İnternet servis sağlayıcısının kullandığı erişim teknolojisine uygun olarak dijital verinin iletimini sağlar. Modülasyon ve demodülasyon kavramlarıyla ilişkilidir.
4-Access Point (Erişim Noktası):
Kablosuz cihazların mevcut bir ağa Wi-Fi üzerinden bağlanmasını sağlar.
5-Network Kablosu:
Cihazlar arasında kablolu veri iletimi sağlar. Ethernet ağlarında UTP kablolar ve RJ45 bağlantıları yaygın olarak kullanılır.
6-NIC(Network Interface Card):
Ağ arayüz kartıdır. Bilgisayarın kablolu veya kablosuz ağa bağlanmasını sağlar. MAC adresiyle ilişkilidir.

##OSI Modeli
OSI (Open Systems Interconnection), bilgisayar ağlarında iletişimin nasıl gerçekleştiğini açıklamak için kullanılan yedi katmanlı referans modelidir.

Bir yazılımcının bilmesi gereken en önemli ağ konularından biridir. Çünkü ağ iletişimini katmanlara ayırarak anlamayı kolaylaştırır.


 KATMAN                ADI                                           GÖREVİ
  7	               Application	                             Uygulama hizmetleri
  6	               Presentation	                            Veri biçimlendirme, şifreleme
  5	               Session	                               Oturum yönetimi
  4	               Transport	                           Uçtan uca veri aktarımı
  3	               Network	                               IP adresleme ve yönlendirme
  2	               Data Link                           	    MAC adresi ve çerçeve iletimi
  1	               Physical	                               Fiziksel veri iletimi
  
  
 1-Physical (Fiziksel): Verilerin kablo, fiber optik veya radyo sinyalleri aracılığıyla bitler halinde aktarılmasını sağlar.
2-Data Link (Veri Bağlantısı): Aynı yerel ağda cihazlar arasında çerçeve iletimini sağlar. MAC adresleri bu katmanla ilişkilidir.
3-Network (Ağ): IP adresleri ve yönlendirme kullanılarak verilerin farklı ağlara iletilmesini sağlar.
4-Transport (Taşıma): Verilerin uygulamalar arasında aktarılmasını düzenler. TCP ve UDP bu katmandadır.
5-Session (Oturum): İletişim oturumlarının kurulması, sürdürülmesi ve sonlandırılmasıyla ilgilenir.
6-Presentation (Sunum): Verilerin uygun biçime dönüştürülmesi, şifreleme ve sıkıştırma gibi işlemlerle ilişkilidir.
7-Application (Uygulama): Uygulamaların ağ hizmetlerine eriştiği katmandır. HTTP, DNS ve SMTP gibi protokoller bu katmanda değerlendirilir.

##TCP/IP Modeli
TCP/IP, internetin ve modern bilgisayar ağlarının temelinde bulunan iletişim modelidir.

OSI modeli yedi katmandan oluşurken TCP/IP modeli genellikle dört katman üzerinden açıklanır.
 
 TCP/IP KATMANI	            İLGİLİ OSI KATMANLARI                   GÖREVİ
 Application	                      5, 6, 7                  Uygulama iletişimi
 Transport	                          4	                       Veri aktarımı
 Internet	                         3	                       IP adresleme ve yönlendirme
 Network Access                  	1, 2	                   Fiziksel ve yerel ağ iletişimi


OSI ve TCP/IP arasındaki fark nedir?
- OSI, ağ iletişimini anlamak ve açıklamak için kullanılan yedi katmanlı referans modelidir.
- TCP/IP, internet iletişiminde kullanılan protokol ailesini ve katmanlı mimariyi ifade eder.
- OSI daha ayrıntılı bir sınıflandırma sunarken TCP/IP gerçek ağ iletişimini açıklamada daha yaygın kullanılır.

##IP Adresi Nedir?
IP (Internet Protocol), ağ üzerindeki cihazların adreslenmesini ve verilerin hedeflerine ulaştırılmasını sağlayan protokoldür.
IP adresi, bir ağdaki cihazın veya ağ arayüzünün mantıksal adresidir.
Örneğin bir bilgisayar internete bağlandığında IP adresi üzerinden ağ iletişimi gerçekleştirir.

##IPv4
IPv4, 32 bitten oluşan IP adresleme sistemidir.
Örnek:
192.168.1.10
IPv4 adresleri dört bölümden oluşur ve her bölüm 0 ile 255 arasında değer alabilir.

##IPv6
IPv6, IPv4 adreslerinin yetersiz kalması nedeniyle geliştirilmiş 128 bitlik adresleme sistemidir.
Örnek:
2001:db8:85a3::8a2e:370:7334
IPv6, çok daha geniş bir adres alanı sunar.


##Public IP ve Private IP

 ÖZELLİK	                         PUBLİC IP	                         PRİVATE IP
 Kullanım	                    İnternet üzerinde	              Yerel ağ içerisinde
 Görünürlük	             İnternetten yönlendirilebilir	         Doğrudan internetten yönlendirilemez
 Örnek	                Servis sağlayıcının verdiği adres	           192.168.1.10

##Static IP ve Dynamic IP
- Static IP: Değişmeyen veya yönetici tarafından sabit olarak yapılandırılan IP adresidir.
- Dynamic IP: DHCP gibi bir mekanizma aracılığıyla otomatik olarak atanır ve zaman içerisinde değişebilir.

##ubnet Mask (Alt Ağ Maskesi)
Alt ağ maskesi, IP adresinin hangi bölümünün ağ adresini, hangi bölümünün cihaz adresini belirlediğini anlamaya yardımcı olur.
Örnek:
192.168.1.10
255.255.255.0
Bu örnekte /24 gösterimi de kullanılabilir.
Alt ağlara bölme işlemi, büyük ağların daha küçük ve yönetilebilir ağlara ayrılmasını sağlar.

##MAC Adresi Nedir?
MAC (Media Access Control) adresi, ağ arayüzünü yerel ağ iletişiminde tanımlamak için kullanılan bağlantı katmanı adresidir.
Örnek:
00:1A:2B:3C:4D:5E

IP ve MAC adresleri birbirinden farklıdır:
- IP adresi ağ iletişiminde mantıksal adresleme için kullanılır.
- MAC adresi yerel ağ bağlantısında çerçevelerin doğru ağ arayüzüne iletilmesine yardımcı olur.
Örnek: Bilgisayarın Wi-Fi ağına bağlandığında IP adresiyle ağda iletişim kurar; yerel ağda veri aktarılırken MAC adresleri de kullanılır.

##DNS Nedir?
DNS (Domain Name System), alan adlarını IP adreslerine dönüştüren sistemdir.
İnsanların web sitelerine alan adlarıyla ulaşmasını sağlar.

DNS olmasaydı kullanıcıların web sitelerine ulaşmak için IP adreslerini ezberlemesi gerekebilirdi.

Yazılımcı açısından DNS neden önemlidir?
- Web sitelerinin erişilebilir olması için gereklidir.
- Alan adlarının sunucularla eşleştirilmesini sağlar.
- DNS yanlış yapılandırıldığında siteye erişim sorunları yaşanabilir.
- Bir web uygulamasını yayına alırken DNS ayarlarının yapılması gerekebilir.

##DHCP Nedir?
DHCP (Dynamic Host Configuration Protocol), ağdaki cihazlara otomatik olarak IP adresi ve diğer ağ yapılandırma bilgilerini dağıtan protokoldür.
Bir bilgisayar Wi-Fi ağına bağlandığında IP adresini otomatik olarak alabilir.

DHCP'nin temel görevleri:
- IP adresi atamak.
- Alt ağ maskesini bildirmek.
- Varsayılan ağ geçidini bildirmek.
- DNS sunucusu bilgilerini iletmek.
DHCP sayesinde her cihaza IP adresini manuel olarak vermek gerekmez.

##Port Nedir?
Port, bir cihaz üzerinde çalışan farklı uygulama ve hizmetlerin ağ iletişiminde birbirinden ayrılmasını sağlayan numaradır.
Bir bilgisayarın tek bir IP adresi olabilir ancak aynı anda birçok uygulama ağ üzerinden iletişim kurabilir. Port numaraları bu iletişimi düzenler.
Port numaraları 0 ile 65535 arasında değişir.


Sık kullanılan port numaraları:

 PORT  PROTOKOL/HİZMET	                        KULLANIM
 20, 21	FTP	                                    Dosya aktarımı
 22	SSH	                                        Güvenli uzaktan erişim
 25	SMTP	                                    E-posta gönderimi
 53	DNS	                                        Alan adı çözümleme
 80	HTTP	                                    Web iletişimi
 110	POP3	                                    E-posta alma
 143	IMAP	                                    E-posta yönetimi
 443	HTTPS	                                    Güvenli web iletişimi
 3306 MySQL                                 	    Veritabanı bağlantısı
 5432 PostgreSQL	                                Veritabanı bağlantısı

##Ağ Protokolleri
Protokol, ağ üzerinde iletişim kuran cihazların uyması gereken kurallar bütünüdür.
Cihazların birbirlerini anlayabilmesi için ortak iletişim kurallarına ihtiyacı vardır.
Bir yazılımcının bilmesi gereken temel protokoller şunlardır:

##TCP (Transmission Control Protocol)
TCP, bağlantı odaklı ve güvenilir veri aktarımı sağlayan taşıma katmanı protokolüdür.

Özellikleri:
- Veri aktarımından önce bağlantı kurar.
- Verilerin sıralı iletilmesini sağlar.
- Kayıp verilerin yeniden gönderilmesini destekler.
- Hata kontrolü ve akış kontrolü mekanizmaları bulunur.
Örnek: Web sitelerinin HTTPS üzerinden iletişiminde TCP yaygın olarak kullanılır.

##UDP (User Datagram Protocol)
UDP, bağlantı kurma zorunluluğu olmadan veri gönderilmesini sağlayan taşıma katmanı protokolüdür.

Özellikleri:
- Daha düşük protokol yüküne sahiptir.
- TCP gibi teslim ve sıralama garantisi sunmaz.
- Gecikmenin önemli olduğu uygulamalarda kullanılabilir.
Örnek: Gerçek zamanlı ses ve görüntü iletişimi, çevrim içi oyunlar ve DNS sorgularının önemli bir kısmı.

     TCP                   	                            UDP
Bağlantı odaklı                        	          Bağlantısız
Güvenilir ve sıralı aktarım                 	  Teslim ve sıralama garantisi yok
Daha fazla kontrol mekanizması                    Daha az protokol yükü
Dosya aktarımı, web iletişimi	                  Canlı ses, video, oyun

##HTTP (Hypertext Transfer Protocol)
HTTP, web tarayıcısı ile web sunucusu arasında veri alışverişini sağlayan uygulama katmanı protokolüdür.
Örneğin bir web sitesini açtığında tarayıcın sunucuya HTTP isteği gönderebilir.

HTTP iletişimi iki temel yapıdan oluşur:
- Request (İstek): İstemcinin sunucuya gönderdiği mesaj.
- Response (Yanıt): Sunucunun istemciye gönderdiği cevap.

##HTTPS
HTTPS, HTTP iletişiminin TLS ile korunmuş hâlidir.
Verilerin aktarım sırasında şifrelenmesine ve iletişim kurulan sunucunun kimliğinin doğrulanmasına yardımcı olur.
Örneğin internet bankacılığında HTTPS kullanılması, kullanıcı bilgilerinin güvenli aktarımı açısından önemlidir.


##FTP ve SFTP
- FTP, ağ üzerinden dosya aktarımı için kullanılan bir protokoldür.
- SFTP, SSH üzerinden güvenli dosya aktarımı sağlar.

##SMTP, POP3 ve IMAP
E-posta iletişiminde kullanılan protokollerdir.
- SMTP: E-posta gönderimi.
- POP3: E-postaları sunucudan alma.
- IMAP: E-postaları sunucuyla senkronize şekilde yönetme.

##İstemci-Sunucu Mimarisi (Client-Server)
İstemci-sunucu mimarisi, ağ üzerinden iletişim kuran uygulamaların temel çalışma modellerinden biridir.
- Client (İstemci): Hizmet isteyen cihaz veya uygulama.
- Server (Sunucu): İstemciden gelen istekleri karşılayan ve hizmet sunan sistem.

##API Nedir?
API (Application Programming Interface), farklı yazılım sistemlerinin belirli kurallar üzerinden birbirleriyle iletişim kurmasını sağlayan arayüzdür.
Örneğin bir hava durumu uygulaması, hava durumu verilerini başka bir servisin API'si aracılığıyla alabilir.

API iletişiminde sık kullanılan HTTP metotları:

  METOT                GÖREVİ
   GET	               Veri almak
   POST	               Yeni veri göndermek/oluşturmak
   PUT	               Bir kaynağı tamamen güncellemek
   PATCH	           Bir kaynağın belirli alanlarını güncellemek
   DELETE	           Veri silmek

##JSON Nedir?
JSON (JavaScript Object Notation), farklı yazılım sistemleri arasında veri alışverişinde kullanılan hafif bir veri biçimidir.
API'ler aracılığıyla gönderilen ve alınan verilerde JSON yaygın olarak kullanılır.

##HTTP Durum Kodları
Sunucunun gelen isteğe nasıl cevap verdiğini gösteren üç basamaklı kodlardır.

 KOD 	       ANLAMI
 200	    İstek başarılı
 201	    Kaynak oluşturuldu
 301	    Kalıcı yönlendirme
 400	    Hatalı istek
 401	    Kimlik doğrulama gerekli
 403	    Erişim yasak
 404	    Kaynak bulunamadı
 500	    Sunucu hatası
 503	    Hizmet kullanılamıyor
 
 
##Ağ Güvenliği (Network Security)
Ağ güvenliği, bilgisayar ağlarını yetkisiz erişimlere, saldırılara, veri hırsızlığına ve kötü amaçlı yazılımlara karşı korumak için uygulanan yöntemlerin bütünüdür.
Bir yazılımcı, geliştirdiği uygulamanın yalnızca çalışmasına değil, kullanıcı verilerinin güvenliğine de dikkat etmelidir.

##Firewall (Güvenlik Duvarı)
Firewall, ağa giren ve ağdan çıkan trafiği belirlenmiş güvenlik kurallarına göre kontrol eder.

Temel görevleri:
- Yetkisiz bağlantıları engellemek.
- Belirli portlara erişimi sınırlandırmak.
- Şüpheli ağ trafiğini filtrelemek.
- Ağ güvenliğini artırmak.

##Şifreleme (Encryption)
Şifreleme, verilerin yetkisiz kişiler tarafından okunmasını önlemek amacıyla anlaşılmaz bir biçime dönüştürülmesidir.
Örneğin bir kullanıcı internet üzerinden şifre gönderdiğinde HTTPS/TLS kullanılması, verinin aktarım sırasında korunmasına yardımcı olur.

İki temel şifreleme yaklaşımı vardır:
- Simetrik şifreleme: Şifreleme ve şifre çözme işlemlerinde aynı anahtar kullanılır.
- Asimetrik şifreleme: Açık anahtar (Public Key) ve özel anahtar (Private Key) kullanılır.

##SSL ve TLS
SSL ve TLS, ağ üzerinden güvenli iletişim kurulması için geliştirilmiş protokollerdir.
TLS, günümüzde kullanılan modern güvenlik protokolüdür. SSL ise eski ve artık güvenli kabul edilmeyen bir protokoldür.
HTTPS iletişiminde TLS kullanılır.

##VPN (Virtual Private Network)
VPN, internet üzerinden şifrelenmiş bir bağlantı tüneli oluşturarak cihazların uzak ağlara daha güvenli şekilde bağlanmasını sağlar.
Örneğin bir çalışan, şirket ağına uzaktan VPN üzerinden erişebilir.

##Yaygın Ağ Saldırıları
  SALDIRI TÜRÜ	                                       AÇIKLAMA
    DDoS	                              Bir sisteme yoğun trafik göndererek hizmet veremez hâle getirme
    Phishing	                          Sahte mesaj ve sitelerle kullanıcı bilgilerini ele geçirmeye çalışma
    Man-in-the-Middle	                  İki taraf arasındaki iletişimi araya girerek izleme veya değiştirme
    Packet Sniffing	                      Ağ paketlerini yakalayıp inceleme
    IP Spoofing                        	  Kaynak IP adresini sahte gösterme
    Brute Force	                          Çok sayıda parola denemesi yaparak hesaba erişmeye çalışma


##Kablosuz Ağ Teknolojileri
Kablosuz ağlar, cihazların fiziksel kablo kullanmadan iletişim kurmasını sağlar.

##Wi-Fi
Wi-Fi, cihazların kablosuz yerel ağlara bağlanmasını sağlayan teknolojidir.
Evlerde, okullarda, iş yerlerinde ve halka açık alanlarda kullanılır.

## Bluetooth
Kısa mesafedeki cihazların kablosuz iletişim kurmasını sağlar.

Örnekler:
- Kablosuz kulaklık.
- Akıllı saat.
- Kablosuz klavye.
- Telefon ve bilgisayar arasında dosya aktarımı.

## NFC
NFC (Near Field Communication), çok kısa mesafede kablosuz iletişim sağlar.
Örneğin temassız ödeme sistemlerinde ve ulaşım kartlarında kullanılır.

## Mobil Ağlar (3G, 4G, 5G)
Mobil ağlar, cep telefonlarının baz istasyonları aracılığıyla internete ve diğer iletişim hizmetlerine bağlanmasını sağlar.
- 3G: Mobil internet erişiminin yaygınlaşmasında önemli rol oynamıştır.
- 4G: Daha yüksek hızlı mobil internet ve video hizmetlerini destekler.
- 5G: Daha yüksek kapasite, düşük gecikme potansiyeli ve çok sayıda cihaz bağlantısı sunar.


## Ağ Performansı ve Veri İletimi
Bir ağın yalnızca çalışması yeterli değildir. Verileri ne kadar hızlı, güvenilir ve verimli ilettiği de önemlidir.
Bu nedenle ağ performansını değerlendirmek için bazı kavramlar kullanılır.

## Bandwidth (Bant Genişliği)
Bir ağ bağlantısının belirli bir zaman aralığında taşıyabileceği teorik veya yapılandırılmış veri kapasitesidir.
Genellikle Mbps veya Gbps ile ifade edilir.

Örneğin 100 Mbps bağlantı, teorik olarak saniyede 100 megabit veri taşıma kapasitesine sahiptir.

## Throughput (Gerçek Veri Aktarım Hızı)
Bir ağ üzerinden belirli bir sürede gerçekten aktarılabilen veri miktarıdır.
Bant genişliği bağlantının kapasitesini, throughput ise gerçekleşen aktarımı ifade eder.

##Latency (Gecikme)
Bir verinin kaynaktan hedefe ulaşması için geçen süredir.
Genellikle milisaniye (ms) cinsinden ölçülür.
Örneğin çevrim içi bir oyunda gecikmenin yüksek olması, oyuncunun yaptığı hareketin ekrana geç yansımasına neden olabilir.

## Packet Loss (Paket Kaybı)
Ağ üzerinden gönderilen veri paketlerinin bir kısmının hedefe ulaşamamasıdır.

Paket kaybı:
- Görüntülü görüşmelerde donmaya,
- Oyunlarda bağlantı sorunlarına,
- Dosya aktarımında performans düşüşüne neden olabilir.

## Jitter
Ağ paketlerinin ulaşma sürelerindeki değişkenliği ifade eder.
Özellikle canlı görüntülü görüşmelerde ve ses iletişiminde önemlidir.

##Socket Programlama
Socket, ağ üzerinden iki programın iletişim kurmasını sağlayan yazılım arayüzüdür.
Bir istemci ve sunucu arasında veri gönderip almak için kullanılabilir.

Örneğin:
- Sohbet uygulamaları.
- Çok oyunculu oyunlar.
- Gerçek zamanlı bildirim sistemleri.
- Dosya aktarım uygulamaları.
Socket iletişimi genellikle IP adresi ve port numarası üzerinden gerçekleştirilir.

Socket programlamanın temel adımları:

Sunucu tarafı:
1. Socket oluşturulur.
2. IP ve port bilgisi bağlanır (bind).
3. Bağlantılar dinlenir (listen).
4. İstemciden bağlantı kabul edilir (accept).
5. Veri gönderilir veya alınır.
6. Bağlantı kapatılır.

İstemci tarafı:
1. Socket oluşturulur.
2. Sunucunun IP ve port bilgisi kullanılır.
3. Sunucuya bağlanılır.
4. Veri gönderilir veya alınır.
5. Bağlantı kapatılır.

##Ağlarda Bulut Bilişim (Cloud Computing)
Bulut bilişim, sunucu, depolama, veritabanı ve yazılım gibi bilişim kaynaklarının internet üzerinden hizmet olarak sunulmasıdır.
Örneğin bir yazılımcı geliştirdiği web uygulamasını kendi bilgisayarında çalıştırmak yerine bulut ortamında yayınlayabilir.

Bulut bilişim hizmetleri üç temel grupta incelenir:

  HİZMET MODELİ	                     AÇIKLAMA
   IaaS	                Sunucu, ağ ve depolama gibi altyapı kaynakları sunar.
   PaaS	                Uygulama geliştirme ve çalıştırma ortamı sunar.
   SaaS	                Kullanıma hazır yazılım hizmeti sunar.

Örnek platformlar:
- Amazon Web Services (AWS)
- Microsoft Azure
- Google Cloud
Bulut teknolojileri sayesinde yazılımcılar uygulamalarını farklı ülkelerdeki kullanıcılara ulaştırabilir.



##Ağ Sorunlarını Tespit Etme ve Çözme

Bir web sitesi açılmıyorsa sorunun kaynağı internet bağlantısı, DNS, sunucu, güvenlik duvarı veya uygulamanın kendisi olabilir.
Bunun için çeşitli komut satırı araçları kullanılır.

##1-ping
İki cihaz arasındaki ağ erişimini ve yanıt süresini kontrol eder.
Alan adına erişim ve yanıt süresi hakkında bilgi verir. Ancak tek başına bir uygulamanın çalıştığını kanıtlamaz.

##2-ipconfig
Windows işletim sisteminde ağ yapılandırmasını görüntüler.

##3-tracert
Windows üzerinde bir hedefe ulaşırken paketlerin izlediği yönlendirme yolunu incelemeye yardımcı olur.

##4-nslookup
DNS sorgusu yapmak ve alan adlarının IP adreslerini incelemek için kullanılır.

##5-netstat
Ağ bağlantıları, dinlenen portlar ve ilgili istatistikleri görüntülemeye yardımcı olur.

##6-curl
URL'lere HTTP istekleri göndermek ve sunucu yanıtlarını incelemek için kullanılır.
API testlerinde de oldukça kullanışlıdır.

##7-wireshark
Wireshark, ağ üzerinden geçen paketleri yakalamak ve incelemek için kullanılan bir ağ analiz programıdır.

Yazılımcılar ve ağ uzmanları Wireshark ile:
- Hangi cihazların iletişim kurduğunu,
- Hangi protokollerin kullanıldığını,
- Paketlerin hangi adreslere gönderildiğini,
- İletişimde gecikme veya hata olup olmadığını inceleyebilir.
Şifrelenmiş trafik için içeriğin tamamı genellikle doğrudan okunamaz; ancak bağlantı ve protokol bilgileri analiz edilebilir.




##Ağ Temelleriyle İlgili Bilinmesi Gereken Diğer Kavramlar
  KAVRAM	                                              AÇIKLAMA
 Packet (Paket)	                           Ağ üzerinden taşınan veri birimi
 Frame (Çerçeve)	                        Veri bağlantısı katmanında kullanılan veri birimi
 Gateway (Ağ Geçidi)                    	Farklı ağlara geçişi sağlayan yönlendirme noktası
 Proxy	                                   İstemci ile hedef sunucu arasında aracı görevi gören sistem
 Load Balancer	                           Gelen istekleri birden fazla sunucuya dağıtır
 CDN	                                    İçerikleri kullanıcılara coğrafi olarak daha yakın sunuculardan ulaştırır
 NAT	                                    IP adreslerinin ağlar arasında dönüştürülmesini sağlar
 VLAN	                                   Fiziksel ağı mantıksal olarak farklı ağlara ayırır
 QoS	                                    Ağ trafiğine öncelik ve hizmet kalitesi kuralları uygular
 DHCP Lease	                               DHCP ile atanan IP adresinin kullanım süresi
 Subnetting	                              Bir ağın daha küçük alt ağlara bölünmesi
 MAC Filtering	                          MAC adreslerine göre erişim kontrolü yapılması


##Veri paketi nasıl çalışır?
Bir cihaz başka bir cihaza veri gönderdiğinde bu veri ağ üzerinden taşınabilecek küçük parçalara ayrılabilir. Bu parçalara paket denir.

Bir TCP/IP iletişiminde basitleştirilmiş yapı şöyledir:
1. Veri (Data): Uygulamanın göndermek istediği asıl bilgidir.
2. TCP/UDP başlığı: Kaynak ve hedef port gibi bilgiler bulunur.
3. IP başlığı: Kaynak ve hedef IP adresleri gibi bilgiler bulunur.
4. Ağ erişim başlığı: Yerel ağda iletim için MAC adresleri gibi bilgiler eklenir.
5. İletim: Veri ağ üzerinden hedef cihaza gönderilir.
6. Çözümleme: Hedef cihaz başlıkları ilgili katmanlarda işler ve uygulamaya veriyi ulaştırır.
Bu işleme Encapsulation (Kapsülleme) denir. Alıcı tarafta başlıkların ilgili katmanlarda işlenerek çıkarılmasına ise Decapsulation (Kapsül açma) denir.

##Veri Paketinin Yapısı ve Kapsülleme (Encapsulation)
Bilgisayarlar arasında veri gönderilirken bilgiler doğrudan ve kontrolsüz şekilde iletilmez. Veriler, ağ protokollerinin kurallarına uygun olarak hazırlanır ve çeşitli başlık bilgileriyle birlikte gönderilir.

Bu veri birimlerine ağ katmanına göre farklı isimler verilir:
- Application katmanı: Data (Veri)
- Transport katmanı: Segment (TCP) veya Datagram (UDP)
- Network katmanı: Packet (Paket)
- Data Link katmanı: Frame (Çerçeve)
- Physical katmanı: Bits (Bitler)

##Paket yapısındaki temel bileşenler
1-Data (Veri):
Uygulamanın göndermek istediği asıl bilgidir. Örneğin bir kullanıcıdan sunucuya gönderilen mesaj.

2. TCP/UDP Header (Taşıma Katmanı Başlığı):
Kaynak portu, hedef portu ve kullanılan protokole göre değişen kontrol bilgilerini içerir.

TCP başlığında:
- Kaynak portu
- Hedef portu
- Sıra numarası (Sequence Number)
- Onay numarası (Acknowledgment Number)
- Kontrol bayrakları
- Pencere boyutu

UDP başlığında:
- Kaynak portu
- Hedef portu
- Uzunluk
- Sağlama toplamı (Checksum)

3. IP Header (IP Başlığı):
Paketin ağlar arasında iletilmesi için gerekli bilgileri içerir.

Örneğin:
- Kaynak IP adresi
- Hedef IP adresi
- Paket uzunluğu
- TTL (Time To Live)
- Kullanılan üst katman protokolü

4. Ethernet Header (Ethernet Başlığı):
Yerel ağ üzerinden çerçeve iletimi için kullanılır.

Örneğin:
- Kaynak MAC adresi
- Hedef MAC adresi
- Üst katman protokolü bilgisi

 ##Encapsulation (Kapsülleme)
Verinin gönderici cihazda her katmandan geçerken ilgili protokol başlıklarının eklenmesi işlemidir.

Örneğin bir bilgisayar web sunucusuna istek gönderdiğinde:
1. Uygulama veriyi oluşturur.
2. TCP veya UDP katmanı taşıma bilgilerini ekler.
3. IP katmanı kaynak ve hedef IP bilgilerini ekler.
4. Veri bağlantısı katmanı MAC adresleri gibi bilgileri ekler.
5. Fiziksel katman veriyi bitler hâlinde iletir.

## Decapsulation (Kapsül Açma)
Alıcı cihazın gelen veriyi katmanlar boyunca işlemesi ve ilgili başlıkları çözerek asıl uygulama verisine ulaşmasıdır.

##Subnetting ve CIDR
Subnetting, büyük bir IP ağının daha küçük alt ağlara bölünmesi işlemidir.

Bunun temel amaçları:
- Ağları daha düzenli yönetmek.
- IP adreslerini verimli kullanmak.
- Ağ trafiğini bölümlere ayırmak.
- Güvenliği ve yönetilebilirliği artırmak.

## Subnet Mask
Subnet Mask, bir IP adresinin hangi bölümünün ağ adresini, hangi bölümünün cihaz adresini temsil ettiğini belirler.

##CIDR Nedir?
CIDR (Classless Inter-Domain Routing), IP adreslerinin ağ kısmını eğik çizgiden sonra gelen sayıyla gösteren adresleme yöntemidir.

Örneğin:
192.168.1.0/24
Buradaki /24, ilk 24 bitin ağ kısmı olduğunu belirtir.

## Subnetting Örneği
192.168.1.0/24 ağı düşünelim.

Bu ağda:
- Toplam 256 adres bulunur.
- Geleneksel IPv4 alt ağ kullanımında 254 adres cihazlara atanabilir.
- İlk adres ağ adresidir.
- Son adres yayın (broadcast) adresidir.
Subnetting sayesinde bu ağ daha küçük alt ağlara bölünebilir.

##ARP Protokolü
ARP (Address Resolution Protocol), IPv4 ağlarında bir IP adresine karşılık gelen MAC adresinin öğrenilmesini sağlar.
Bir bilgisayar aynı yerel ağdaki başka bir cihaza veri göndermek istediğinde hedef cihazın MAC adresini bilmesi gerekir.
ARP bu ihtiyacı karşılar.

 ARP nasıl çalışır?
1. Bilgisayar hedef IP adresini belirler.
2. ARP tablosunda bu IP adresinin MAC karşılığı aranır.
3. Bulunamazsa yerel ağa ARP Request gönderilir.
4. İlgili cihaz ARP Reply ile MAC adresini bildirir.
5. Gönderici cihaz bu bilgiyi ARP tablosuna kaydeder.

##Default Gateway (Varsayılan Ağ Geçidi)
Default Gateway, bir cihazın kendi yerel ağı dışındaki ağlara ulaşmak için kullandığı çıkış noktasıdır.
Örneğin bilgisayarın ev ağında 192.168.1.10 adresini kullandığını düşünelim.
Router'ın yerel ağ adresi ise 192.168.1.1 olsun.
Bilgisayar internete ulaşmak istediğinde paketleri varsayılan ağ geçidi olan router'a gönderir.
Gateway olmadan cihazlar kendi yerel ağlarının dışındaki adreslere normal koşullarda ulaşamaz.

##TCP Three-Way Handshake
TCP, veri aktarımından önce istemci ile sunucu arasında bağlantı kurar.
Bu bağlantının kurulması için Three-Way Handshake adı verilen üç aşamalı süreç kullanılır.

Üç aşama
1. SYN
İstemci sunucuya bağlantı kurmak istediğini bildirir.

2. SYN-ACK
Sunucu isteği aldığını ve bağlantı kurmaya hazır olduğunu bildirir.

3. ACK
İstemci sunucunun yanıtını onaylar. Böylece TCP bağlantısı kurulmuş olur.

Bu işlemden sonra veri aktarımı başlayabilir.

TCP bağlantısı nasıl sonlandırılır?
TCP bağlantısı genellikle dört aşamalı FIN/ACK süreciyle kapatılır:
1. Taraflardan biri FIN gönderir.
2. Diğer taraf ACK gönderir.
3. Diğer taraf da FIN gönderir.
4. İlk taraf ACK gönderir.
Böylece bağlantı düzgün şekilde sonlandırılır.

##TLS Handshake
TLS (Transport Layer Security), internet üzerinden güvenli iletişim kurulmasını sağlayan protokoldür.
HTTPS bağlantılarında kullanılır.
TLS Handshake, istemci ile sunucunun güvenli iletişim için gerekli ayarları ve anahtarları oluşturduğu süreçtir.

Genel olarak süreç şöyledir:
1. İstemci sunucuya bağlantı isteği gönderir ve desteklediği TLS özelliklerini bildirir.
2. Sunucu uygun güvenlik ayarlarını seçer.
3. Sunucu kimliğini dijital sertifika aracılığıyla doğrulatır.
4. Taraflar güvenli oturum anahtarlarını oluşturur.
5. Şifrelenmiş iletişim başlar.
TLS, verilerin aktarım sırasında gizliliğini ve bütünlüğünü korumaya yardımcı olur.

SSL ile TLS arasındaki fark: SSL eski ve güvensiz kabul edilen protokoldür. Günümüzde TLS kullanılmaktadır.

##WebSocket
WebSocket, istemci ile sunucu arasında sürekli açık kalabilen çift yönlü iletişim bağlantısı sağlayan protokoldür.
Normal HTTP iletişiminde genellikle istemci istek gönderir, sunucu yanıt verir.
WebSocket'te ise bağlantı kurulduktan sonra hem istemci hem sunucu birbirine veri gönderebilir.


##Cookies ve Sessions
Web uygulamalarında kullanıcıların oturumlarının yönetilmesi gerekir.
Örneğin bir web sitesine giriş yaptığında her sayfada tekrar kullanıcı adı ve şifre yazmak istemezsin.
Cookies ve Sessions bu süreçte kullanılan mekanizmalardır.

##Cookies
Cookie, web tarayıcısında saklanan küçük veri parçalarıdır.

Kullanım alanları:
- Kullanıcı tercihlerini saklamak.
- Oturum kimliği taşımak.
- Sepet bilgilerini belirli senaryolarda hatırlamak.
- Dil ve tema tercihlerinin korunması.

##Sessions
Session, kullanıcının sunucu tarafında tutulan oturum bilgileridir.
Kullanıcı giriş yaptığında sunucu bir oturum oluşturabilir ve tarayıcıya oturum kimliği gönderebilir.

Aralarındaki fark:

     COOKİES	                                            SESSİON
 Genellikle tarayıcıda saklanır	                   Genellikle sunucuda saklanır
 Veri boyutu sınırlıdır	                           Sunucu kaynaklarıyla sınırlıdır
 Kullanıcı tarafından erişilebilir olabilir	       Oturum verileri sunucu tarafındadır

Güvenli uygulamalarda HttpOnly, Secure ve uygun SameSite cookie ayarları önemlidir.

