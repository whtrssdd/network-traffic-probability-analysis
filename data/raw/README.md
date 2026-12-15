# Dokumentasi Pengambilan Data Trafik Jaringan

Folder ini menyimpan data mentah hasil observasi mandiri (`trafik_jaringan_mandiri.csv`) yang digunakan pada **Tugas Besar Mata Kuliah Teori Peluang (CBK2AAB2)**.

## 1. Sumber & Metode Pengumpulan Data
* **Jenis Data:** Data primer hasil pencatatan (*logging*) langsung pada antarmuka jaringan (*network interface*) perangkat lokal.
* **Alat & Pustaka:** Python 3 dengan pustaka `psutil` (`psutil.net_io_counters()`) melalui skrip `src/01_rekam_trafik_mandiri.py`.
* **Mekanisme Pencatatan:** Skrip membaca penghitung kumulatif paket masuk (*packets received*) dan paket keluar (*packets sent*) pada sistem operasi setiap selang waktu tetap, lalu menghitung selisih jumlah paket yang melintas pada setiap interval.

## 2. Parameter & Satuan Observasi
* **Jumlah Observasi ($N$):** $100$ interval waktu berurutan.
* **Durasi Tiap Interval:** $5{,}0$ detik (total waktu perekaman $\pm 8$ menit $20$ detik).
* **Periode Pengamatan:** Tercatat secara presisi pada kolom `Timestamp` di dalam file CSV.
* **Satuan Pengukuran:** Jumlah paket jaringan (paket/5 detik).

## 3. Penjelasan Variabel Dataset
Setiap baris pada `trafik_jaringan_mandiri.csv` memiliki 7 kolom berikut:

| Nama Kolom | Tipe Data | Keterangan |
| :--- | :---: | :--- |
| `No_Observasi` | Integer | Nomor urut pencatatan ($1$ sampai $100$) |
| `Timestamp` | String | Waktu pencatatan aktual format `YYYY-MM-DD HH:MM:SS` |
| `Interval_Detik` | Float | Durasi selang waktu pengamatan (`5.0` detik) |
| `Paket_Masuk` | Integer | Jumlah paket yang diterima antarmuka jaringan dalam 5 detik |
| `Paket_Keluar` | Integer | Jumlah paket yang dikirim antarmuka jaringan dalam 5 detik |
| `Total_Paket` | Integer | Total lalu lintas paket (`Paket_Masuk + Paket_Keluar`) |
| `X_Nilai` | Integer | Nilai peubah acak diskret $X$ yang diteruskan ke tahap pemodelan |

## 4. Reproduksi Pengambilan Data
Untuk melakukan perekaman data baru dengan konfigurasi yang sama, jalankan perintah berikut dari root folder proyek:

    python src/01_rekam_trafik_mandiri.py

File hasil rekaman otomatis tersimpan ke `data/raw/trafik_jaringan_mandiri.csv` dan disalin ke `data/processed/sample_100_observasi.csv`.
