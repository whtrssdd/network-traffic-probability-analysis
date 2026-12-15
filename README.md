# Pemodelan Distribusi Peluang Trafik Jaringan

Repositori dokumentasi **Tugas Besar Mata Kuliah Teori Peluang (CBK2AAB2)** — Program Studi S-1 Teknologi Informasi, Telkom University.

## 1. Deskripsi Permasalahan & Dataset
* **Topik:** Pemodelan frekuensi paket jaringan dalam selang waktu tetap untuk menganalisis perilaku trafik normal dan lonjakan trafik (*burst traffic*).
* **Sumber & Metode Data:** Observasi mandiri secara langsung pada antarmuka jaringan perangkat menggunakan modul Python `psutil` (`src/01_rekam_trafik_mandiri.py`). Dokumentasi lengkap pengambilan data tersedia pada [`data/raw/README.md`](data/raw/README.md).
* **Jumlah Observasi & Satuan:** $N = 100$ interval waktu berurutan, masing-masing berdurasi **5 detik** (satuan: jumlah paket masuk + keluar per 5 detik).
* **Ruang Sampel ($\Omega$):** $\{0, 1, 2, 3, \dots\}$
* **Peubah Acak ($X$):** Banyaknya total paket jaringan yang tercatat dalam satu interval waktu 5 detik (**Peubah Acak Diskret**).
* **Model Teoretis:** Distribusi Poisson $X \sim \text{Poisson}(\lambda)$ dengan estimasi parameter $\lambda = 55{,}80$ paket per 5 detik.

---

## 2. Struktur Repositori

    .
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    ├── data/
    │   ├── raw/
    │   │   ├── README.md
    │   │   └── trafik_jaringan_mandiri.csv
    │   └── processed/
    │       └── sample_100_observasi.csv
    ├── src/
    │   ├── 01_rekam_trafik_mandiri.py
    │   └── 02_analisis_peluang.py
    └── output/
        ├── figures/
        │   ├── 01_pmf_empiris_vs_teoretis.png
        │   ├── 02_cdf_empiris_vs_teoretis.png
        │   └── 03_sorotan_wilayah_anomali.png
        └── tables/
            ├── ringkasan_analisis_teori_peluang.xlsx
            ├── tabel_distribusi_pmf_cdf.csv
            └── ringkasan_analisis.json

---

## 3. Cara Menjalankan Program

1. Instal seluruh dependensi Python:

       pip install -r requirements.txt

2. Rekam 100 observasi trafik jaringan (interval 5 detik):

       python src/01_rekam_trafik_mandiri.py

3. Hitung distribusi peluang (PMF, CDF, Mean, Variansi, Uji Chi-Square) dan hasilkan grafik:

       python src/02_analisis_peluang.py

---

## 4. Ringkasan Hasil Perhitungan

### A. Parameter & Ukuran Numerik
| Komponen | Nilai Teoretis ($\text{Poisson}(55{,}80)$) | Nilai Empiris ($N = 100$) |
| :--- | :---: | :---: |
| **Parameter ($\lambda$)** | $55{,}8000$ | $55{,}8000$ |
| **Mean / Nilai Harapan $E(X)$** | $55{,}8000$ | $55{,}8000$ |
| **Variansi $\text{Var}(X)$** | $55{,}8000$ | $8175{,}6566$ |
| **Simpangan Baku ($\sigma$)** | $7{,}4699$ | $90{,}4193$ |

### B. Peluang Peristiwa yang Ditetapkan
| Peristiwa | Notasi | Peluang Teoretis | Peluang Empiris |
| :--- | :---: | :---: | :---: |
| **Peristiwa A** (Tepat $56$ paket) | $P(X = 56)$ | $0{,}053213$ ($5{,}32\%$) | $0{,}020000$ ($2{,}00\%$) |
| **Peristiwa B** (Paling banyak $55$ paket) | $P(X \le 55)$ | $0{,}492892$ ($49{,}29\%$) | $0{,}720000$ ($72{,}00\%$) |
| **Peristiwa C** (Minimal $58$ paket / ambang lonjakan) | $P(X \ge 58)$ | $0{,}401803$ ($40{,}18\%$) | $0{,}250000$ ($25{,}00\%$) |

### C. Uji Kecocokan Model (*Chi-Square Goodness-of-Fit*) & Interpretasi
* **Hasil Uji Chi-Square:** $\chi^2 = 669{,}5691$ ($15$ kelompok *bin*, $\text{p-value} = 0{,}0000 < 0{,}05$).
* **Interpretasi Kontekstual:** Secara empiris, terdapat penyimpangan signifikan dari distribusi Poisson murni karena fenomena ***overdispersion*** ($\text{Var}_{\text{empiris}} = 8175{,}6566 \gg \lambda = 55{,}80$). Pada jaringan nyata, $72\%$ interval berada pada kondisi trafik rendah ($X \le 55$), sementara sisanya dipengaruhi oleh *burst traffic* (lonjakan paket mendadak akibat sinkronisasi latar belakang atau unduhan singkat) yang menarik nilai rata-rata dan memperbesar simpangan baku.
* **Arsip Lengkap:** Tabel PMF/CDF lengkap serta 100 data observasi tersedia pada [`output/tables/ringkasan_analisis_teori_peluang.xlsx`](output/tables/ringkasan_analisis_teori_peluang.xlsx).

---

## 5. Visualisasi Grafik

### Perbandingan PMF Empiris vs. Teoretis
![PMF Empiris vs Teoretis](output/figures/01_pmf_empiris_vs_teoretis.png)

### Perbandingan CDF Empiris vs. Teoretis
![CDF Empiris vs Teoretis](output/figures/02_cdf_empiris_vs_teoretis.png)

### Sorotan Wilayah Peluang Lonjakan Paket
![Sorotan Wilayah Anomali](output/figures/03_sorotan_wilayah_anomali.png)

---

## 6. Anggota Kelompok
* **Anggota 1:** [Nama Lengkap - NIM]
* **Anggota 2:** [Nama Lengkap - NIM]
* **Anggota 3:** [Nama Lengkap - NIM]
