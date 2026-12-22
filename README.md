# 🌸 Kantin TEMU RASA — Smarttill

Aplikasi kasir kantin digital berbasis web, dibangun dengan **Streamlit (Python)**. Melayani proses jual-beli makanan, minuman, dan camilan: dari katalog menu, keranjang belanja, diskon otomatis, pembayaran tunai, sampai cetak struk.

## ✨ Fitur

### 🍽️ Katalog Menu
- 12 menu kantin dalam 3 kategori: **Makanan, Minuman, Camilan**
- Tiap menu punya foto, ikon, harga, dan info stok real-time (🟢 aman / 🔴 kritis)
- **Pencarian menu** berdasarkan nama + **filter kategori**

### 🏷️ Sistem Diskon
- **Diskon per produk** — menu tertentu punya potongan harga langsung (contoh: Risol Mayo -20%)
- **Diskon belanja otomatis 10%** jika total belanja minimal Rp 50.000
- Progress bar "kurang Rp X lagi untuk dapat diskon"

### 🛒 Keranjang & Transaksi
- Tambah pesanan pilih menu + jumlah (Qty)
- Validasi stok: barang tidak bisa masuk keranjang melebihi stok
- Keranjang berisi rincian menu, harga, qty, subtotal
- Pembayaran tunai dengan input uang, cek kekurangan, dan hitung **kembalian**
- Stok otomatis berkurang setelah transaksi berhasil + peringatan stok kritis

### 🧾 Struk
- Struk instan format teks rapi (menu, qty, subtotal, diskon, total, tunai, kembalian)

### 📊 Dashboard
- Banner animasi gradien
- 4 kartu KPI: jumlah menu, isi keranjang, total hemat diskon, total tagihan
- Sidebar: promo hari ini, monitor stok kritis, tombol reset data demo

### 🎨 Tampilan
- Tema pink-cream custom (CSS) dengan efek glassmorphism

## 🧠 Konsep OOP yang Dipakai
| Konsep | Implementasi |
|---|---|
| Class & Object | `Produk`, `Keranjang` |
| Inheritance | `ProdukDiskon` mewarisi `Produk` |
| Method Overriding | `ProdukDiskon.get_harga_akhir()` menimpa milik induknya |
| Encapsulation | atribut produk (nama, harga, stok) dan logika keranjang terbungkus dalam class |
| Session State | data katalog & keranjang tersimpan antar interaksi (`st.session_state`) |

## 🚀 Cara Menjalankan

```bash
# 1. Pastikan Python 3.9+ terpasang
python --version

# 2. Install dependensi
pip install -r requirements.txt

# 3. Jalankan aplikasi
streamlit run kasir.py
```

Buka browser ke `http://localhost:8501` jika tidak terbuka otomatis.

## 📋 Cara Pakai
1. Cari/pilih menu di panel katalog (kiri)
2. Pilih menu di dropdown **Tambah Pesanan**, atur Qty, klik **Masukkan ke Keranjang**
3. Panel kanan menampilkan isi keranjang & total
4. Isi **Uang Tunai**, klik **Bayar & Cetak Struk**
5. Struk muncul di layar, stok otomatis terpotong
6. Tombol **Reset Data Demo** di sidebar mengembalikan semua stok & keranjang ke awal

## 🛠️ Teknologi
- Python 3.9+
- Streamlit
- Pandas (tabel keranjang)
- Foto menu dari URL online (Unsplash/Wikimedia) — butuh koneksi internet untuk menampilkan gambar

## 📁 Struktur
```
kasir.py           # seluruh aplikasi (UI + logika)
requirements.txt   # daftar dependensi
README.md          # file ini
```
