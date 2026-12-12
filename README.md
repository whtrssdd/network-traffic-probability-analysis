# Pemodelan Distribusi Peluang Trafik Jaringan

Repositori dokumentasi **Tugas Besar Mata Kuliah Teori Peluang (CBK2AAB2)** — Program Studi S-1 Teknologi Informasi, Telkom University.

## 1. Deskripsi Permasalahan & Dataset
* **Topik:** Pemodelan perilaku trafik jaringan menggunakan pendekatan probabilistik untuk membandingkan distribusi empiris hasil pengamatan dengan model teoretis.
* **Sumber Dataset:** [Network Traffic Anomaly Detection Dataset (Kaggle)](https://www.kaggle.com/datasets/ziya07/network-traffic-anomaly-detection-dataset)
* **Jumlah Observasi:** $N = 100$ sampel acak (*Simple Random Sampling*, `random_state=42`).
* **Ruang Sampel ($\Omega$):** $\{0, 1, 2, 3, \dots\}$
* **Peubah Acak ($X$):** Nilai fitur ukuran/cacah paket ternormalisasi (`packet_size`) pada setiap observasi trafik (**Peubah Acak Diskret**).
* **Model Teoretis:** Distribusi Poisson $X \sim \text{Poisson}(\lambda)$ dengan estimasi parameter $\lambda = 0{,}48$.

---

## 2. Struktur Repositori

    tubes-teori-peluang-network-traffic/
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    ├── data/
    │   ├── raw/
    │   │   └── README.md
    │   └── processed/
    │       └── sample_100_observasi.csv
    ├── src/
    │   ├── 01_sampling_data.py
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

2. Letakkan file `.csv` dari Kaggle ke folder `data/raw/`, lalu jalankan pengambilan 100 sampel acak:

       python src/01_sampling_data.py

3. Jalankan perhitungan peluang dan pembuatan grafik:

       python src/02_analisis_peluang.py

---

## 4. Ringkasan Hasil Perhitungan

### A. Parameter & Ukuran Numerik
| Komponen | Nilai Teoretis ($\text{Poisson}(0{,}48)$) | Nilai Empiris ($N = 100$) |
| :--- | :---: | :---: |
| **Parameter ($\lambda$)** | $0{,}4800$ | $0{,}4800$ |
| **Mean / Nilai Harapan $E(X)$** | $0{,}4800$ | $0{,}4800$ |
| **Variansi $\text{Var}(X)$** | $0{,}4800$ | $0{,}2521$ |
| **Simpangan Baku ($\sigma$)** | $0{,}6928$ | $0{,}5021$ |

### B. Peluang Peristiwa yang Ditetapkan
| Peristiwa | Notasi | Peluang Teoretis | Peluang Empiris |
| :--- | :---: | :---: | :---: |
| **Peristiwa A** (Tepat $1$) | $P(X = 1)$ | $0{,}297016$ ($29{,}70\%$) | $0{,}480000$ ($48{,}00\%$) |
| **Peristiwa B** (Paling banyak $1$) | $P(X \le 1)$ | $0{,}915799$ ($91{,}58\%$) | $1{,}000000$ ($100{,}00\%$) |
| **Peristiwa C** (Minimal $3$ / ambang lonjakan) | $P(X \ge 3)$ | $0{,}012917$ ($1{,}29\%$) | $0{,}000000$ ($0{,}00\%$) |

### C. Tabel Distribusi PMF & CDF
| $x$ | Frekuensi Empiris | Frekuensi Harapan | PMF Empiris | PMF Teoretis | CDF Empiris | CDF Teoretis |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | $52$ | $61{,}8783$ | $0{,}520000$ | $0{,}618783$ | $0{,}520000$ | $0{,}618783$ |
| **1** | $48$ | $29{,}7016$ | $0{,}480000$ | $0{,}297016$ | $1{,}000000$ | $0{,}915799$ |
| **2** | $0$ | $7{,}1284$ | $0{,}000000$ | $0{,}071284$ | $1{,}000000$ | $0{,}987083$ |

File lengkap tersedia pada [`output/tables/ringkasan_analisis_teori_peluang.xlsx`](output/tables/ringkasan_analisis_teori_peluang.xlsx) dan [`output/tables/tabel_distribusi_pmf_cdf.csv`](output/tables/tabel_distribusi_pmf_cdf.csv).

---

## 5. Visualisasi Grafik

### Perbandingan PMF Empiris vs. Teoretis
![PMF Empiris vs Teoretis](output/figures/01_pmf_empiris_vs_teoretis.png)

### Perbandingan CDF Empiris vs. Teoretis
![CDF Empiris vs Teoretis](output/figures/02_cdf_empiris_vs_teoretis.png)

### Sorotan Wilayah Peluang Anomali
![Sorotan Wilayah Anomali](output/figures/03_sorotan_wilayah_anomali.png)
