# 📷 VisageCatch - Real-Time Face Detection Engine (Full Python)

VisageCatch adalah aplikasi berbasis kecerdasan buatan (AI) dan komputer visi (*Computer Vision*) murni menggunakan Python untuk mendeteksi keberadaan wajah manusia secara langsung (*real-time*). Proyek ini memanfaatkan kamera internal (*webcam*) laptop untuk memindai frame demi frame, mengidentifikasi fitur geometris wajah, dan membungkusnya secara otomatis dalam kotak pembatas (*bounding box*) secara responsif tanpa jeda.

---

## ⚡ Fitur Utama (Core Features)

- **Real-Time Webcam Streaming:** Akses instan dan interaksi mulus dengan perangkat kamera bawaan komputer atau kamera eksternal USB.
- **Multi-Face Detection Capabilities:** Mampu memindai dan mengenali lebih dari satu objek wajah manusia sekaligus dalam satu *frame* gambar yang sama.
- **Optimized Grayscale Processing:** Konversi otomatis citra visual ke mode keabuan (*grayscale*) sebelum dianalisis oleh algoritma demi menghemat penggunaan memori RAM dan mempercepat FPS (*Frames Per Second*).
- **Smooth Visual Bounding Box:** Penggambaran kotak koordinat pembatas (x, y, w, h) di area sekitar wajah dengan garis indikator berwarna dinamis secara *real-time*.

---

## 🛠️ Tools & Library yang Digunakan

Proyek ini dibangun murni menggunakan ekosistem *data science* dan komputer visi orisinal milik bahasa pemrograman Python:

1. **Python 3.10+ / 3.11:** Bahasa pemrograman utama untuk menyusun seluruh logika alur program.
2. **OpenCV (opencv-python):** Pustaka inti untuk penanganan citra digital, manipulasi matriks gambar, membaca input video stream, dan merender GUI jendela kamera.
3. **Haar Cascade Classifier (XML Model):** Algoritma *machine learning* berbasis metode Paul Viola & Michael Jones (`haarcascade_frontalface_default.xml`) yang telah dilatih secara masif oleh komunitas OpenCV untuk mendeteksi area dahi, mata, hidung, dan pipi manusia.

---

## 🚀 Panduan Instalasi & Cara Clone Proyek

Proyek ini memerlukan compiler C++ internal lokal (khusus bagi pengguna OS Windows jika kelak ingin melakukan ekspansi ke library `face_recognition` atau `dlib`). Pastikan Python sudah terinstal dan masuk ke dalam variabel *Environment Path* komputer Anda.

### 1. Clone Repositori
Buka terminal/Command Prompt Anda, lalu salin berkas proyek:
```bash
git clone https://github.com
cd VisageCatch
```

### 2. Buat Virtual Environment (Sangat Direkomendasikan)
Agar library proyek ini terisolasi dengan rapi dan tidak mengganggu library bawaan global komputer Anda:
```bash
# Membuat virtual environment bernama 'env_wajah'
python -m venv env_wajah

# Aktivasi di Windows (CMD/PowerShell)
env_wajah\Scripts\activate

# Aktivasi di Linux / macOS
source env_wajah/bin/activate
```

### 3. Instalasi Dependensi via PIP
Instal pustaka OpenCV resmi melalui pengelola paket Python:
```bash
pip install --upgrade pip
pip install opencv-python
```

---

## 🏃‍♂️ Cara Menjalankan Aplikasi

Pastikan perangkat komputer Anda memiliki modul kamera (*webcam*) yang aktif dan tidak sedang digunakan oleh aplikasi lain (seperti Zoom atau Google Meet).

1. Pastikan Anda sudah mengunduh berkas model klasifikasi `haarcascade_frontalface_default.xml` dari repositori resmi OpenCV dan menaruhnya di dalam folder root proyek ini.
2. Jalankan skrip utama Python melalui terminal Anda:
```bash
python main.py
```
3. **Cara Keluar:** Jendela rekaman kamera akan langsung muncul di layar monitor Anda. Untuk menghentikan program dan menutup sirkuit kamera, Anda cukup menekan tombol huruf **`q`** atau tombol **`Esc`** pada keyboard laptop Anda.

---

## 📂 Struktur Berkas Proyek

```text
VisageCatch/
│
├── main.py                             # Core Script Python (Logika Video Capture & Deteksi)
├── haarcascade_frontalface_default.xml # File model data referensi detektor wajah OpenCV
├── requirements.txt                    # Daftar library manifes proyek (opencv-python)
└── README.md                           # Dokumentasi panduan manual aplikasi
```
