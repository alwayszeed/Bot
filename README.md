# 💻 Remote Laptop Telegram Bot

Bot Telegram berbasis Python yang memungkinkan kamu untuk mengontrol, memantau, dan mengakses file di laptop Windows kamu dari jarak jauh hanya menggunakan HP! 

Bot ini dirancang dengan sistem keamanan ID Telegram, sehingga **hanya kamu (pemilik)** yang bisa memberikan perintah ke laptop.

## 🌟 Fitur Utama
- 📸 **Screenshot & Webcam:** Ambil tangkapan layar atau foto dari kamera laptop diam-diam.
- 🔋 **Monitoring:** Cek sisa baterai dan status pengisian daya.
- 🔒 **Keamanan & Daya:** Kunci layar (Lock), Sleep, dan Hibernate laptop.
- 🎵 **Media Player:** Cari dan putar video YouTube atau lagu di YouTube Music secara otomatis.
- 📁 **File Explorer:** Ambil file dokumen/tugas langsung dari laptop ke chat Telegram.
- 👨‍💻 **Remote CMD:** Eksekusi perintah Command Prompt/Terminal dari jarak jauh.
- 💬 **Pop-up Alert:** Kirim pesan peringatan langsung ke tengah layar laptop.

---

## 🛠️ Persyaratan Sistem (Prerequisites)
Sebelum menggunakan bot ini, pastikan laptop kamu sudah terinstal:
1. **OS Windows** (Dioptimalkan untuk Windows 10/11).
2. **Python 3.x** (Pastikan sudah ter-Add to PATH saat instalasi).
3. Koneksi Internet yang stabil di laptop dan HP.

---

## 🚀 Panduan Instalasi & Penggunaan

### Tahap 1: Membuat Bot di Telegram (BotFather)
1. Buka aplikasi Telegram di HP atau laptop kamu.
2. Cari akun bernama **@BotFather** (yang ada centang biru).
3. Kirim perintah `/newbot` untuk membuat bot baru.
4. Masukkan **Nama Bot** (bebas, misal: `Asisten Laptopku`).
5. Masukkan **Username Bot** (wajib diakhiri kata `bot`, misal: `laptop_bot`).
6. BotFather akan memberikan pesan berisi **API Token** (kumpulan huruf dan angka panjang). **Simpan token ini dan jangan bagikan ke siapapun!**

### Tahap 2: Mendapatkan ID Telegram Kamu (Owner ID)
Agar bot hanya merespons perintah dari kamu, kamu butuh ID unik akunmu:
1. Cari bot bernama **@userinfobot** di Telegram.
2. Klik **Start**.
3. Bot akan membalas dengan info akunmu. Catat angka pada bagian **Id** (misal: `123456789`).

### Tahap 3: Persiapan Kode di Laptop
1. Download atau *clone repository* ini ke laptop kamu.
2. Buka folder tersebut di Command Prompt (CMD) atau Terminal.
3. Instal semua *library* Python yang dibutuhkan dengan menjalankan perintah ini di CMD:
   ```bash
   pip install pyTelegramBotAPI pyautogui psutil opencv-python Pillow pyscreeze pywhatkit

### Tahap 4: Buka file **bot_laptop.py** menggunakan teks editor (Vscode atau sejenisnya)

### Tahap 5: Cari baris kode ini di bagian atas dan masukkan data kamu:
TOKEN = 'MASUKKAN_TOKEN_DARI_BOTFATHER_DI_SINI'
OWNER_ID = 'MASUKKAN_ID_TELEGRAM_KAMU_DI_SINI'

### Tahap 6: Simpan file tersebut (Ctrl + S)

### Tahap 7: Menjalankan Bot
1. Di CMD yang sama, jalankan file Python dengan perintah:
   ```bash
   python bot_laptop.py
2. Jika muncul tulisan "Bot sedang berjalan...", berarti laptop kamu sudah siap menerima perintah!

##📱 Daftar Perintah (Commands)
Buka chat dengan bot kamu di Telegram, tekan tombol /start, atau ketik perintah berikut:

## ⚙️ DAFTAR PERINTAH SISTEM:
- `/ping` - Cek status laptop (apakah online)
- `/info` - Cek spesifikasi OS laptop
- `/screenshot` atau `/ss` - Ambil screenshot laptop saat ini
- `/foto` atau `/kamera` - Ambil foto dari webcam laptop
- `/baterai` atau `/battery` - Cek persentase baterai
- `/lock` - Kunci layar Windows (Win + L)
- `/sleep` - Membuat laptop masuk mode sleep
- `/hibernate` - Membuat laptop masuk mode hibernate

## 🚀 KONTROL APLIKASI & BROWSER:
- `/buka <nama_app>` - Membuka aplikasi (Contoh: `/buka notepad`)
- `/tutup <nama_app>` - Menutup aplikasi (Contoh: `/tutup notepad`)
- `/youtube` - Buka tab baru langsung ke YouTube (Brave)
- `/youtubemusic` - Buka tab baru langsung ke YouTube Music (Brave)
- `/web <alamat_web>` - Buka website (Contoh: `/web google.com`)
- `/nonton <judul_video>` - Cari dan nonton video di YouTube (Contoh: `/nonton david gadgetin`)
- `/music <judul_lagu>` - Cari dan putar lagu di YouTube Music (Brave) (Contoh: `/music peterpan mungkin nanti`)
- `/tutup_tab` - Menutup 1 tab browser yang sedang aktif
- `/tutup_chrome` - Menutup paksa seluruh jendela Chrome
- `/tutup_brave` - Menutup paksa seluruh jendela Brave
- `/pause` atau `/play` - Pause/Resume video atau musik yang sedang menyala
- `/volup` - Menaikkan volume 3%
- `/voldown` - Menurunkan volume 3%
- `/mute` - Mute/Unmute audio
- `/ambilfile <nama_file>` - Mengirim file dari laptop ke Telegram (Contoh: `/ambilfile catatan.pdf`)
- `/cmd <perintah>` - Eksekusi perintah terminal/CMD (Contoh: `/cmd ipconfig`)

⚠️ Catatan Keamanan
- *`Jangan pernah mengunggah atau membagikan file bot_laptop.py yang sudah berisi TOKEN dan OWNER_ID asli kamu ke publik/GitHub.`*

- *`Fitur /foto akan menyalakan lampu indikator kamera selama ±1 detik. Pastikan penutup privasi kamera (privacy shutter) sedang terbuka jika ingin menggunakannya.`*
