let kitaplar = [];
let kitaplar = [];
let sayfa = 0;
let kitaplarPerSayfa = 10;
let satirYuksekligi = 40;

// HTML elementler
let isimInput, yazarInput, fiyatInput, stokInput, ISBNInput, kategoriInput, yayinInput;
let ekleButon, silInput, silButon;

function setup() {
  createCanvas(800, 700);
  textSize(16);
  textAlign(LEFT, CENTER);
  textStyle(ITALIC);

  // Başlangıç kitapları
  kitaplar.push(
    {isim: "345 TYT Matematik", yazar: "Yazar1", fiyat: 100, stok: 10, ISBN: "1234", kategori: "Sınav", yayinYili: 2025},
    {isim: "345 AYT Matematik", yazar: "Yazar2", fiyat: 150, stok: 10, ISBN: "1235", kategori: "Sınav", yayinYili: 2025},
    {isim: "345 TYT Fizik", yazar: "Yazar3", fiyat: 100, stok: 10, ISBN: "1236", kategori: "Sınav", yayinYili: 2025},
    {isim: "345 AYT Fizik", yazar: "Yazar4", fiyat: 150, stok: 10, ISBN: "1237", kategori: "Sınav", yayinYili: 2025}
  );

  // Kitap ekleme alanları
  isimInput = createInput().attribute("placeholder", "Kitap ismi");
  isimInput.position(50, 620);
  yazarInput = createInput().attribute("placeholder", "Yazar");
  yazarInput.position(200, 620);
  fiyatInput = createInput().attribute("placeholder", "Fiyat");
  fiyatInput.position(350, 620);
  stokInput = createInput().attribute("placeholder", "Stok");
  stokInput.position(450, 620);
  ISBNInput = createInput().attribute("placeholder", "ISBN");
  ISBNInput.position(550, 620);
  kategoriInput = createInput().attribute("placeholder", "Kategori");
  kategoriInput.position(650, 620);
  yayinInput = createInput().attribute("placeholder", "Yayın Yılı");
  yayinInput.position(750, 620);

  ekleButon = createButton("Kitap Ekle");
  ekleButon.position(50, 650);
  ekleButon.mousePressed(kitapEkle);

  // Kitap silme alanı
  silInput = createInput().attribute("placeholder", "Silinecek kitap ismi");
  silInput.position(200, 650);
  silButon = createButton("Kitap Sil");
  silButon.position(400, 650);
  silButon.mousePressed(kitapSil);
}

function draw() {
  background(255, 182, 193);

  // Başlık
  textSize(24);
  textAlign(CENTER, CENTER);
  fill(0);
  textStyle(NORMAL);
  text("Kitap Listesi", width / 2, 30);
  textSize(16);
  textAlign(LEFT, CENTER);
  textStyle(ITALIC);

  let start = sayfa * kitaplarPerSayfa;
  let end = min(start + kitaplarPerSayfa, kitaplar.length);

  for (let i = start; i < end; i++) {
    let kitap = kitaplar[i];
    let y = 70 + (i - start) * satirYuksekligi;

    let renk = color(255, 210, 220); // default
    if (kitap.kategori === "Roman") renk = color(255, 200, 210);
    else if (kitap.kategori === "Bilim") renk = color(255, 220, 200);

    if (mouseY > y - satirYuksekligi / 2 && mouseY < y + satirYuksekligi / 2) {
      renk = color(255, 160, 180);
    }

    fill(renk);
    stroke(100);
    rect(40, y - satirYuksekligi / 2, 700, satirYuksekligi - 5);
    noStroke();

    fill(0);
    text(
      kitap.isim + " - " + kitap.yazar + " - " + kitap.fiyat + " TL",
      50,
      y
    );
  }

  fill(0);
  textAlign(CENTER, CENTER);
  textStyle(NORMAL);
  text(
    "Sayfa " + (sayfa + 1) + " / " + max(1, ceil(kitaplar.length / kitaplarPerSayfa)),
    width / 2,
    height - 100
  );
}

function keyPressed() {
  if (keyCode === RIGHT_ARROW) sayfa++;
  if (keyCode === LEFT_ARROW) sayfa--;
  sayfa = constrain(sayfa, 0, floor((kitaplar.length - 1) / kitaplarPerSayfa));
}

function kitapEkle() {
  let isim = isimInput.value();
  let yazar = yazarInput.value();
  let fiyat = parseFloat(fiyatInput.value());
  let stok = parseInt(stokInput.value());
  let ISBN = ISBNInput.value();
  let kategori = kategoriInput.value();
  let yayinYili = parseInt(yayinInput.value());

  if (!isim || !yazar || isNaN(fiyat) || isNaN(stok) || !ISBN || !kategori || isNaN(yayinYili)) {
    alert("Lütfen tüm alanları doğru doldurun!");
    return;
  }

  kitaplar.push({isim, yazar, fiyat, stok, ISBN, kategori, yayinYili});

  // Inputları temizle
  isimInput.value(""); yazarInput.value(""); fiyatInput.value(""); stokInput.value("");
  ISBNInput.value(""); kategoriInput.value(""); yayinInput.value("");
}

function kitapSil() {
  let silinecek = silInput.value();
  for (let i = 0; i < kitaplar.length; i++) {
    if (kitaplar[i].isim === silinecek) {
      kitaplar.splice(i, 1);
      break;
    }
  }
  silInput.value("");
}