# Aiagent

Mini AI agent berbasis terminal yang memakai **Google Gemini API**. Agent ini bukan sekadar chatbot: dia bisa memakai *tools* untuk bertindak sendiri, misalnya membaca dan menulis file, menjalankan perintah, mencari di web, mengirim email, dan membaca database.

Proyek ini dibuat sebagai latihan bertahap, dari panggilan API paling dasar sampai agent dengan banyak tools.

## Fitur

Agent (`agent.py`) punya 7 tools:

| Tool | Fungsi | Pengaman |
|---|---|---|
| `list_files` | Melihat isi sebuah folder | - |
| `read_file` | Membaca isi file teks | - |
| `write_file` | Membuat atau menimpa file teks | - |
| `run_command` | Menjalankan perintah shell | Minta konfirmasi `y/N` sebelum dijalankan |
| `web_search` | Mencari di web lewat DuckDuckGo | - |
| `send_email` | Mengirim email lewat Gmail | Menampilkan isi email dan minta konfirmasi `y/N` |
| `query_database` | Membaca database SQLite | Hanya `SELECT`, koneksi *read-only* |

## Struktur file

| File | Isi |
|---|---|
| `step1.py` | Satu pertanyaan, satu jawaban |
| `step2.py` | Chatbot dengan riwayat percakapan |
| `step3.py` | Tool calling dengan satu tool (`read_file`) |
| `agent.py` | Agent lengkap dengan 7 tools |
| `setup_db.py` | Membuat `database.db` berisi data contoh (tabel `produk`) |
| `test_email.py` | Menguji pengiriman email tanpa lewat agent |
| `pyproject.toml`, `uv.lock` | Daftar dependency |

## Kebutuhan

- [uv](https://docs.astral.sh/uv/) (pengelola paket Python). Python akan diunduh otomatis oleh uv sesuai `.python-version`.
- [Git](https://git-scm.com/)
- API key Gemini gratis dari [Google AI Studio](https://aistudio.google.com/apikey)
- (Opsional, untuk fitur email) akun Gmail dengan verifikasi 2 langkah dan *App Password*

## Instalasi

```powershell
git clone https://github.com/BakemonoBot/Aiagent.git
cd Aiagent
uv sync
```

## Konfigurasi

Buat file bernama `.env` di folder utama proyek, lalu isi dengan:

```
GEMINI_API_KEY=isi_api_key_gemini_kamu
EMAIL_ADDRESS=emailkamu@gmail.com
EMAIL_APP_PASSWORD=isi_app_password_16_karakter
```

Catatan:

- Tulis tanpa spasi di sekitar `=` dan tanpa tanda kutip.
- `GEMINI_API_KEY` wajib. Dua baris email hanya dibutuhkan kalau kamu memakai fitur `send_email`.
- `EMAIL_APP_PASSWORD` **bukan** password Gmail biasa. Buat di <https://myaccount.google.com/apppasswords> (verifikasi 2 langkah harus aktif). Alamat email dan App Password harus dari akun Google yang sama.
- File `.env` sudah masuk `.gitignore`. **Jangan pernah meng-commit file ini**, karena berisi kunci rahasia.

## Cara menjalankan

Jalankan agent:

```powershell
uv run .\agent.py
```

Ketik tugasmu setelah prompt `You:`. Ketik `exit` untuk keluar. Contoh perintah:

- `Tampilkan semua isi tabel produk`
- `Produk apa saja yang stoknya habis?`
- `Cari berita terbaru tentang Bhineka Tunggal Ika, lalu ringkas 3 poin`
- `Buat file halo.py yang mencetak "Halo dunia", lalu jalankan`
- `Kirim email ke teman@gmail.com berisi ringkasan produk yang masih tersedia`

### Mencoba fitur database

Jalankan sekali saja untuk membuat database contoh:

```powershell
uv run .\setup_db.py
```

Jangan dijalankan berulang kali. Setiap kali dijalankan, data contoh ditambahkan lagi dan jadi ganda. Kalau terlanjur, hapus `database.db` lalu jalankan skripnya sekali lagi.

### Menguji email

Skrip ini mengirim satu email ke alamatmu sendiri dan tidak memakai kuota Gemini:

```powershell
uv run .\test_email.py
```

## Keamanan

Agent ini bisa menjalankan perintah dan mengirim email atas namamu. Beberapa hal yang perlu diperhatikan:

- **Baca perintah sebelum menjawab `y`.** Konfirmasi `y/N` adalah pengaman utamamu. Jangan menyetujui aksi yang tidak kamu minta.
- Hasil `web_search` berasal dari internet dan bisa berisi teks yang mencoba memerintah AI (*prompt injection*). Karena itu `run_command` dan `send_email` selalu meminta persetujuan.
- `query_database` sengaja dibatasi `SELECT` dan *read-only*. Kalau nanti kamu menambah tool yang menulis ke database, buat tool terpisah dengan konfirmasi.
- Jangan menaruh API key langsung di kode. Selalu baca dari `.env`.

## Masalah umum

| Masalah | Penyebab dan solusi |
|---|---|
| `KeyError: 'GEMINI_API_KEY'` | File `.env` belum dibuat, belum disimpan, atau nama variabelnya salah |
| `RESOURCE_EXHAUSTED` / error 429 | Kuota harian gratis Gemini habis. Tunggu reset, atau ganti nilai `MODEL` di `agent.py` dengan model lain |
| `404 NOT_FOUND` untuk model | Nama model sudah tidak tersedia. Ganti `MODEL` di `agent.py` dengan model yang masih aktif |
| `SMTPAuthenticationError` | App Password salah, atau tidak berasal dari akun yang sama dengan `EMAIL_ADDRESS` |
| `TimeoutError` saat kirim email | Port salah atau diblokir jaringan. Pakai `SMTP_SSL` dengan port 465, atau `SMTP` dengan port 587 dan `starttls()` |
| `Access is denied (os error 5)` saat `uv add` | Folder proyek berada di OneDrive yang sedang menyinkronkan `.venv`. Ulangi perintah, atau pindahkan proyek ke luar OneDrive |

## Lisensi

Belum ditentukan. Proyek ini dibuat untuk belajar.