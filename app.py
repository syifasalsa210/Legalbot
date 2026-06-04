import streamlit as st
import time
import re

# Set Page Config
st.set_page_config(
    page_title="LegalBot Indonesia",
    page_icon="⚖️",
    layout="wide"
)


# CSS 
st.markdown("""
<style>
    /* Desain Banner Utama dengan Gradasi Dinamis */
    .hero-banner {
        background: linear-gradient(135deg, #1e3a8a, #0f172a);
        padding: 35px;
        border-radius: 16px;
        margin-bottom: 25px;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
    }
    
    /* Memaksa teks di dalam Banner Biru untuk SELALU TERANG (Putih) */
    .hero-banner h1, 
    .hero-banner h2, 
    .hero-banner h3, 
    .hero-banner h4, 
    .hero-banner p {
        color: #ffffff !important;
    }
    
    .badge {
        background-color: rgba(255, 255, 255, 0.2);
        color: #ffffff !important;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: 600;
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Kotak Disclaimer Adaptif */
    .disclaimer-box {
        background-color: rgba(245, 158, 11, 0.1);
        color: inherit;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #d97706;
        margin-top: 30px;
    }
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:
    st.title("⚖️ LegalBot Indonesia")
    st.caption("Asisten Hukum Digital")
    st.divider()
    
    # Kategori ini sekarang terintegrasi aktif dengan mesin pencari jawaban
    category = st.selectbox(
        "📂 Fokus Kategori Hukum",
        ["Semua Kategori", "Pidana", "Perdata", "Ketenagakerjaan", "Keluarga", "Perlindungan Konsumen"]
    )
    
    if st.button("🗑️ Hapus Riwayat Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("quick_query", None)
        st.rerun()

# HERO SECTION
st.markdown("""
<div class="hero-banner">
    <span class="badge">⚖️ Edukasi Hukum</span>
    <h1 style="margin-top: 15px; font-weight: 700; font-size: 2.5rem;">LegalBot Indonesia</h1>
    <p style="font-size: 1.1rem; opacity: 0.9; margin-top: 5px;">
        Asisten Konsultasi Hukum Dasar Indonesia berbasis AI. 
        Temukan informasi pasal, langkah hukum awal, dan ringkasan masalah secara instan.
    </p>
</div>
""", unsafe_allow_html=True)

# SMART KNOWLEDGE BASE WITH CATEGORY AWARENESS
def get_smart_legal_response(question, selected_category):
    q = question.lower()
    
    # 1. BLOK KATEGORI: PIDANA
    if selected_category == "Pidana" or "pidana" in q:
        if "bunuh" in q or "pembunuhan" in q:
            return """### 📝 Ringkasan Analisis Masalah
Tindak pidana kejahatan terhadap nyawa orang lain (Pembunuhan).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **Pasal 338 KUHP (Pembunuhan Biasa):** Ancaman pidana penjara paling lama 15 tahun.
* **Pasal 340 KUHP (Pembunuhan Berencana):** Ancaman hukuman mati, penjara seumur hidup, atau maksimal 20 tahun.

### 🛡️ Langkah Hukum / Prosedur Penyelesaian
1. **Laporan Segera:** Saksi atau keluarga korban wajib segera melapor ke Polres/Polsek terdekat melalui SPKT.
2. **Olah TKP & Visum:** Pihak kepolisian akan mengamankan Tempat Kejadian Perkara (TKP) dan melakukan *Visum et Repertum* / Otopsi.
3. **Proses Hukum:** Kasus ini merupakan delik biasa, proses hukum tetap berjalan meskipun ada perdamaian.
"""
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🏛️ Pengantar Hukum Pidana
Hukum Pidana mengatur tentang perbuatan yang dilarang oleh undang-undang demi kepentingan umum, disertai sanksi berupa pidana badan (penjara) atau denda.
* **Asas Utama:** Asas Legalitas (Pasal 1 ayat 1 KUHP) – Tidak ada pidana tanpa aturan undang-undang yang mendahuluinya.
* **Contoh Kasus:** Pembunuhan, Pencurian, Penganiayaan, Pencemaran Nama Baik, UU ITE.
"""

    # 2. BLOK KATEGORI: PERDATA
    elif selected_category == "Perdata" or "perdata" in q:
        if "kontrak" in q or "perjanjian" in q or "wanprestasi" in q or "utang" in q or "piutang" in q:
            return """### 📝 Ringkasan Analisis Masalah
Perselisihan hubungan hukum privat/perjanjian (Wanprestasi / Ingkar Janji / Utang Piutang).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **Pasal 1338 KUHPerdata:** Semua perjanjian yang dibuat secara sah berlaku sebagai undang-undang bagi mereka yang membuatnya.
* **Pasal 1243 KUHPerdata:** Tuntutan ganti rugi baru bisa diajukan jika debitur dinyatakan lalai setelah diberikan somasi.

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
1. **Tinjau Dokumen:** Periksa kembali klausul kesepakatan tertulis dan bukti transaksi yang sah.
2. **Kirim Somasi:** Berikan Surat Teguran (Somasi) resmi 1-3 kali kepada pihak terkait untuk memenuhi kewajibannya.
3. **Gugatan Perdata:** Jika somasi diabaikan, ajukan Gugatan Wanprestasi atau Perbuatan Melawan Hukum (PMH) ke Pengadilan Negeri.
"""
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🏛️ Pengantar Hukum Perdata
Hukum Perdata mengatur hubungan hukum antar individu atau badan hukum privat. Tujuannya adalah pemulihan hak atau ganti rugi keperdataan.
* **Fokus Utama:** Hukum Orang/Keluarga, Hukum Benda, Hukum Perikatan (Perjanjian/Utang).
* **Contoh Kasus:** Wanprestasi kontrak, Sengketa Tanah, Utang Piutang, Perbuatan Melawan Hukum (PMH).
"""

    # 3. BLOK KATEGORI: KETENAGAKERJAAN
    elif selected_category == "Ketenagakerjaan" or "kerja" in q or "phk" in q:
        if "phk" in q or "dipecat" in q or "pesangon" in q:
            return """### 📝 Ringkasan Analisis Masalah
Pemutusan Hubungan Kerja (PHK) sepihak atau perselisihan hak ketenagakerjaan.

### ⚖️ Dasar Hukum / Regulasi Terkait
* **UU No. 6 Tahun 2023 (UU Cipta Kerja)** rumpun Ketenagakerjaan.
* **Peraturan Pemerintah (PP) No. 35 Tahun 2021** tentang Perjanjian Kerja Waktu Tertentu, Alih Daya, Waktu Kerja dan Waktu Istirahat, serta PHK.

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
1. **Minta Surat Resmi:** Pastikan ada alasan PHK tertulis yang jelas dari pihak perusahaan.
2. **Hitung Hak Pesangon:** Kalkulasikan uang pesangon, uang penghargaan masa kerja, dan uang penggantian hak sesuai aturan PP 35/2021.
3. **Perundingan Bipartit:** Lakukan musyawarah internal antara pekerja dan pengusaha (waktu maksimal 30 hari).
4. **Disnaker:** Jika Bipartit gagal, daftarkan perselisihan ke Dinas Ketenagakerjaan setempat untuk proses Mediasi Tripartit.
"""
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 💼 Pengantar Hukum Ketenagakerjaan
Hukum yang mengatur hubungan antara pekerja/buruh dengan pengusaha, termasuk mengenai hak, kewajiban, upah, jam kerja, jaminan sosial, hingga pemutusan hubungan kerja.
* **Aturan Pokok:** UU Ketenagakerjaan & Perubahan UU Cipta Kerja beserta Peraturan Pemerintah turunannya.
* **Contoh Kasus:** Pemotongan upah sepihak, lembur tak dibayar, PHK tanpa pesangon, perselisihan kontrak PKWT/PKWTT.
"""

    # 4. BLOK KATEGORI: KELUARGA
    elif selected_category == "Keluarga" or "keluarga" in q or "nikah" in q:
        if "cerai" in q or "perceraian" in q or "gugat" in q:
            return """### 📝 Ringkasan Analisis Masalah
Prosedur pengakhiran ikatan perkawinan (Perceraian/Gugat Cerai).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **UU No. 1 Tahun 1974 tentang Perkawinan** (telah diubah dengan UU No. 16 Tahun 2019).
* **Kompilasi Hukum Islam (KHI)** bagi beragama Islam.

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
1. **Lengkapi Berkas Utama:** Siapkan Buku Nikah/Akta Perkawinan asli, KTP, KK, dan Akta Kelahiran Anak (jika menuntut hak asuh).
2. **Tentukan Wilayah Pengadilan:** 
   * Bagi Muslim: Ajukan ke Pengadilan Agama (PA) tempat kediaman pihak istri.
   * Bagi Non-Muslim: Ajukan ke Pengadilan Negeri (PN).
3. **Tahap Mediasi:** Pengadilan wajib melakukan upaya mediasi damai pada sidang pertama yang harus dihadiri kedua belah pihak.
"""
        elif "waris" in q or "harta" in q:
            return """### 📝 Ringkasan Analisis Masalah
Pembagian harta peninggalan keluarga atau sengketa ahli waris.

### ⚖️ Dasar Hukum / Regulasi Terkait
* Hukum Waris Islam (KHI) atau Kitab Undang-Undang Hukum Perdata (KUHPerdata) untuk Non-Muslim.

### 🛡️ Langkah Awal:
1. Susun Surat Keterangan Ahli Waris (SKAW) lewat Kelurahan/Kecamatan atau Notaris.
2. Inventarisasi aset dan utang pewaris secara transparan.
3. Lakukan musyawarah kekeluargaan sebelum menempuh jalur gugatan pengadilan.
"""
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🏠 Pengantar Hukum Keluarga
Hukum yang mengatur aspek hubungan hukum sedarah, ikatan perkawinan, kekerabatan, serta dampaknya terhadap harta benda.
* **Ruang Lingkup:** Perkawinan, Perceraian, Hak Asuh Anak, Harta Gana-Gini, Pengangkatan Anak (Adopsi), dan Perwalian.
"""

    # 5. BLOK KATEGORI: PERLINDUNGAN KONSUMEN
    elif selected_category == "Perlindungan Konsumen" or "konsumen" in q or "beli" in q:
        if "pinjol" in q or "online" in q or "dana" in q:
            return """### 📝 Ringkasan Analisis Masalah
Kerugian perlindungan konsumen jasa keuangan digital / Pinjaman Online (Pinjol).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **UU No. 8 Tahun 1999 tentang Perlindungan Konsumen**.
* **Peraturan Otoritas Jasa Keuangan (POJK)** terkait perlindungan konsumen sektor jasa keuangan.

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
1. **Verifikasi OJK:** Pastikan status aplikasi. Jika tidak berizin OJK, maka itu adalah pinjol ilegal.
2. **Kumpulkan Bukti:** Simpan bukti transfer, kontrak pinjaman, dan rekaman intimidasi/teror jika ada.
3. **Pengaduan Resmi:** Laporkan ke Kontak OJK 157 atau gunakan portal AFPI (Asosiasi Fintech Pendanaan Bersama Indonesia).
4. **Laporan Pidana:** Jika terjadi penyebaran data pribadi atau pengancaman, laporkan ke Siber Polda/Polres setempat atas pelanggaran UU ITE.
"""
        elif "cacat" in q or "rusak" in q or "toko" in q or "garansi" in q:
            return """### 📝 Ringkasan Analisis Masalah
Kerugian akibat barang cacat produksi atau wanprestasi pelaku usaha dagang.

### ⚖️ Dasar Hukum: Pasal 4 & Pasal 19 UU No. 8 Tahu 1999 (UUPK).
* Konsumen berhak atas kompensasi, ganti rugi dan/atau penggantian apabila barang/jasa yang diterima tidak sesuai dengan perjanjian atau tidak sebagaimana mestinya.

### 🛡️ Langkah Tindakan:
1. Ajukan komplain resmi ke layanan pelanggan (*Customer Service*) pelaku usaha dengan melampirkan video unboxing/bukti pembelian.
2. Jika diabaikan, Anda dapat mengadukan perkara ini ke **BPSK (Badan Penyelesaian Sengketa Konsumen)** setempat untuk diselesaikan via mediasi atau arbitrase gratis.
"""
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🛍️ Pengantar Hukum Perlindungan Konsumen
Rumpun hukum yang mengatur hak konsumen dan kewajiban pelaku usaha untuk menjamin kepastian hukum, transparansi informasi, serta keamanan konsumsi produk/jasa.
* **Hak Utama Konsumen:** Hak atas kenyamanan, keselamatan, informasi yang benar, serta hak untuk didengar pendapat dan keluhannya.
"""

    # 6. KONDISI KATA KUNCI JIKA PILIHANNYA "SEMUA KATEGORI" (Kamus Umum)
    rules = {
        "phk": ["phk", "dipecat", "pesangon"],
        "penipuan": ["penipuan", "tertipu", "ditipu", "scam"],
        "perceraian": ["cerai", "perceraian", "gugat cerai"],
        "warisan": ["waris", "warisan", "ahli waris"],
        "pinjol": ["pinjol", "pinjaman online", "debt collector"],
        "kdrt": ["kdrt", "kekerasan rumah tangga", "dianiaya"]
    }
    
    # Memicu rekursi otomatis ke kategori yang tepat jika kata kuncinya cocok di "Semua Kategori"
    if any(kw in q for kw in rules["phk"]): return get_smart_legal_response(question, "Ketenagakerjaan")
    if any(kw in q for kw in rules["penipuan"]): return get_smart_legal_response(question, "Pidana")
    if any(kw in q for kw in rules["perceraian"]): return get_smart_legal_response(question, "Keluarga")
    if any(kw in q for kw in rules["warisan"]): return get_smart_legal_response(question, "Keluarga")
    if any(kw in q for kw in rules["pinjol"]): return get_smart_legal_response(question, "Perlindungan Konsumen")
    if any(kw in q for kw in rules["kdrt"]): return get_smart_legal_response(question, "Pidana")

    # Default Fallback Response
    return f"""### 🔍 Analisis Awal Kasus
Sistem menerima pertanyaan Anda mengenai: *"{question}"* pada fokus **{selected_category}**.

### ⚠️ Informasi Spesifik Belum Ditemukan
Silakan gunakan istilah hukum Indonesia yang lebih terfokus, atau pilih kategori di menu samping kiri yang paling relevan dengan masalah Anda agar sistem dapat memberikan rujukan pasal yang tepat.
"""
def get_smart_legal_response(question, selected_category):
    q = question.lower()
    
    # 1. LOGIKA KHUSUS JIKA USER MEMILIH KATEGORI "PIDANA"
    if selected_category == "Pidana" or "pidana" in q:
        if "bunuh" in q or "pembunuhan" in q:
            return """### 📝 Ringkasan Analisis Masalah
Anda menanyakan mengenai tindak pidana penghilangan nyawa orang lain (Pembunuhan).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **Pasal 338 KUHP (Pembunuhan Biasa):** Diancam dengan pidana penjara paling lama 15 tahun.
* **Pasal 340 KUHP (Pembunuhan Berencana):** Diancam dengan pidana mati, penjara seumur hidup, atau penjara waktu tertentu (paling lama 20 tahun).

### 🛡️ Langkah Hukum / Prosedur Penyelesaian
1. **Laporan Segera:** Jika mengetahui kejadian tersebut, saksi atau keluarga korban wajib segera melapor ke Polres/Polsek terdekat melalui SPKT.
2. **Olah TKP & Visum:** Pihak kepolisian akan mengamankan Tempat Kejadian Perkara (TKP) dan melakukan *Visum et Repertum* / Otopsi melalui tim medis forensik sebagai bukti utama.
3. **Proses Hukum:** Kasus pidana seperti ini merupakan delik biasa (bukan delik aduan), sehingga polisi akan terus memproses perkara meskipun ada perdamaian antar keluarga.

***
*💡 **Disclaimer:** Tanggapan ini diproses secara otomatis untuk edukasi awal dan tidak menggantikan analisis mendalam dari Advokat resmi.*"""
        
        # Jika pidana secara umum
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🏛️ Pengantar Hukum Pidana
Hukum Pidana adalah bagian dari hukum publik yang mengatur tentang pelanggaran dan kejahatan terhadap kepentingan umum, serta memuat ancaman sanksi (punitif) berupa pidana badan atau denda bagi pelanggarnya.

### ⚖️ Asas Utama Hukum Pidana Indonesia
* **Asas Legalitas (Pasal 1 ayat 1 KUHP):** Tiada suatu perbuatan dapat dipidana kecuali atas kekuatan aturan pidana dalam perundang-undangan yang telah ada sebelum perbuatan dilakukan.
* **Asas Praduga Tak Bersalah:** Seseorang wajib dianggap tidak bersalah sampai ada putusan pengadilan yang berkekuatan hukum tetap (*inkracht*).

### 📋 Contoh Kasus Rumpun Pidana:
Pembunuhan (338/340 KUHP), Pencurian (362 KUHP), Penipuan (378 KUHP), Penganiayaan (351 KUHP), dan Transaksi Elektronik Ilegal (UU ITE).
"""

    # 2. LOGIKA KHUSUS JIKA USER MEMILIH KATEGORI "PERDATA"
    if selected_category == "Perdata" or "perdata" in q:
        if "kontrak" in q or "perjanjian" in q or "janji" in q or "wanprestasi" in q or "utang" in q:
            return """### 📝 Ringkasan Analisis Masalah
Anda menanyakan mengenai perselisihan hubungan hukum privat/perjanjian (Wanprestasi / Ingkar Janji).

### ⚖️ Dasar Hukum / Regulasi Terkait
* **Pasal 1338 KUHPerdata:** Semua persetujuan yang dibuat secara sah berlaku sebagai undang-undang bagi mereka yang membuatnya.
* **Pasal 1243 KUHPerdata:** Tuntutan atas ganti rugi, biaya, dan bunga mulai diwajibkan jika debitur dinyatakan lalai setelah diberikan somasi.

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
1. **Pelajari Kontrak:** Tinjau kembali klausul dalam dokumen perjanjian tertulis (termasuk kekuatan materai jika ada).
2. **Kirimkan Somasi:** Berikan surat teguran resmi (somasi) sebanyak 1 sampai 3 kali kepada pihak yang ingkar janji untuk memenuhi kewajibannya.
3. **Jalur Non-Litigasi:** Utamakan musyawarah, mediasi, atau negosiasi ulang kontrak.
4. **Gugatan Perdata:** Jika buntu, ajukan Gugatan Wanprestasi atau Gugatan Perbuatan Melawan Hukum (PMH) ke Pengadilan Negeri setempat.

***
*💡 **Disclaimer:** Tanggapan ini diproses secara otomatis untuk edukasi awal dan tidak menggantikan analisis mendalam dari Advokat resmi.*"""
        
        # Jika perdata secara umum
        elif "apa" in q or "tentang" in q or len(q) < 25:
            return """### 🏛️ Pengantar Hukum Perdata
Hukum Perdata (Hukum Privat) adalah ketentuan yang mengatur hak-hak dan kepentingan antar individu/badan hukum dalam masyarakat. Fokusnya adalah pemulihan hak kerugian (bukan hukuman penjara).

### ⚖️ Pengelompokan Utama Hubungan Perdata
* **Hukum Orang & Keluarga:** Mengatur perkawinan, perceraian, hak asuh anak.
* **Hukum Benda & Waris:** Mengatur kepemilikan aset dan pembagian harta peninggalan.
* **Hukum Perikatan:** Mengatur tentang perjanjian, jual-beli, sewa-menyewa, dan utang-piutang.

### 📋 Cara Penyelesaian Kasus Perdata:
Diselesaikan melalui Gugatan Mandiri/melalui Kuasa Hukum ke Pengadilan Negeri, atau melalui jalur alternatif arbitrase (musyawarah).
"""

    # 3. KATA KUNCI TOPIK POPULER JIKA PILIHANNYA "SEMUA KATEGORI"
    rules = {
        "phk": {
            "keywords": ["phk", "dipecat", "pemutusan hubungan kerja", "pesangon", "kerja berhenti"],
            "pasal": "UU No. 6 Tahun 2023 (UU Cipta Kerja) & Peraturan Pemerintah No. 35 Tahun 2021.",
            "ringkasan": "Pemutusan Hubungan Kerja (PHK) yang melibatkan berakhirnya hak dan kewajiban kerja antara pekerja dan pengusaha.",
            "langkah": [
                "Pastikan alasan PHK jelas dan minta surat PHK resmi tertulis.",
                "Hitung komponen hak Anda (Uang Pesangon, Uang Penghargaan Masa Kerja, Uang Penggantian Hak) sesuai PP 35/2021.",
                "Lakukan perundingan Bipartit (musyawarah) terlebih dahulu dengan perusahaan.",
                "Jika gagal, buat pengaduan ke Dinas Ketenagakerjaan (Disnaker) setempat untuk mediasi Tripartit."
            ]
        },
        "penipuan": {
            "keywords": ["penipuan", "tertipu", "ditipu", "scam", "palsu", "uang dilarikan"],
            "pasal": "Pasal 378 KUHP (Tindak Pidana Penipuan) atau Pasal 28 ayat (1) UU ITE (jika online).",
            "ringkasan": "Tindakan menguntungkan diri sendiri secara melawan hukum dengan memakai nama palsu, martabat palsu, tipu muslihat, atau rangkaian kebohongan.",
            "langkah": [
                "Kumpulkan semua bukti transaksi (bukti transfer, rekening koran).",
                "Simpan semua tangkapan layar (screenshot) percakapan atau akun pelaku.",
                "Datangi Kepolisian Sektor (Polsek) atau Kepolisian Resor (Polres) terdekat di bagian SPKT.",
                "Minta surat tanda penerimaan laporan (STPL) sebagai bukti aduan."
            ]
        },
        "perceraian": {
            "keywords": ["cerai", "perceraian", "gugat cerai", "talak", "pisah"],
            "pasal": "UU No. 1 Tahun 1974 tentang Perkawinan dan Kompilasi Hukum Islam (KHI) bagi muslim.",
            "ringkasan": "Putusnya ikatan perkawinan yang sah yang harus diputuskan melalui sidang pengadilan berdasarkan alasan-alasan yang cukup.",
            "langkah": [
                "Siapkan dokumen wajib: Buku Nikah/Akta Perkawinan asli, KTP, Akta Kelahiran Anak, dan Kartu Keluarga.",
                "Susun surat gugatan/permohonan cerai beserta alasan yang jelas dan sah secara hukum.",
                "Daftarkan ke Pengadilan Agama (bagi Muslim) atau Pengadilan Negeri (bagi Non-Muslim) sesuai wilayah hukum.",
                "Ikuti tahapan wajib Mediasi di pengadilan sebelum masuk ke pokok perkara."
            ]
        },
        "warisan": {
            "keywords": ["waris", "warisan", "harta peninggalan", "ahli waris"],
            "pasal": "Hukum Waris Islam (KHI) bagi muslim, atau Kitab Undang-Undang Hukum Perdata (KUHPer) bagi non-muslim.",
            "ringkasan": "Pengurusan pemindahan hak kepemilikan harta peninggalan dari pewaris kepada ahli waris yang sah.",
            "langkah": [
                "Buat Surat Keterangan Ahli Waris (SKAW) yang disahkan oleh pejabat berwenang (RT/RW/Kelurahan atau Notaris).",
                "Inventarisir seluruh daftar aset peninggalan (tanah, bangunan, tabungan, hutang).",
                "Utamakan musyawarah mufakat kekeluargaan untuk pembagian porsi waris.",
                "Jika terjadi sengketa, ajukan gugatan pembagian waris ke Pengadilan yang berwenang."
            ]
        },
        "pinjol": {
            "keywords": ["pinjol", "pinjaman online", "ojk", "dc", "debt collector", "bunga tinggi"],
            "pasal": "Peraturan Otoritas Jasa Keuangan (POJK) mengenai Layanan Pendanaan Bersama Berbasis Teknologi Informasi.",
            "ringkasan": "Permasalahan terkait pinjaman dana daring, baik menyangkut legalitas penyedia maupun etika penagihan (intimidasi).",
            "langkah": [
                "Cek legalitas aplikasi di web resmi OJK. Jika tidak terdaftar, itu adalah pinjol ilegal.",
                "Jika ada ancaman sebar data pribadi, segera laporkan ke pihak kepolisian atas pelanggaran hak privasi/UU ITE.",
                "Gunakan kanal aduan resmi Kontak OJK 157 atau WhatsApp (081157157157).",
                "Jangan pernah gali lubang tutup lubang dengan meminjam ke aplikasi ilegal lain."
            ]
        },
        "kdrt": {
            "keywords": ["kdrt", "kekerasan rumah tangga", "dipukul suami", "dianiaya", "kekerasan fisik"],
            "pasal": "UU No. 23 Tahun 2004 tentang Penghapusan Kekerasan Dalam Rumah Tangga (UU PKDRT).",
            "ringkasan": "Setiap perbuatan terhadap seseorang terutama perempuan, yang berakibat timbulnya kesengsaraan atau penderitaan secara fisik, seksual, psikologis, atau penelantaran rumah tangga.",
            "langkah": [
                "Utamakan keselamatan diri Anda dan anak-anak, segera keluar rumah atau cari perlindungan ke tetangga/keluarga.",
                "Segera pergi ke Rumah Sakit/Puskesmas untuk melakukan **Visum et Repertum** sebagai bukti medis utama.",
                "Laporkan kejadian ke Unit Pelayanan Perempuan dan Anak (PPA) di Polres setempat.",
                "Hubungi lembaga eksternal penunjang seperti Komnas Perempuan atau LBH terdekat."
            ]
        }
    }

    for key, data in rules.items():
        if any(kw in q for kw in data["keywords"]):
            steps_formatted = "\n".join([f"{i+1}. {step}" for i, step in enumerate(data["langkah"])])
            return f"""### 📝 Ringkasan Analisis Masalah
{data['ringkasan']}

### ⚖️ Dasar Hukum / Regulasi Terkait
**{data['pasal']}**

### 🛡️ Langkah Hukum Awal yang Direkomendasikan
{steps_formatted}

***
*💡 **Disclaimer:** Tanggapan ini diproses secara otomatis untuk edukasi awal dan tidak menggantikan analisis mendalam dari Advokat resmi.*"""

    # Default Fallback Response
    return f"""### 🔍 Analisis Awal Kasus
Sistem menerima pertanyaan Anda mengenai: *"{question}"* pada kategori **{selected_category}**.

### ⚠️ Informasi Spesifik Belum Ditemukan
Coba gunakan istilah yang lebih merujuk pada regulasi hukum Indonesia, contoh:
* Jika **Pidana**: *Pembunuhan, Pencurian, Penganiayaan, Pencemaran Nama Baik.*
* Jika **Perdata**: *Wanprestasi, Perjanjian Kontrak, Sengketa Tanah, Utang Piutang.*

***
*Silakan sesuaikan pertanyaan Anda atau ganti kategori di bilah sisi kiri.*"""


# QUICK ACTION BUTTONS
st.subheader("📌 Topik Hukum Populer")
st.caption("Klik tombol di bawah ini untuk langsung mensimulasikan studi kasus:")

with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("💼 Kasus PHK Kerja", use_container_width=True):
            st.session_state.quick_query = "Saya baru saja dipecat sepihak oleh perusahaan tanpa pesangon. Apa hukumnya?"
    with col2:
        if st.button("🚨 Korban Penipuan", use_container_width=True):
            st.session_state.quick_query = "Uang saya dilarikan orang lain dengan iming-iming investasi bodong."
    with col3:
        if st.button("💔 Urusan Perceraian", use_container_width=True):
            st.session_state.quick_query = "Bagaimana cara mengurus proses gugat cerai di pengadilan?"

    col4, col5, col6 = st.columns(3)
    with col4:
        if st.button("📜 Sengketa Warisan", use_container_width=True):
            st.session_state.quick_query = "Bagaimana aturan hukum pembagian warisan keluarga?"
    with col5:
        if st.button("📱 Teror Pinjol", use_container_width=True):
            st.session_state.quick_query = "Saya diteror oleh debt collector aplikasi pinjaman online ilegal."
    with col6:
        if st.button("🏠 Masalah KDRT", use_container_width=True):
            st.session_state.quick_query = "Terjadi tindakan kekerasan fisik dalam rumah tangga saya."

st.divider()


# CHAT INTERACTION LOGIC
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ceritakan atau ketik masalah hukum Anda di sini...")

if "quick_query" in st.session_state and st.session_state.quick_query:
    user_input = st.session_state.quick_query
    st.session_state.quick_query = None 

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
        
    # Memasukkan variabel 'category' dari sidebar ke dalam fungsi asisten
    answer = get_smart_legal_response(user_input, category)
    
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        for chunk in re.split(r'(\s+)', answer):
            full_response += chunk
            time.sleep(0.01) 
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": answer})


# FOOTER & LEGAL DISCLAIMER
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div class="disclaimer-box">
    ⚠️ <b>Pernyataan Penyanggahan (Legal Disclaimer):</b><br><br>
    Layanan LegalBot Indonesia disediakan murni untuk tujuan informasi umum dan edukasi masyarakat, 
    <b>bukan</b> merupakan nasihat hukum formal dari seorang Advokat/Pengacara. Penggunaan platform ini tidak 
    menimbulkan hubungan hukum antara Klien dan Advokat. Hubungi lembaga bantuan hukum resmi atau advokat terdaftar 
    untuk penanganan kasus konkrit secara sah.
</div>
""", unsafe_allow_html=True)