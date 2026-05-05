import telebot
from telebot.types import BotCommand
import os
import pyautogui
import time
import psutil
import platform
import cv2
import urllib.request
import re
import subprocess
import threading

# Masukkan kredensial Anda di sini
TOKEN = '8697729315:AAFDC50ABITg_0-sShH1HL50Hv85aIRRlg8'
CHAT_ID = '1300722409'

bot = telebot.TeleBot(TOKEN)

# Fungsi keamanan: Cek apakah pengirim adalah pemilik bot
def is_owner(message):
    return str(message.chat.id) == CHAT_ID

# Perintah /start atau /help
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    if is_owner(message):
        teks = (
            "Halo Zeed! Laptop siap menerima perintah. 💻\n\n"
            "⚙️ DAFTAR PERINTAH SISTEM:\n"
            "/ping - Cek status laptop (apakah online)\n"
            "/info - Cek spesifikasi OS laptop\n"
            "/screenshot atau /ss - Ambil screenshot laptop saat ini\n"
            "/foto atau /kamera - Ambil foto dari webcam laptop\n"
            "/baterai atau /battery - Cek persentase baterai\n"
            "/lock - Kunci layar Windows (Win + L)\n"
            "/sleep - Membuat laptop masuk mode sleep\n\n"
            "/hibernate - Membuat laptop masuk mode hibernate\n\n"
            "🚀 KONTROL APLIKASI & BROWSER:\n"
            "/buka <nama_app> - Membuka aplikasi (Contoh: /buka notepad)\n"
            "/tutup <nama_app> - Menutup aplikasi (Contoh: /tutup notepad)\n"
            "/youtube - Buka tab baru langsung ke YouTube (Brave)\n"
            "/youtubemusic - Buka tab baru langsung ke YouTube Music (Brave)\n"
            "/web <alamat_web> - Buka website (Contoh: /web google.com)\n"
            "/nonton <judul_video> - Cari dan nonton video di YouTube (Contoh: /nonton david gadgetin)\n"
            "/music <judul_lagu> - Cari dan putar lagu di YouTube Music (Brave) (Contoh: /music peterpan mungkin nanti)\n\n"
            "/tutup_tab - Menutup 1 tab browser yang sedang aktif\n"
            "/tutup_chrome - Menutup paksa seluruh jendela Chrome\n\n"
            "/tutup_brave - Menutup paksa seluruh jendela Brave\n\n"
            "/pause atau /play - Pause/Resume video atau musik yang sedang menyala\n"
            "/volup - Menaikkan volume 3%\n"
            "/voldown - Menurunkan volume 3%\n"
            "/mute - Mute/Unmute audio\n"
            "/ambilfile <nama_file> - Mengirim file dari laptop ke Telegram (Contoh: /ambilfile catatan.pdf)\n\n"
            "/cmd <perintah> - Eksekusi perintah terminal/CMD (Contoh: /cmd ipconfig)\n\n"
            "💡 Ketik /help kapan saja untuk memunculkan daftar panduan ini."
        )
        bot.reply_to(message, teks)

# Perintah /ping
@bot.message_handler(commands=['ping'])
def ping_cmd(message):
    if is_owner(message):
        bot.reply_to(message, "Laptop sedang online dan terkoneksi! 💻")

# Perintah /info
@bot.message_handler(commands=['info'])
def sys_info(message):
    if is_owner(message):
        info = f"Sistem Operasi: {platform.system()} {platform.release()}"
        bot.reply_to(message, info)

# Perintah /sleep
@bot.message_handler(commands=['sleep'])
def sleep_cmd(message):
    if is_owner(message):
        bot.reply_to(message, "Memasukkan laptop ke mode sleep... 💤")
        if platform.system() == 'Windows':
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        elif platform.system() == 'Linux':
            os.system("systemctl suspend")
        elif platform.system() == 'Darwin': # Untuk macOS
            os.system("pmset sleepnow")

# Perintah /hibernate
@bot.message_handler(commands=['hibernate'])
def hibernate_cmd(message):
    if is_owner(message):
        bot.reply_to(message, "Memasukkan laptop ke mode hibernate... ❄️")
        if platform.system() == 'Windows':
            os.system("shutdown /h")
        elif platform.system() == 'Linux':
            os.system("systemctl hibernate")

# Perintah /buka
@bot.message_handler(commands=['buka'])
def buka_app(message):
    if is_owner(message):
        # Memisahkan teks perintah dan nama aplikasi
        teks = message.text.split(' ', 1) 
        if len(teks) > 1:
            nama_app = teks[1]
            bot.reply_to(message, f"Siap Bos! Mencoba membuka {nama_app}...")
            # Menjalankan perintah 'start' bawaan Windows
            os.system(f"start {nama_app}")
        else:
            bot.reply_to(message, "Ketik formatnya gini cuy: /buka <nama_aplikasi>\nContoh: /buka notepad atau /buka calc")

# Perintah /tutup
@bot.message_handler(commands=['tutup'])
def tutup_app(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            nama_app = teks[1]
            # Menambahkan '.exe' jika kamu lupa mengetiknya
            if not nama_app.endswith('.exe'):
                nama_app += '.exe'
                
            bot.reply_to(message, f"Siap Bos! Mencoba menutup {nama_app}...")
            # Menjalankan perintah 'taskkill' untuk mematikan paksa aplikasi
            os.system(f"taskkill /f /im {nama_app}")
        else:
            bot.reply_to(message, "Ketik formatnya gini cuy: /tutup <nama_aplikasi>\nContoh: /tutup notepad")

# Perintah /youtube (Khusus langsung buka YouTube)
@bot.message_handler(commands=['youtube'])
def buka_yt(message):
    if is_owner(message):
        bot.reply_to(message, "Siap Bos! Membuka YouTube di tab Brave baru... 🎬")
        # Perintah bawaan Windows untuk buka URL spesifik di Chrome
        os.system("start brave https://www.youtube.com")

# Perintah /youtube (Khusus langsung buka YouTube)
@bot.message_handler(commands=['youtubemusic'])
def buka_yt(message):
    if is_owner(message):
        bot.reply_to(message, "Siap Bos! Membuka YouTube di tab Brave baru... 🎬")
        # Perintah bawaan Windows untuk buka URL spesifik di Chrome
        os.system("start brave https://music.youtube.com/")

# Perintah /web (Bebas buka website apa saja)
@bot.message_handler(commands=['web'])
def buka_web(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            url = teks[1]
            # Otomatis menambahkan https:// jika kamu cuma ngetik nama webnya
            if not url.startswith('http'):
                url = 'https://' + url
                
            bot.reply_to(message, f"Meluncur ke {url} di Chrome Bos! 🚀")
            os.system(f"start chrome {url}")
        else:
            bot.reply_to(message, "Ketik formatnya gini cuy: /web <alamat_website>\nContoh: /web youtube.com")

# Perintah /tutup_tab (Hanya menutup tab yang sedang aktif di layar)
@bot.message_handler(commands=['tutup_tab'])
def tutup_tab_aktif(message):
    if is_owner(message):
        bot.reply_to(message, "Siap Bos! Menutup tab yang sedang aktif... ❌")
        # Menyimulasikan menekan tombol kombinasi Ctrl + W di keyboard laptop
        pyautogui.hotkey('ctrl', 'w')

# Perintah /tutup_chrome (Menutup paksa SELURUH aplikasi Chrome)
@bot.message_handler(commands=['tutup_chrome'])
def tutup_semua_chrome(message):
    if is_owner(message):
        bot.reply_to(message, "Menutup paksa semua jendela Chrome... 💥")
        os.system("taskkill /f /im chrome.exe")

# Perintah /tutup_chrome (Menutup paksa SELURUH aplikasi Chrome)
@bot.message_handler(commands=['tutup_brave'])
def tutup_semua_chrome(message):
    if is_owner(message):
        bot.reply_to(message, "Menutup paksa semua jendela Brave... 💥")
        os.system("taskkill /f /im brave.exe")

# Perintah /pause (Bisa untuk Pause dan Play)
@bot.message_handler(commands=['pause', 'play'])
def play_pause_media(message):
    if is_owner(message):
        bot.reply_to(message, "Siap Bos! Mem-pause/play media... ⏯️")
        # Menyimulasikan tombol Media Play/Pause di keyboard
        pyautogui.press('playpause')

# Perintah /volup (Menaikkan volume 2%)
@bot.message_handler(commands=['volup'])
def volume_up(message):
    if is_owner(message):
        bot.reply_to(message, "Menaikkan volume laptop... 🔊")
        # Menekan tombol volume up 3 kali (total naik 3%)
        pyautogui.press('volumeup', presses=3)

# Perintah /voldown (Menurunkan volume 10%)
@bot.message_handler(commands=['voldown'])
def volume_down(message):
    if is_owner(message):
        bot.reply_to(message, "Menurunkan volume laptop... 🔉")
        # Menekan tombol volume down 3 kali (total turun 3%)
        pyautogui.press('volumedown', presses=3)

# Perintah /mute (Bisukan / Nyalakan suara)
@bot.message_handler(commands=['mute'])
def volume_mute(message):
    if is_owner(message):
        bot.reply_to(message, "Mute / Unmute audio laptop... 🔇")
        pyautogui.press('volumemute')


# Perintah /screenshot (Ambil layar dan kirim ke Telegram)
@bot.message_handler(commands=['screenshot', 'ss'])
def ambil_screenshot(message):
    if is_owner(message):
        bot.reply_to(message, "Siap Bos! Mengambil screenshot... 📸")
        try:
            # Mengambil screenshot dan menyimpannya sementara
            ss = pyautogui.screenshot()
            ss.save('screenshot_sementara.png')
            
            # Membaca gambar dan mengirimkannya ke Telegram
            with open('screenshot_sementara.png', 'rb') as photo:
                bot.send_photo(message.chat.id, photo, caption="Ini kondisi layar laptop sekarang Bos!")
            
            # Menghapus file gambar setelah dikirim biar gak menuhi memori
            os.remove('screenshot_sementara.png')
        except Exception as e:
            bot.reply_to(message, f"Gagal mengambil screenshot: {e}")

# Perintah /lock (Mengunci layar laptop)
@bot.message_handler(commands=['lock'])
def kunci_layar(message):
    if is_owner(message):
        bot.reply_to(message, "Mengunci layar Windows untuk keamanan... 🔒")
        if platform.system() == 'Windows':
            # Perintah bawaan Windows untuk Lock Screen
            os.system("rundll32.exe user32.dll,LockWorkStation")

# Perintah /baterai (Cek sisa baterai)
@bot.message_handler(commands=['baterai', 'battery'])
def cek_baterai(message):
    if is_owner(message):
        baterai = psutil.sensors_battery()
        if baterai is None:
            bot.reply_to(message, "Info baterai tidak ditemukan. (Mungkin pakai PC desktop?)")
            return
            
        persen = baterai.percent
        dicas = "Sedang di-charge 🔌" if baterai.power_plugged else "Pakai baterai 🔋"
        
        info = f"📊 STATUS BATERAI LAPTOP:\n\n"
        info += f"Sisa Daya: {persen}%\n"
        info += f"Status: {dicas}"
        
        bot.reply_to(message, info)

# Perintah /foto (Ambil foto dari webcam)
@bot.message_handler(commands=['foto', 'kamera'])
def ambil_foto_webcam(message):
    if is_owner(message):
        bot.reply_to(message, "Menghidupkan webcam... tunggu sebentar Bos! 📷")
        try:
            # Mengakses webcam bawaan laptop (Angka 0 berarti kamera utama)
            kamera = cv2.VideoCapture(0)
            
            # Memberi waktu 1 detik agar kamera fokus dan menyesuaikan cahaya
            time.sleep(1)
            
            # Membaca/mengambil gambar dari kamera
            berhasil, frame = kamera.read()
            
            if berhasil:
                # Menyimpan gambar sementara
                nama_file = "foto_webcam.jpg"
                cv2.imwrite(nama_file, frame)
                
                # Mengirim gambar ke Telegram
                with open(nama_file, 'rb') as photo:
                    bot.send_photo(message.chat.id, photo, caption="Cekrek! 📸 Ini pantauan dari kamera laptop saat ini.")
                
                # Menghapus file gambar setelah dikirim
                os.remove(nama_file)
            else:
                bot.reply_to(message, "Gagal mengambil foto. Pastikan kamera tidak sedang dipakai aplikasi lain (seperti Zoom/Meet).")
            
            # PENTING: Mematikan kamera kembali agar lampu indikator mati
            kamera.release()
            
        except Exception as e:
            bot.reply_to(message, f"Terjadi kesalahan pada sistem kamera: {e}")

# Perintah /nonton (Spesifik mencari dan memutar di browser Brave)
@bot.message_handler(commands=['nonton', 'playyt'])
def putar_youtube_brave(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            judul_video = teks[1]
            bot.reply_to(message, f"Siap Bos! Mencari '{judul_video}' dan memutarnya di Brave... 🦁🎵")
            try:
                # Mengubah spasi jadi tanda '+' untuk format URL YouTube
                query = judul_video.replace(" ", "+")
                html = urllib.request.urlopen(f"https://www.youtube.com/results?search_query={query}")
                
                # Menggali ke dalam kode YouTube untuk mencari ID video urutan pertama
                video_ids = re.findall(r"watch\?v=(\S{11})", html.read().decode())
                
                if video_ids:
                    # Menggabungkan ID video menjadi link yang bisa ditonton
                    link_video = f"https://www.youtube.com/watch?v={video_ids[0]}"
                    
                    # Perintah sakti CMD Windows untuk memaksa buka di Brave
                    os.system(f"start brave {link_video}")
                else:
                    bot.reply_to(message, "Waduh, videonya nggak ketemu cuy.")
                    
            except Exception as e:
                bot.reply_to(message, f"Error saat mencari video: {e}")
        else:
            bot.reply_to(message, "Formatnya kurang lengkap cuy!\nKetik: /nonton <judul video>\nContoh: /nonton david gadgetin")

# Perintah /music (Spesifik memutar lagu di YouTube Music lewat Brave)
@bot.message_handler(commands=['music', 'ytm'])
def putar_yt_music(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            judul_lagu = teks[1]
            bot.reply_to(message, f"Siap Bos! Memutar '{judul_lagu}' di YouTube Music (Brave)... 🎧")
            try:
                # Proses pencarian di YouTube biasa (karena databasenya sama)
                query = judul_lagu.replace(" ", "+")
                html = urllib.request.urlopen(f"https://www.youtube.com/results?search_query={query}")
                
                # Mengambil ID video/lagu pertama
                video_ids = re.findall(r"watch\?v=(\S{11})", html.read().decode())
                
                if video_ids:
                    # PERBEDAANNYA DI SINI: Menyisipkan 'music.' di depan youtube.com
                    link_yt_music = f"https://music.youtube.com/watch?v={video_ids[0]}"
                    
                    # Memaksa buka link tersebut di Brave Browser
                    os.system(f"start brave {link_yt_music}")
                else:
                    bot.reply_to(message, "Lagu tidak ditemukan Bos.")
                    
            except Exception as e:
                bot.reply_to(message, f"Error saat mencari lagu: {e}")
        else:
            bot.reply_to(message, "Format salah cuy!\nKetik: /music <judul lagu>\nContoh: /music peterpan mungkin nanti")

# Perintah /ambilfile (Mengirim file dari laptop ke Telegram)
@bot.message_handler(commands=['ambilfile', 'getfile'])
def kirim_file_ke_tele(message):
    if is_owner(message):
        # Memisahkan perintah dengan nama filenya
        teks = message.text.split(' ', 1)
        
        if len(teks) > 1:
            nama_file = teks[1].strip()
            bot.reply_to(message, f"Mencari file '{nama_file}'... 🔍")
            
            # Cek apakah file tersebut ada di folder bot atau di path yang diberikan
            if os.path.exists(nama_file):
                try:
                    # Mengirim file sebagai dokumen ke Telegram
                    with open(nama_file, 'rb') as doc:
                        bot.send_document(
                            message.chat.id, 
                            doc, 
                            caption=f"Ini file yang kamu minta, Bos: {os.path.basename(nama_file)}"
                        )
                except Exception as e:
                    bot.reply_to(message, f"Gagal mengirim file: {e}")
            else:
                bot.reply_to(message, "Waduh, filenya nggak ketemu cuy! ❌\nPastikan namanya benar (termasuk .docx/.pdf) atau pakai path lengkapnya.")
        else:
            bot.reply_to(message, "Formatnya salah Bos! Ketik: /ambilfile <nama_file>\nContoh: /ambilfile catatan.docx")

# Perintah /cmd (Eksekusi perintah terminal/CMD)
@bot.message_handler(commands=['cmd', 'terminal'])
def jalankan_cmd(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            perintah = teks[1]
            bot.reply_to(message, f"Menjalankan perintah: `{perintah}`... ⏳", parse_mode="Markdown")
            
            try:
                # Menjalankan perintah CMD dan menangkap teks outputnya
                hasil = subprocess.run(perintah, shell=True, capture_output=True, text=True, timeout=20)
                
                # Mengambil hasil output (entah itu berhasil atau muncul error dari CMD)
                output_teks = hasil.stdout if hasil.stdout else hasil.stderr
                
                # Jika perintah berhasil tapi tidak ada teks output (misal perintah 'mkdir')
                if not output_teks.strip():
                    output_teks = "✅ Perintah dieksekusi, tapi tidak ada output teks yang dikembalikan."
                
                # Membatasi panjang teks agar tidak ditolak Telegram (Batas Telegram 4096 karakter)
                if len(output_teks) > 4000:
                    output_teks = output_teks[:4000] + "\n... [OUTPUT TERLALU PANJANG, DIPOTONG]"
                
                # Mengirim hasil kembali ke Telegram
                bot.reply_to(message, f"🖥️ **Hasil Output:**\n```\n{output_teks}\n```", parse_mode="Markdown")
                
            except subprocess.TimeoutExpired:
                bot.reply_to(message, "⏳ Waktu habis! Perintah ini berjalan terlalu lama di background.")
            except Exception as e:
                bot.reply_to(message, f"❌ Error saat menjalankan perintah: {e}")
        else:
            bot.reply_to(message, "Formatnya salah cuy!\nKetik: /cmd <perintah>\nContoh: /cmd ipconfig")

# Perintah /pesan (Memunculkan pop-up alert di layar laptop)
@bot.message_handler(commands=['pesan', 'msg'])
def kirim_pesan_popup(message):
    if is_owner(message):
        teks = message.text.split(' ', 1)
        if len(teks) > 1:
            isi_pesan = teks[1]
            bot.reply_to(message, f"Berhasil mengirim pesan ke layar laptop! 💬")
            
            # Membuat fungsi kecil untuk menampilkan pop-up menggunakan pyautogui
            def munculkan_alert():
                pyautogui.alert(text=isi_pesan, title="Pesan Peringatan!")
            
            # Menjalankan fungsi di dalam Thread terpisah agar bot tidak nge-freeze
            threading.Thread(target=munculkan_alert).start()
            
        else:
            bot.reply_to(message, "Formatnya kurang lengkap cuy!\nKetik: /pesan <isi pesan>\nContoh: /pesan halo, ini pesan penting!")

# --- Membuat Menu Otomatis di Telegram ---
bot.set_my_commands([
    BotCommand("start", "Tampilkan menu utama & panduan"),
    BotCommand("ping", "Cek status laptop (online/tidak)"),
    BotCommand("info", "Cek OS laptop"),
    BotCommand("screenshot", "Kirim screenshot laptop saat ini"),
    BotCommand("foto", "Ambil foto dari webcam laptop"),
    BotCommand("baterai", "Cek persentase baterai"),
    BotCommand("lock", "Kunci layar Windows (Win + L)"),
    BotCommand("sleep", "Mode sleep"),
    BotCommand("hibernate", "Mode hibernate"),
    BotCommand("buka", "Buka aplikasi (contoh: /buka notepad)"),
    BotCommand("tutup", "Tutup aplikasi (contoh: /tutup notepad)"),
    BotCommand("youtube", "Buka tab YouTube di Brave"),
    BotCommand("youtubemusic", "Buka tab YouTube Music di Brave"),
    BotCommand("web", "Buka website (contoh: /web google.com)"),
    BotCommand("nonton", "Cari & putar video di YouTube (contoh: /nonton david gadgetin)"),
    BotCommand("music", "Putar lagu di YouTube Music (Brave)"),
    BotCommand("pause", "Pause/Play media (video/musik)"),
    BotCommand("volup", "Naikkan volume 3%"),
    BotCommand("voldown", "Turunkan volume 3%"),
    BotCommand("mute", "Mute/Unmute audio"),
    BotCommand("tutup_tab", "Tutup 1 tab browser yang sedang aktif"),
    BotCommand("tutup_chrome", "Tutup paksa seluruh jendela Chrome"),
    BotCommand("tutup_brave", "Tutup paksa seluruh jendela Brave"),
    BotCommand("ambilfile", "Ambil file dari laptop (contoh: /ambilfile catatan.pdf)"),
    BotCommand("cmd", "Eksekusi perintah terminal/CMD (contoh: /cmd ipconfig)"),
    BotCommand("pesan", "Kirim pesan pop-up ke layar laptop (contoh: /pesan Halo, ini pesan penting!)")
    
])

print("Bot sedang berjalan...")
bot.polling()