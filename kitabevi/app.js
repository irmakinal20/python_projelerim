/* =================================================================
   1. VERİLER VE BAŞLANGIÇ AYARLARI
================================================================= */
// Hata önlemek için güvenli veri çekme fonksiyonu
function safeGet(key, defaultVal) {
    try {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : defaultVal;
    } catch (e) {
        console.error("Veri okuma hatası:", e);
        return defaultVal;
    }
}

// Veri Tabanı (LocalStorage)
let users = safeGet("users", []);
let currentUser = localStorage.getItem("currentUser") || null;
let books = safeGet("books", []);
let cart = safeGet("cart", []);
let orders = safeGet("orders", []);
let comments = safeGet("comments", []); // Yorumlar dizisi
let favorites = []; // Dinamik yüklenir
let editIndex = null;

// Eğer kitap listesi boşsa varsayılanları yükle
if (books.length === 0) {
    books = [
        { name:"Siyah TYT Matematik", author:"345 Yayınları", price:100, stock:19, isbn:"101", category:"Soru Bankası", year:2025 },
        { name:"Siyah AYT Matematik", author:"345 Yayınları", price:150, stock:20, isbn:"102", category:"Soru Bankası", year:2025 },
        { name:"Suç ve Ceza", author:"Fyodor Dostoyevski", price:85, stock:50, isbn:"103", category:"Roman", year:2023 }
    ];
    localStorage.setItem("books", JSON.stringify(books));
}

// Sepet miktar kontrolü (eski verileri düzeltmek için)
cart = cart.map(item => item.quantity ? item : { ...item, quantity: 1 });

/* SAYFA YÜKLENİNCE */
window.addEventListener("load", () => {
    const savedTheme = localStorage.getItem("theme") || "default";
    changeTheme(savedTheme);
    const themeSelect = document.getElementById("themeSelect");
    if(themeSelect) themeSelect.value = savedTheme;

    if (currentUser) {
        loadUserFavorites(); 
        openMainPage();      
    } else {
        showLogin();
    }
});

/* =================================================================
   YARDIMCI FONKSİYONLAR
================================================================= */
function getColorFromName(name) {
    let hash = 0;
    for (let i = 0; i < name.length; i++) hash = name.charCodeAt(i) + ((hash << 5) - hash);
    return `hsl(${Math.abs(hash) % 360}, 70%, 80%)`; 
}

function getDescriptionByCategory(category) {
    const cat = (category || "").toLowerCase();
    if (cat.includes("soru") || cat.includes("banka")) return "Sınavlara hazırlık için ÖSYM tarzı sorular içerir.";
    if (cat.includes("roman") || cat.includes("hikaye")) return "Sürükleyici bir edebi eser.";
    return "Seçkin bir eser.";
}

/* =================================================================
   KULLANICI & SİSTEM
================================================================= */
function loadUserFavorites() {
    if (!currentUser) { favorites = []; return; }
    // Hepsini String'e çeviriyoruz (Type Mismatch önlemi)
    let rawFavs = safeGet("fav_" + currentUser, []);
    favorites = rawFavs.map(id => String(id)); 
}

function saveUserFavorites() {
    if (!currentUser) return;
    localStorage.setItem("fav_" + currentUser, JSON.stringify(favorites));
}

function changeTheme(themeName) {
    document.body.className = "";
    if (themeName !== "default") document.body.classList.add("theme-" + themeName);
    localStorage.setItem("theme", themeName);
}

function togglePassword(id, icon) {
    const i = document.getElementById(id);
    if(i.type==="password"){i.type="text";icon.textContent="🙈";} else{i.type="password";icon.textContent="👁️";}
}

/* AUTH İŞLEMLERİ */
function showRegister() { document.getElementById("girisFormu").classList.add("hidden"); document.getElementById("kayitFormu").classList.remove("hidden"); }
function showLogin() { document.getElementById("kayitFormu").classList.add("hidden"); document.getElementById("girisFormu").classList.remove("hidden"); }

function registerUser() {
    const u=document.getElementById("regUser").value.trim();
    const p=document.getElementById("regPass").value.trim();
    if(u.length<3 || !p) return alert("Hata: Bilgileri kontrol et!");
    if(users.some(x=>x.user===u)) return alert("Kullanıcı adı dolu!");
    users.push({user:u, pass:p});
    localStorage.setItem("users", JSON.stringify(users));
    alert("Kayıt başarılı."); showLogin();
}

function loginUser() {
    const u=document.getElementById("loginUser").value.trim();
    const p=document.getElementById("loginPass").value.trim();
    if(u==="admin" && p==="1234") { currentUser="admin"; localStorage.setItem("currentUser", currentUser); loadUserFavorites(); openMainPage(); return; }
    const f = users.find(x => x.user === u && x.pass === p);
    if(f) { currentUser = f.user; localStorage.setItem("currentUser", currentUser); loadUserFavorites(); openMainPage(); } 
    else { alert("Hatalı giriş!"); }
}

function logoutUser() {
    localStorage.removeItem("currentUser");
    currentUser = null; favorites = [];
    window.location.reload();
}

function openMainPage() {
    document.getElementById("authPanel").classList.add("hidden");
    document.getElementById("authPanel").style.display="none"; 
    document.getElementById("topbar").classList.remove("hidden");
    document.getElementById("mainPage").classList.remove("hidden");
    document.getElementById("userInfo").textContent = "Hoşgeldin, " + currentUser;
    document.getElementById("adminBtn").classList.toggle("hidden", currentUser !== "admin");
    showPage("store"); refreshAll();
}

/* =================================================================
   SAYFA GÜNCELLEMELERİ
================================================================= */
function showPage(id) {
    if(id==="admin" && currentUser!=="admin") return alert("Yasak!");
    document.querySelectorAll(".page").forEach(p => p.classList.add("hidden"));
    const target = document.getElementById(id);
    if(target) target.classList.remove("hidden");
    
    if(id==="favorites") updateFavorites();
    if(id==="store") updateStore();
    if(id==="admin") updateAdminTable();
}

function refreshAll() {
    fillCategories(); updateStore(); updateCart(); updateOrders(); updateFavorites();
    if(currentUser === "admin") updateAdminTable();
}

/* =================================================================
   MAĞAZA FONKSİYONLARI
================================================================= */
function fillCategories() {
    const sel = document.getElementById("categoryFilter");
    if(!sel) return;
    const cats = [...new Set(books.map(b => b.category))];
    sel.innerHTML = `<option value="all">Tümü</option>` + cats.map(c => `<option>${c}</option>`).join("");
}

function updateStore() {
    const list = document.getElementById("storeList");
    if(!list) return;
    const search = document.getElementById("searchInput").value.toLowerCase();
    const cat = document.getElementById("categoryFilter").value;
    const sort = document.getElementById("priceSort").value;

    let filtered = books.filter(b => 
        (b.name.toLowerCase().includes(search) || b.author.toLowerCase().includes(search)) && 
        (cat === "all" || b.category === cat)
    );

    if(sort === "low") filtered.sort((a,b) => a.price - b.price);
    if(sort === "high") filtered.sort((a,b) => b.price - a.price);

    list.innerHTML = filtered.map(b => {
        const out = b.stock <= 0;
        const isFav = favorites.includes(String(b.isbn)); 
        const color = getColorFromName(b.name);
        
        return `
        <div class="card" style="${out ? 'opacity:0.6' : ''}">
            <div class="book-cover-placeholder" style="background:${color};" onclick="openBookDetails('${b.isbn}')">
                <span class="cover-text">${b.name}</span>
            </div>
            <h3 style="cursor:pointer;" onclick="openBookDetails('${b.isbn}')">${b.name}</h3>
            <p>${b.author}</p>
            <p class="price">${b.price} ₺</p>
            <p style="color:${out ? 'red' : 'green'}">${out ? "TÜKENDİ" : "Stok: " + b.stock}</p>
            <button onclick="addToCart('${b.isbn}')" ${out ? "disabled" : ""}>Sepete Ekle</button>
            <button onclick="toggleFavorite('${b.isbn}')" 
                style="background:${isFav ? '#dc3545' : '#ccc'}; color:${isFav ? 'white' : 'black'}; margin-top:5px;">
                ${isFav ? "Favorilerden Çıkar" : "Favorilere Ekle"}
            </button>
        </div>`;
    }).join("");
}

/* =================================================================
   KİTAP DETAYLARI VE YORUM SİSTEMİ
================================================================= */
function openBookDetails(isbn) {
    const b = books.find(x => String(x.isbn) === String(isbn));
    if (!b) return;

    showPage('bookDetailsPage');
    
    // Bilgileri Doldur
    document.getElementById("detailTitle").textContent = b.name;
    document.getElementById("detailAuthor").textContent = "Yazar: " + b.author;
    document.getElementById("detailCategory").textContent = b.category;
    document.getElementById("detailISBN").textContent = b.isbn;
    document.getElementById("detailYear").textContent = b.year;
    document.getElementById("detailPrice").textContent = b.price + " ₺";
    document.getElementById("detailDesc").textContent = getDescriptionByCategory(b.category);

    // Stok
    const out = b.stock <= 0;
    const stockEl = document.getElementById("detailStock");
    stockEl.textContent = out ? "TÜKENDİ" : "Stok Adedi: " + b.stock;
    stockEl.style.color = out ? "red" : "green";

    // Butonlar
    const addBtn = document.getElementById("detailAddToCartBtn");
    addBtn.disabled = out; addBtn.textContent = out ? "Stok Yok" : "Sepete Ekle";
    addBtn.onclick = () => addToCart(b.isbn);

    const favBtn = document.getElementById("detailFavBtn");
    const isFav = favorites.includes(String(b.isbn));
    favBtn.textContent = isFav ? "Favorilerden Çıkar" : "Favorilere Ekle";
    favBtn.style.background = isFav ? "#dc3545" : "#ccc";
    favBtn.style.color = isFav ? "white" : "black";
    favBtn.onclick = () => { toggleFavorite(b.isbn); openBookDetails(b.isbn); };

    const coverEl = document.getElementById("detailCover");
    coverEl.style.background = getColorFromName(b.name);
    coverEl.textContent = b.name;
    
    window.scrollTo(0,0);

    // Yorumları Yükle
    renderComments(isbn);
}

function renderComments(isbn) {
    let commentSection = document.getElementById("dynamicCommentSection");
    if (!commentSection) {
        commentSection = document.createElement("div");
        commentSection.id = "dynamicCommentSection";
        commentSection.className = "comment-section";
        document.getElementById("bookDetailsPage").appendChild(commentSection);
    }

    const bookComments = comments.filter(c => String(c.isbn) === String(isbn));

    let html = `<h3>Yorumlar ve Değerlendirmeler (${bookComments.length})</h3>`;
    
    html += `
    <div class="comment-form">
        <h4>Yorum Yap</h4>
        <select id="newRating">
            <option value="5">⭐⭐⭐⭐⭐ (5)</option>
            <option value="4">⭐⭐⭐⭐ (4)</option>
            <option value="3">⭐⭐⭐ (3)</option>
            <option value="2">⭐⭐ (2)</option>
            <option value="1">⭐ (1)</option>
        </select>
        <textarea id="newCommentText" placeholder="Bu kitap hakkındaki düşüncelerin..."></textarea>
        <button onclick="addComment('${isbn}')" style="background:#007bff; color:white; padding:5px 15px; border:none; border-radius:4px; cursor:pointer;">Yorumu Gönder</button>
    </div>
    <hr>`;

    if(bookComments.length === 0) {
        html += "<p>Henüz yorum yapılmamış.</p>";
    } else {
        html += bookComments.reverse().map(c => `
            <div class="comment-box">
                <div style="display:flex; justify-content:space-between;">
                    <strong>${c.user}</strong>
                    <span class="star-rating">${"★".repeat(c.rating)}${"☆".repeat(5-c.rating)}</span>
                </div>
                <p style="margin-top:5px;">${c.text}</p>
                <small style="color:#666;">${c.date}</small>
            </div>
        `).join("");
    }
    commentSection.innerHTML = html;
}

function addComment(isbn) {
    if(!currentUser) return alert("Yorum yapmak için giriş yapmalısın!");
    
    const text = document.getElementById("newCommentText").value;
    const rating = Number(document.getElementById("newRating").value);
    
    if(!text.trim()) return alert("Lütfen yorum yazın!");

    const newComment = {
        isbn: String(isbn),
        user: currentUser,
        text: text,
        rating: rating,
        date: new Date().toLocaleString("tr-TR")
    };

    comments.push(newComment);
    localStorage.setItem("comments", JSON.stringify(comments));
    alert("Yorum eklendi!");
    renderComments(isbn);
}

/* =================================================================
   SEPET VE SİPARİŞ İŞLEMLERİ (GELİŞMİŞ)
================================================================= */
function addToCart(isbn) {
    const b = books.find(x => String(x.isbn) === String(isbn));
    if(!b || b.stock <= 0) return alert("Stok yok!");

    const i = cart.find(x => String(x.isbn) === String(isbn));
    if(i) {
        if(i.quantity < b.stock) { i.quantity++; alert("Sepet güncellendi."); } 
        else { return alert("Stok yetersiz!"); }
    } else {
        cart.push({isbn: String(isbn), quantity:1});
        alert("Sepete eklendi.");
    }
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCart();
}

function updateCart() {
    const list = document.getElementById("cartList");
    let total = 0;
    if(cart.length === 0) {
        list.innerHTML = "<p>Sepetiniz boş.</p>";
        document.getElementById("totalPrice").textContent = "";
        return;
    }
    list.innerHTML = cart.map((i) => {
        const b = books.find(x => String(x.isbn) === String(i.isbn));
        if(!b) return ""; 
        total += b.price * i.quantity;
        return `
        <div class="card" style="display:flex; flex-direction:column; align-items:center;">
            <h3>${b.name}</h3>
            <p>Birim: ${b.price} ₺</p>
            <div style="margin: 10px 0; display:flex; align-items:center;">
                <button class="qty-btn" onclick="changeCartQty('${i.isbn}', -1)">-</button>
                <span style="font-size:1.2em; font-weight:bold; margin:0 10px;">${i.quantity}</span>
                <button class="qty-btn" onclick="changeCartQty('${i.isbn}', 1)">+</button>
            </div>
            <p><strong>Toplam: ${b.price * i.quantity} ₺</strong></p>
            <button onclick="remFromCart('${i.isbn}')" style="background:#dc3545; font-size:0.8em;">Kaldır</button>
        </div>`;
    }).join("");
    document.getElementById("totalPrice").textContent = "TOPLAM: " + total + " ₺";
}

function changeCartQty(isbn, change) {
    const item = cart.find(x => String(x.isbn) === String(isbn));
    const book = books.find(x => String(x.isbn) === String(isbn));
    
    if (!item || !book) return;

    if (change === 1) {
        if (item.quantity < book.stock) item.quantity++;
        else alert("Stok limiti!");
    } else if (change === -1) {
        if (item.quantity > 1) item.quantity--;
        else if(confirm("Ürün silinsin mi?")) { remFromCart(isbn); return; }
    }
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCart();
}

function remFromCart(isbn) {
    cart = cart.filter(x => String(x.isbn) !== String(isbn));
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCart();
}

function completeOrder() {
    if(cart.length === 0) return alert("Sepet boş!");
    cart.forEach(i => {
        const b = books.find(x => String(x.isbn) === String(i.isbn));
        if(b) b.stock -= i.quantity;
    });
    localStorage.setItem("books", JSON.stringify(books));
    const t = cart.reduce((a,i) => {
        const b = books.find(x => String(x.isbn) === String(i.isbn));
        return a + (b ? b.price * i.quantity : 0);
    }, 0);
    const o = { id: Date.now(), date: new Date().toLocaleString("tr-TR"), items: JSON.parse(JSON.stringify(cart)), total: t, user: currentUser };
    orders.push(o);
    localStorage.setItem("orders", JSON.stringify(orders));
    showInvoice(o);
    cart = []; localStorage.setItem("cart", JSON.stringify(cart)); refreshAll();
}

function showInvoice(o) {
    document.getElementById("invoiceModal").classList.remove("hidden");
    document.getElementById("invDate").textContent = o.date;
    document.getElementById("invId").textContent = o.id;
    document.getElementById("invTotal").textContent = "TOPLAM: " + o.total + " ₺";
    document.getElementById("invBody").innerHTML = o.items.map(i => {
        const b = books.find(x => String(x.isbn) === String(i.isbn)) || {name:"Silinmiş", price:0};
        return `<tr><td>${b.name}</td><td>${i.quantity}</td><td>${b.price * i.quantity}₺</td></tr>`;
    }).join("");
}
function closeInvoice() { document.getElementById("invoiceModal").classList.add("hidden"); showPage("orders"); }
function updateOrders() {
    const list = document.getElementById("orderList");
    const my = currentUser === "admin" ? orders : orders.filter(o => o.user === currentUser);
    if(my.length === 0){ list.innerHTML="<p>Sipariş yok.</p>"; return; }
    list.innerHTML = my.slice().reverse().map(o => `<div class="card" style="width:90%;max-width:600px;"><h4>Sipariş: ${o.id}</h4><p>${o.date}</p><p class="price">${o.total} ₺</p><button onclick='showInvoice(${JSON.stringify(o).replace(/'/g,"&#39;")})' style="background:#666;">Fiş</button></div>`).join("");
}

/* =================================================================
   FAVORİ İŞLEMLERİ (STRING ID FIX)
================================================================= */
function toggleFavorite(isbn) {
    if(!currentUser) return alert("Giriş yapın!");
    const strIsbn = String(isbn);
    if(favorites.includes(strIsbn)) favorites = favorites.filter(f => f !== strIsbn);
    else favorites.push(strIsbn);
    saveUserFavorites(); updateStore(); updateFavorites();
}

function updateFavorites() {
    const box = document.getElementById("favoriteList");
    if(!box) return;
    if(favorites.length === 0) { box.innerHTML = "<p>Favori yok.</p>"; return; }
    box.innerHTML = favorites.map(favIsbn => {
        const b = books.find(x => String(x.isbn) === String(favIsbn));
        if(!b) return ""; 
        return `
        <div class="card">
            <h3>${b.name}</h3>
            <p class="price">${b.price} ₺</p>
            <button onclick="addToCart('${b.isbn}')">Sepete Ekle</button>
            <button onclick="toggleFavorite('${b.isbn}')" style="background:#dc3545; margin-top:5px;">Kaldır</button>
        </div>`;
    }).join("");
}

/* =================================================================
   ADMİN PANELİ
================================================================= */
function updateAdminTable() {
    const t = document.getElementById("adminTableBody");
    if(!t) return;
    t.innerHTML = books.map((b,i) => `
        <tr>
            <td>${b.name}</td> <td>${b.author}</td> <td>${b.price}₺</td> <td>${b.stock}</td> <td>${b.isbn}</td>
            <td>${b.category}</td> <td><button onclick="editBook(${i})" style="background:#ffc107;color:black;">Düzenle</button></td>
            <td><button onclick="delBook(${i})" style="background:#dc3545;">Sil</button></td>
        </tr>`).join("");
}

function saveBook() {
    const n=document.getElementById("bookName").value, p=document.getElementById("bookPrice").value, s=document.getElementById("bookStock").value, isbn=document.getElementById("bookISBN").value, c=document.getElementById("bookCategory").value, a=document.getElementById("bookAuthor").value, y=document.getElementById("bookYear").value;
    if(!n||!p||!isbn||!c) return alert("Eksik bilgi!");
    const nb = { name:n, author:a, price:Number(p), stock:Number(s), isbn: String(isbn), category:c, year:Number(y) };
    if(editIndex!==null) { books[editIndex]=nb; editIndex=null; alert("Güncellendi."); }
    else { if(books.some(b=>String(b.isbn)===String(isbn))) return alert("ISBN kayıtlı!"); books.push(nb); alert("Eklendi."); }
    localStorage.setItem("books", JSON.stringify(books));
    clearBookForm(); refreshAll();
}

function delBook(i) { if(confirm("Silinsin mi?")){ books.splice(i,1); localStorage.setItem("books",JSON.stringify(books)); refreshAll(); } }
function editBook(i) {
    const b = books[i];
    document.getElementById("bookName").value=b.name; document.getElementById("bookAuthor").value=b.author; document.getElementById("bookPrice").value=b.price; document.getElementById("bookStock").value=b.stock; document.getElementById("bookISBN").value=b.isbn; document.getElementById("bookCategory").value=b.category; document.getElementById("bookYear").value=b.year;
    editIndex=i; window.scrollTo(0,0);
}
function clearBookForm(){ editIndex=null; document.querySelectorAll(".admin-form input").forEach(i=>i.value=""); }
