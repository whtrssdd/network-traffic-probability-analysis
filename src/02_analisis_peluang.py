import json
import math
import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from scipy import stats

INPUT_CSV = os.path.join("data", "processed", "sample_100_observasi.csv")
FIG_DIR = os.path.join("output", "figures")
TABLE_DIR = os.path.join("output", "tables")


def hitung_uji_chisquare_poisson(data: np.ndarray, lam: float):
    n = len(data)
    max_val = int(data.max())
    obs_counts = np.array([np.sum(data == k) for k in range(max_val + 1)], dtype=float)
    exp_probs = np.array([stats.poisson.pmf(k, mu=lam) for k in range(max_val + 1)], dtype=float)
    exp_probs[-1] += max(0.0, 1.0 - np.sum(exp_probs))
    exp_counts = exp_probs * n

    obs_grouped, exp_grouped = [], []
    acc_obs = acc_exp = 0.0
    for o, e in zip(obs_counts, exp_counts):
        acc_obs += o
        acc_exp += e
        if acc_exp >= 5.0:
            obs_grouped.append(acc_obs)
            exp_grouped.append(acc_exp)
            acc_obs = acc_exp = 0.0

    if acc_exp > 0:
        if exp_grouped:
            obs_grouped[-1] += acc_obs
            exp_grouped[-1] += acc_exp
        else:
            obs_grouped.append(acc_obs)
            exp_grouped.append(acc_exp)

    obs_arr = np.array(obs_grouped)
    exp_arr = np.array(exp_grouped)
    exp_arr = exp_arr * (obs_arr.sum() / exp_arr.sum())

    if len(obs_arr) > 2:
        chi2_stat, p_val = stats.chisquare(f_obs=obs_arr, f_exp=exp_arr, ddof=1)
    else:
        chi2_stat, p_val = np.nan, np.nan

    return float(chi2_stat), float(p_val), len(obs_arr)


def main():
    if not os.path.exists(INPUT_CSV):
        print(f"File {INPUT_CSV} belum ada. Jalankan skrip pengumpulan data terlebih dahulu.")
        sys.exit(1)

    os.makedirs(FIG_DIR, exist_ok=True)
    os.makedirs(TABLE_DIR, exist_ok=True)

    df = pd.read_csv(INPUT_CSV)
    x_data = df["X_Nilai"].to_numpy(dtype=int)
    n_obs = len(x_data)

    mean_empiris = float(np.mean(x_data))
    var_empiris = float(np.var(x_data, ddof=1))
    std_empiris = float(np.std(x_data, ddof=1))
    max_val = int(np.max(x_data))

    lam = mean_empiris
    mean_teoretis = lam
    var_teoretis = lam
    std_teoretis = math.sqrt(lam)

    k_tepat = max(1, round(lam))
    k_maks = max(1, math.floor(lam))
    k_min = max(2, math.ceil(lam) + 2)

    p_A_teo = float(stats.poisson.pmf(k_tepat, mu=lam))
    p_B_teo = float(stats.poisson.cdf(k_maks, mu=lam))
    p_C_teo = float(1.0 - stats.poisson.cdf(k_min - 1, mu=lam))

    p_A_emp = float(np.mean(x_data == k_tepat))
    p_B_emp = float(np.mean(x_data <= k_maks))
    p_C_emp = float(np.mean(x_data >= k_min))

    x_support = np.arange(0, max_val + 2)
    rows = []
    cum_emp = 0.0
    for x in x_support:
        frek = int(np.sum(x_data == x))
        pmf_emp = frek / n_obs
        cum_emp += pmf_emp
        pmf_teo = float(stats.poisson.pmf(x, mu=lam))
        cdf_teo = float(stats.poisson.cdf(x, mu=lam))
        rows.append({
            "x": int(x),
            "Frekuensi_Empiris": frek,
            "Frekuensi_Harapan_Teoretis": round(pmf_teo * n_obs, 4),
            "PMF_Empiris": round(pmf_emp, 6),
            "PMF_Teoretis": round(pmf_teo, 6),
            "CDF_Empiris": round(cum_emp, 6),
            "CDF_Teoretis": round(cdf_teo, 6),
        })

    df_dist = pd.DataFrame(rows)
    df_dist.to_csv(os.path.join(TABLE_DIR, "tabel_distribusi_pmf_cdf.csv"), index=False)

    chi2_stat, p_val, n_bins = hitung_uji_chisquare_poisson(x_data, lam)

    print(f"N = {n_obs} | lambda = {lam:.4f}")
    print(f"P(X = {k_tepat}) -> Teoretis: {p_A_teo:.6f} ({p_A_teo*100:.2f}%), Empiris: {p_A_emp:.6f} ({p_A_emp*100:.2f}%)")
    print(f"P(X <= {k_maks}) -> Teoretis: {p_B_teo:.6f} ({p_B_teo*100:.2f}%), Empiris: {p_B_emp:.6f} ({p_B_emp*100:.2f}%)")
    print(f"P(X >= {k_min}) -> Teoretis: {p_C_teo:.6f} ({p_C_teo*100:.2f}%), Empiris: {p_C_emp:.6f} ({p_C_emp*100:.2f}%)")
    print(f"Mean Teoretis: {mean_teoretis:.4f} | Mean Empiris: {mean_empiris:.4f}")
    print(f"Var Teoretis : {var_teoretis:.4f} | Var Empiris : {var_empiris:.4f}")
    print(f"Std Teoretis : {std_teoretis:.4f} | Std Empiris : {std_empiris:.4f}")
    if not np.isnan(chi2_stat):
        print(f"Chi-Square: {chi2_stat:.4f} (bins={n_bins}), p-value: {p_val:.4f}")

    summary_rows = [
        {"Komponen": "Jumlah Observasi (N)", "Nilai": n_obs},
        {"Komponen": "Parameter Lambda", "Nilai": round(lam, 4)},
        {"Komponen": "Mean Teoretis", "Nilai": round(mean_teoretis, 4)},
        {"Komponen": "Mean Empiris", "Nilai": round(mean_empiris, 4)},
        {"Komponen": "Variansi Teoretis", "Nilai": round(var_teoretis, 4)},
        {"Komponen": "Variansi Empiris", "Nilai": round(var_empiris, 4)},
        {"Komponen": "Simpangan Baku Teoretis", "Nilai": round(std_teoretis, 4)},
        {"Komponen": "Simpangan Baku Empiris", "Nilai": round(std_empiris, 4)},
        {"Komponen": f"P(X = {k_tepat}) Teoretis", "Nilai": round(p_A_teo, 6)},
        {"Komponen": f"P(X = {k_tepat}) Empiris", "Nilai": round(p_A_emp, 6)},
        {"Komponen": f"P(X <= {k_maks}) Teoretis", "Nilai": round(p_B_teo, 6)},
        {"Komponen": f"P(X <= {k_maks}) Empiris", "Nilai": round(p_B_emp, 6)},
        {"Komponen": f"P(X >= {k_min}) Teoretis", "Nilai": round(p_C_teo, 6)},
        {"Komponen": f"P(X >= {k_min}) Empiris", "Nilai": round(p_C_emp, 6)},
        {"Komponen": "Chi-Square Statistic", "Nilai": None if np.isnan(chi2_stat) else round(chi2_stat, 4)},
        {"Komponen": "Chi-Square p-value", "Nilai": None if np.isnan(p_val) else round(p_val, 4)},
    ]
    with pd.ExcelWriter(os.path.join(TABLE_DIR, "ringkasan_analisis_teori_peluang.xlsx"), engine="openpyxl") as writer:
        pd.DataFrame(summary_rows).to_excel(writer, sheet_name="Ringkasan_Hasil", index=False)
        df_dist.to_excel(writer, sheet_name="Tabel_PMF_CDF", index=False)
        df.to_excel(writer, sheet_name="Data_100_Sampel", index=False)

    with open(os.path.join(TABLE_DIR, "ringkasan_analisis.json"), "w", encoding="utf-8") as f:
        json.dump({
            "n_observasi": n_obs,
            "lambda": round(lam, 4),
            "mean_empiris": round(mean_empiris, 4),
            "variansi_empiris": round(var_empiris, 4),
            "peristiwa": {
                f"A_tepat_{k_tepat}": {"teoretis": round(p_A_teo, 6), "empiris": round(p_A_emp, 6)},
                f"B_maks_{k_maks}": {"teoretis": round(p_B_teo, 6), "empiris": round(p_B_emp, 6)},
                f"C_min_{k_min}": {"teoretis": round(p_C_teo, 6), "empiris": round(p_C_emp, 6)},
            },
        }, f, indent=2)

    plt.style.use("seaborn-v0_8-whitegrid")

    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    ax.bar(df_dist["x"], df_dist["PMF_Empiris"], width=0.8, color="#4C72B0", alpha=0.75, label="PMF Empiris")
    ax.plot(df_dist["x"], df_dist["PMF_Teoretis"], color="#DD5144", linewidth=2.2, label=f"PMF Teoretis ($\\lambda = {lam:.2f}$)")
    ax.set_title("PMF Empiris vs Teoretis Poisson", fontsize=12, fontweight="bold")
    ax.set_xlabel("Jumlah Paket per 5 Detik (x)")
    ax.set_ylabel("P(X = x)")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=12))
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "01_pmf_empiris_vs_teoretis.png"))
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    ax.step(df_dist["x"], df_dist["CDF_Empiris"], where="post", color="#4C72B0", linewidth=2.2, label="CDF Empiris")
    ax.step(df_dist["x"], df_dist["CDF_Teoretis"], where="post", color="#DD5144", linestyle="--", linewidth=2.2, label=f"CDF Teoretis ($\\lambda = {lam:.2f}$)")
    ax.set_title("CDF Empiris vs Teoretis Poisson", fontsize=12, fontweight="bold")
    ax.set_xlabel("Jumlah Paket per 5 Detik (x)")
    ax.set_ylabel("F(x) = P(X <= x)")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=12))
    ax.set_ylim(0, 1.05)
    ax.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "02_cdf_empiris_vs_teoretis.png"))
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    x_zoom = df_dist[df_dist["x"] <= max(k_min + 2, int(lam + 4 * std_teoretis))]
    colors = ["#D9534F" if val >= k_min else "#8FAADC" for val in x_zoom["x"]]
    ax.bar(x_zoom["x"], x_zoom["PMF_Teoretis"], color=colors, edgecolor="#333333", width=0.7)
    ax.axvline(x=lam, color="#2E7D32", linestyle="--", linewidth=1.8, label=f"Mean $\\lambda = {lam:.2f}$")
    ax.axvline(x=k_min - 0.5, color="#B71C1C", linestyle=":", linewidth=1.8, label=f"Ambang $X \\geq {k_min}$")
    ax.set_title(f"Wilayah Peristiwa P(X >= {k_min}) = {p_C_teo*100:.2f}%", fontsize=11, fontweight="bold")
    ax.set_xlabel("Jumlah Paket per 5 Detik (x)")
    ax.set_ylabel("P(X = x)")
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=12))
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, "03_sorotan_wilayah_anomali.png"))
    plt.close(fig)


if __name__ == "__main__":
    main()
