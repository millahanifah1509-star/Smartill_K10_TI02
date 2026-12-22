import streamlit as st

# ==========================================
# 0. KONFIGURASI HALAMAN & CSS PINK CREAM
# ==========================================
st.set_page_config(
    page_title="Kantin TEMU RASA — Smartill",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #fffaf5 0%, #fff1f2 60%, #fef3e2 100%);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fbcfe8, #f9a8d4);
        border-right: 1px solid #f472b633;
    }
    [data-testid="stSidebar"] * { color: #831843 !important; }
    .hero-banner {
        background: linear-gradient(90deg, #f9a8d4, #ec4899, #f472b6, #fda4af);
        background-size: 300% 300%;
        animation: gradientMove 8s ease infinite;
        padding: 28px 32px; border-radius: 20px; margin-bottom: 20px;
        color: white; box-shadow: 0 10px 30px rgba(236,72,153,0.35);
        position: relative; overflow: hidden;
    }
    @keyframes gradientMove {
        0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%}
    }
    .hero-banner h1 {
        margin: 0; font-size: 2.4rem; font-weight: 900; color: white;
        text-shadow: 0 2px 10px rgba(131,24,67,0.3); letter-spacing: -0.5px;
    }
    .hero-banner p { margin: 8px 0 0 0; font-size: 1rem; color: #fff1f2 !important; }
    .hero-pill {
        display:inline-block; background: rgba(255,255,255,0.35);
        backdrop-filter: blur(10px); padding: 5px 12px; border-radius: 999px;
        font-size: 0.8rem; font-weight: 700; margin-top: 12px; margin-right: 6px; color: white;
    }
    .kpi-card {
        background: rgba(255,255,255,0.85); backdrop-filter: blur(12px);
        border: 1px solid #fbcfe8; border-radius: 18px;
        padding: 18px 20px; color: #831843;
        box-shadow: 0 6px 18px rgba(236,72,153,0.12);
        transition: transform 0.2s ease, box-shadow 0.2s ease; height: 130px;
    }
    .kpi-card:hover { transform: translateY(-4px); box-shadow: 0 12px 25px rgba(236,72,153,0.25); }
    .kpi-title { font-size: 0.78rem; color: #db2777; text-transform: uppercase; letter-spacing: 1px; font-weight: 700; }
    .kpi-value { font-size: 1.7rem; font-weight: 800; color: #831843; margin: 6px 0; }
    .kpi-badge {
        display: inline-block; font-size: 0.75rem; padding: 3px 10px;
        border-radius: 999px; background: #ec4899; color: white; font-weight: 700;
    }
    .kpi-badge.green { background: #f59e0b; }
    .kpi-badge.orange { background: #fb923c; }
    .kpi-badge.blue { background: #f472b6; }
    .total-box {
        background: linear-gradient(135deg, #f472b6, #ec4899);
        border-radius: 16px; padding: 16px 20px; margin: 14px 0;
        color: white; box-shadow: 0 8px 20px rgba(236,72,153,0.35); text-align: center;
    }
    .total-box div { color: white !important; }
    .stButton > button {
        border-radius: 12px !important; font-weight: 700 !important;
        border: none !important; transition: all 0.2s !important;
        background: #fbcfe8 !important; color: #831843 !important;
    }
    .stButton > button:hover { transform: scale(1.02); filter: brightness(1.05); }
    .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #ec4899, #f472b6) !important; color: white !important;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255,255,255,0.8) !important;
        border: 1px solid #fde68a66 !important;
        border-radius: 18px !important; backdrop-filter: blur(10px);
        box-shadow: 0 6px 18px rgba(219,39,119,0.08);
    }
    [data-testid="stImage"] img {
        height: 150px; object-fit: cover; border-radius: 14px;
    }
    .cream-box {
        background: #fff7e6; border: 1px solid #fde68a;
        border-radius: 14px; padding: 14px 16px; margin-bottom: 12px;
        color: #7c2d4e; box-shadow: 0 4px 12px rgba(245,158,11,0.12);
    }
    .cream-box b, .cream-box p { color: #7c2d4e !important; margin: 0 0 6px 0; }
    .cream-box .cream-title {
        font-weight: 800; color: #db2777 !important; margin-bottom: 6px;
    }
    .st-key-keranjang_box {
        background: linear-gradient(180deg, #fffaf0, #fff3d6) !important;
        border: 1px solid #fde68a !important;
    }
    h1, h2, h3 { color: #831843 !important; }
    label, p { color: #7c2d4e !important; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 1. CLASS PRODUK & INHERITANCE
# ==========================================
class Produk:
    def __init__(self, nama, harga, stok, ikon="📦", foto="", kategori="Makanan"):
        self.nama = nama
        self.harga = harga
        self.stok = stok
        self.ikon = ikon
        self.foto = foto
        self.kategori = kategori
    def kurangi_stok(self, jumlah):
        if jumlah <= self.stok:
            self.stok -= jumlah
            return True
        return False
    def get_harga_akhir(self):
        return self.harga

class ProdukDiskon(Produk):
    def __init__(self, nama, harga, stok, persen_diskon, ikon="🏷️", foto="", kategori="Makanan"):
        super().__init__(nama, harga, stok, ikon, foto, kategori)
        self.persen_diskon = persen_diskon
    def get_harga_akhir(self):
        return int(self.harga - (self.harga * self.persen_diskon / 100))

# ==========================================
# 2. CLASS KERANJANG
# ==========================================
class Keranjang:
    def __init__(self):
        self.items = []
    def tambah_item(self, produk, jumlah):
        for item in self.items:
            if item["produk"].nama == produk.nama:
                item["jumlah"] += jumlah
                return
        self.items.append({"produk": produk, "jumlah": jumlah})
    def hitung_subtotal(self):
        return sum(item["produk"].get_harga_akhir() * item["jumlah"] for item in self.items)
    def hitung_total_akhir(self, batas_diskon=50000, persen_diskon=10):
        subtotal = self.hitung_subtotal()
        diskon = int(subtotal * (persen_diskon / 100)) if subtotal >= batas_diskon else 0
        return subtotal, diskon, subtotal - diskon

# ==========================================
# 3. SESSION STATE - 12 MENU KANTIN
# ==========================================
if "katalog" not in st.session_state:
    st.session_state.katalog = {
        # MAKANAN
        "P01": Produk("Nasi Uduk Telur", 12000, 20, "🍚",
                      "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=600", "Makanan"),
        "P02": ProdukDiskon("Ayam Geprek Sambal Bawang", 15000, 15, 10, "🍗",
                            "https://images.unsplash.com/photo-1562967914-608f82629710?w=600", "Makanan"),
        "P03": Produk("Mie Goreng Telur", 12000, 18, "🍜",
                      "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600", "Makanan"),
        "P04": Produk("Bakso Sapi Komplit", 15000, 12, "🍲",
                      "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=600", "Makanan"),
        "P05": ProdukDiskon("Nasi Goreng Spesial", 15000, 14, 15, "🍛",
                            "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600", "Makanan"),
        # MINUMAN
        "P06": Produk("Es Teh Manis", 5000, 30, "🧊",
                      "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=600", "Minuman"),
        "P07": Produk("Es Jeruk Peras", 7000, 25, "🍊",
                      "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=600", "Minuman"),
        "P08": ProdukDiskon("Jus Alpukat Coklat", 12000, 10, 10, "🥑",
                      "https://upload.wikimedia.org/wikipedia/commons/9/95/IndonesianFood_JusAlpokat.JPG", "Minuman"),
        "P09": Produk("Es Kopi Susu Gula Aren", 10000, 16, "🧋",
                      "https://images.unsplash.com/photo-1517701604599-bb29b565090c?w=600", "Minuman"),
        # CAMILAN
        "P10": Produk("Pisang Goreng Coklat Keju", 8000, 15, "🍌",
                      "https://images.unsplash.com/photo-1484723091739-30a097e8f929?w=600", "Camilan"),
        "P11": ProdukDiskon("Risol Mayo", 5000, 20, 20, "🥟",
                            "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600", "Camilan"),
        "P12": Produk("Kentang Goreng", 10000, 12, "🍟",
                      "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=600", "Camilan"),
    }
if "keranjang" not in st.session_state:
    st.session_state.keranjang = Keranjang()

# ==========================================
# 4. SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='text-align:center; font-size:1.8rem;'>🌸 KANTIN TEMU RASA</h2><p style='text-align:center; color:#9d174d;'>Smarttill • Kasir Kantin</p>", unsafe_allow_html=True)
    st.divider()
    st.markdown("""
    <div class="cream-box">
        <p class="cream-title">🎁 Promo Hari Ini</p>
        <p><b>Diskon 10% OTOMATIS</b><br>Belanja minimal <b>Rp 50.000</b></p>
    </div>
    """, unsafe_allow_html=True)
    stok_kritis = [p for p in st.session_state.katalog.values() if p.stok <= 2]
    isi_stok = ""
    if stok_kritis:
        for p in stok_kritis:
            isi_stok += f"<p>⚠️ {p.ikon} <b>{p.nama}</b> sisa <b>{p.stok}</b></p>"
    else:
        isi_stok = "<p>✅ Semua stok aman</p>"
    st.markdown(f"""
    <div class="cream-box">
        <p class="cream-title">📊 Stok Gudang</p>
        {isi_stok}
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    st.caption("💡 Tips: Cari menu di kolom kiri, pilih Qty, masukkan ke keranjang.")
    if st.button("🔄 Reset Data Demo", use_container_width=True):
        del st.session_state.katalog
        del st.session_state.keranjang
        st.rerun()

# ==========================================
# 5. BANNER + KPI
# ==========================================
st.markdown("""
<div class="hero-banner">
    <h1>🌸 KANTIN TEMU RASA</h1>
    <p>Kasir Kantin Digital • Makanan, Minuman & Camilan • Diskon Real-Time • Struk Instan</p>
    <span class="hero-pill">🔥 PROMO 10% • Min. Rp 50rb</span>
    <span class="hero-pill">🍚 12 Menu Kantin</span>
    <span class="hero-pill">⚡ Tanpa Antre Lama</span>
</div>
""", unsafe_allow_html=True)

subtotal_now, diskon_now, total_now = st.session_state.keranjang.hitung_total_akhir()
total_pcs = sum(i["jumlah"] for i in st.session_state.keranjang.items)
promo_aktif = sum(1 for p in st.session_state.katalog.values() if isinstance(p, ProdukDiskon))

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="kpi-card"><div class="kpi-title">📦 Katalog Menu</div><div class="kpi-value">{len(st.session_state.katalog)} Item</div><span class="kpi-badge blue">{promo_aktif} Menu Promo</span></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="kpi-card"><div class="kpi-title">🛍️ Keranjang</div><div class="kpi-value">{total_pcs} Pcs</div><span class="kpi-badge orange">{len(st.session_state.keranjang.items)} Jenis Menu</span></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-title">🏷️ Kamu Hemat</div><div class="kpi-value">Rp {diskon_now:,}</div><span class="kpi-badge">Promo ≥ Rp 50rb</span></div>', unsafe_allow_html=True)
with k4:
    st.markdown(f'<div class="kpi-card"><div class="kpi-title">💳 Total Tagihan</div><div class="kpi-value" style="color:#db2777;">Rp {total_now:,}</div><span class="kpi-badge green">Siap Bayar ✅</span></div>', unsafe_allow_html=True)

st.write("")

# ==========================================
# 6. AREA UTAMA
# ==========================================
kolom_kiri, kolom_kanan = st.columns([1.25, 1], gap="large")

with kolom_kiri:
    with st.container(border=True):
        st.subheader("🔍 1. Katalog & Pencarian Menu")
        kata_kunci = st.text_input("Cari menu:", placeholder="🔎 Ketik nasi, es teh, risol...", label_visibility="collapsed")
        kategori_pilih = st.radio("Kategori:", ["Semua", "Makanan", "Minuman", "Camilan"], horizontal=True)
        menu_tampil = [(kode, p) for kode, p in st.session_state.katalog.items()
                       if kata_kunci.lower() in p.nama.lower()
                       and (kategori_pilih == "Semua" or p.kategori == kategori_pilih)]
        if menu_tampil:
            for i in range(0, len(menu_tampil), 3):
                cols = st.columns(3)
                for col, (kode, produk) in zip(cols, menu_tampil[i:i+3]):
                    with col:
                        with st.container(border=True):
                            try:
                                st.image(produk.foto, use_container_width=True)
                            except:
                                st.markdown(f"<p style='text-align:center; font-size:3rem;'>{produk.ikon}</p>", unsafe_allow_html=True)
                            st.markdown(f"**{produk.ikon} {produk.nama}**")
                            st.caption(produk.kategori)
                            if isinstance(produk, ProdukDiskon):
                                st.markdown(f"~~Rp {produk.harga:,}~~ 🔥 **-{produk.persen_diskon}%**")
                            st.markdown(f"**Rp {produk.get_harga_akhir():,}**")
                            st.caption(f"{'🔴' if produk.stok <= 2 else '🟢'} Sisa stok: {produk.stok}")
        else:
            st.warning("Menu tidak ditemukan 😢 Coba kata lain.")

    with st.container(border=True):
        st.subheader("➕ 2. Tambah Pesanan")
        pilihan_produk = {f"{p.ikon} {kode} - {p.nama} | Rp {p.get_harga_akhir():,} (Sisa: {p.stok})": kode for kode, p in st.session_state.katalog.items()}
        c1, c2 = st.columns([3, 1])
        with c1:
            label_terpilih = st.selectbox("Pilih Menu:", list(pilihan_produk.keys()))
        with c2:
            jumlah_beli = st.number_input("Qty:", min_value=1, step=1, value=1)
        if st.button("🛒 Masukkan ke Keranjang", use_container_width=True, type="primary"):
            kode_terpilih = pilihan_produk[label_terpilih]
            produk_obj = st.session_state.katalog[kode_terpilih]
            sudah = sum(i["jumlah"] for i in st.session_state.keranjang.items if i["produk"].nama == produk_obj.nama)
            if produk_obj.stok >= (jumlah_beli + sudah):
                st.session_state.keranjang.tambah_item(produk_obj, jumlah_beli)
                st.toast(f"✅ {produk_obj.nama} masuk keranjang!", icon="🛒")
                st.rerun()
            else:
                st.error(f"Stok {produk_obj.nama} tidak cukup! Sisa: {produk_obj.stok}")

with kolom_kanan:
    with st.container(border=True, key="keranjang_box"):
        st.subheader("🧾 3. Keranjang & Pembayaran")
        if st.session_state.keranjang.items:
            tabel = []
            for item in st.session_state.keranjang.items:
                p, jml = item["produk"], item["jumlah"]
                tabel.append({"Menu": f"{p.ikon} {p.nama}", "Harga": f"Rp {p.get_harga_akhir():,}", "Qty": jml, "Subtotal": f"Rp {p.get_harga_akhir()*jml:,}"})
            st.dataframe(tabel, use_container_width=True, hide_index=True)
            batas = 50000
            if subtotal_now < batas:
                st.progress(min(subtotal_now/batas, 1.0), text=f"Tambah **Rp {batas-subtotal_now:,}** lagi untuk Diskon 10%! 🎁")
            else:
                st.progress(1.0, text="🎉 Diskon 10% AKTIF!")
            st.markdown(f"""
            <div class="total-box">
                <div style="font-size:0.9rem; opacity:0.9;">Subtotal Rp {subtotal_now:,} • Diskon -Rp {diskon_now:,}</div>
                <div style="font-size:1.7rem; font-weight:900; margin-top:4px;">TOTAL: Rp {total_now:,}</div>
                <div style="font-size:0.8rem; opacity:0.85;">💳 Siap dibayar</div>
            </div>
            """, unsafe_allow_html=True)
            uang_bayar = st.number_input("💵 Uang Tunai (Rp):", min_value=0, step=5000, value=0)
            btn1, btn2 = st.columns([2, 1])
            with btn1:
                tombol_bayar = st.button("💳 Bayar & Cetak Struk", use_container_width=True, type="primary")
            with btn2:
                if st.button("🗑️ Batal", use_container_width=True):
                    st.session_state.keranjang = Keranjang()
                    st.rerun()
            if tombol_bayar:
                if uang_bayar < total_now:
                    st.error(f"❌ Uang kurang **Rp {total_now-uang_bayar:,}**!")
                else:
                    kembalian = uang_bayar - total_now
                    peringatan = []
                    for item in st.session_state.keranjang.items:
                        item["produk"].kurangi_stok(item["jumlah"])
                        if item["produk"].stok <= 2:
                            peringatan.append(f"⚠️ Stok **{item['produk'].nama}** kritis! Sisa: {item['produk'].stok}")
                    baris = ["="*42, "       🌸 KANTIN TEMU RASA 🌸", "="*42]
                    for item in st.session_state.keranjang.items:
                        p, jml = item["produk"], item["jumlah"]
                        baris.append(f"{p.nama:<22} x{jml:<3} Rp {p.get_harga_akhir()*jml:>9,}")
                    baris.extend(["-"*42, f"{'Subtotal':<27} Rp {subtotal_now:>9,}", f"{'Diskon (10%)':<27} Rp {diskon_now:>9,}", f"{'TOTAL BAYAR':<27} Rp {total_now:>9,}", f"{'Tunai':<27} Rp {uang_bayar:>9,}", f"{'Kembalian':<27} Rp {kembalian:>9,}", "="*42, "     Terima Kasih! Datang Lagi Ya! 🌸"])
                    st.balloons()
                    st.success("✅ Transaksi Berhasil! Struk dicetak & stok diperbarui.")
                    st.code("\n".join(baris), language="text")
                    for w in peringatan:
                        st.warning(w)
                    st.session_state.keranjang = Keranjang()
        else:
            st.info("🛍️ Keranjang masih kosong. Pilih menu di kiri dulu yuk!")
            st.markdown("<p style='text-align:center; font-size:2rem;'>🍚🧊🍟</p>", unsafe_allow_html=True)
