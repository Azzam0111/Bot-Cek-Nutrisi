# 🥗 Bot Discord Cek Nutrisi Makanan

Bot Discord berbasis **Computer Vision (Image Classification)** yang mampu mendeteksi jenis makanan melalui foto dan menampilkan estimasi kandungan nutrisinya secara otomatis.

## 🚀 Fitur & Cara Kerja Bot
1. **Deteksi via Perintah `$check`:** Pengguna cukup mengunggah foto makanan di Discord dengan mengetik perintah `$check`.
2. **Klasifikasi Gambar AI:** Bot memproses gambar menggunakan model **Keras / TensorFlow** yang telah dilatih di **Google Teachable Machine** untuk mengenali 4 kategori makanan (`Dada Ayam`, `Telur Rebus`, `Nasi Putih`, dan `Gorengan`).
3. **Filter Keakuratan & Validasi File:** Jika skor keyakinan AI berada di bawah **75%** atau pengguna mengirim file non-gambar, bot otomatis menolak dengan pesan peringatan yang jelas.
4. **Rincian Nutrisi Lengkap:** Setelah makanan dikenali, bot menampilkan estimasi **Kalori, Protein, Lemak, Kolesterol**, manfaat nutrisi, serta dampak jika dikonsumsi berlebihan.

## 📸 Tangkapan Layar Antarmuka Bot
![Contoh Hasil Deteksi Bot](./image.png)
 


## 🛠️ Teknologi yang Digunakan
- **Python** (`discord.py`)
- **Google Teachable Machine** (Image Classification)
- **TensorFlow / `tf-keras`**, **NumPy**, dan **Pillow (PIL)**
