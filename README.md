# Pemodelan Distribusi Peluang Trafik Jaringan

Repositori dokumentasi **Tugas Besar Mata Kuliah Teori Peluang (CBK2AAB2)** — Program Studi S-1 Teknologi Informasi, Telkom University.

## 1. Deskripsi Permasalahan & Dataset
* **Topik:** Analisis distribusi frekuensi paket jaringan dalam selang waktu tetap untuk membedakan perilaku trafik normal dan potensi anomali.
* **Sumber Dataset:** [Network Traffic Anomaly Detection Dataset (Kaggle)](https://www.kaggle.com/datasets/ziya07/network-traffic-anomaly-detection-dataset)
* **Jumlah Observasi:** $N = 100$ sampel acak (*Simple Random Sampling*, `random_state=42`).
* **Ruang Sampel ($\Omega$):** $\{0, 1, 2, 3, \dots\}$
* **Peubah Acak ($X$):** Banyaknya paket jaringan yang tercatat dalam satu interval waktu pengamatan (**Peubah Acak Diskret**).
* **Model Teoretis:** Distribusi Poisson $X \sim \text{Poisson}(\lambda)$ dengan parameter $\lambda$ diestimasi dari rata-rata sampel.

---

## 2. Struktur Repositori

```text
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
```

---

## 3. Cara Menjalankan Program

1. **Instalasi dependensi:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Pengambilan 100 sampel acak** (letakkan file `.csv` dari Kaggle di `data/raw/` terlebih dahulu):
   ```bash
   python src/01_sampling_data.py
   ```
   *(Opsional: tambahkan flag `--normal-only` untuk menyaring baris trafik normal saja).*
3. **Perhitungan peluang & pembuatan grafik:**
   ```bash
   python src/02_analisis_peluang.py
   ```

---

## 4. Ringkasan Hasil & Visualisasi

* **Tabel Perhitungan Lengkap:** Tersedia pada [`output/tables/ringkasan_analisis_teori_peluang.xlsx`](output/tables/ringkasan_analisis_teori_peluang.xlsx) dan [`output/tables/tabel_distribusi_pmf_cdf.csv`](output/tables/tabel_distribusi_pmf_cdf.csv).
* **Parameter & Statistik Utama:** Diisi sesuai keluaran `ringkasan_analisis.json` setelah menjalankan skrip pada 100 data asli Kaggle ($\lambda = \dots$, $\text{Var}(X) = \dots$, *p-value* Chi-Square $= \dots$).

### Perbandingan PMF Empiris vs. Teoretis
![PMF Empiris vs Teoretis](output/figures/01_pmf_empiris_vs_teoretis.png)

### Perbandingan CDF Empiris vs. Teoretis
![CDF Empiris vs Teoretis](output/figures/02_cdf_empiris_vs_teoretis.png)

### Sorotan Wilayah Peluang Anomali
![Sorotan Wilayah Anomali](output/figures/03_sorotan_wilayah_anomali.png)

---

## 5. Anggota Kelompok
* **Anggota 1:** [Nama Lengkap - NIM]
* **Anggota 2:** [Nama Lengkap - NIM]
* **Anggota 3:** [Nama Lengkap - NIM]
