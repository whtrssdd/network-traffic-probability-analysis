import argparse
import glob
import os
import sys
import numpy as np
import pandas as pd

RAW_DIR = os.path.join("data", "raw")
PROCESSED_DIR = os.path.join("data", "processed")
OUTPUT_CSV = os.path.join(PROCESSED_DIR, "sample_100_observasi.csv")
SAMPLE_SIZE = 100
RANDOM_SEED = 42


def detect_target_column(df: pd.DataFrame) -> str:
    candidates = [
        "Packet Count (5s)",
        "packet_count",
        "Packet_Count",
        "Packet Count",
        "Packets",
        "packet_rate",
        "Flow Packets/s",
    ]
    for col in candidates:
        if col in df.columns:
            return col

    for col in df.columns:
        lower = col.lower()
        if "packet" in lower and ("count" in lower or "5s" in lower or "rate" not in lower):
            if pd.api.types.is_numeric_dtype(df[col]):
                return col

    exclude_keywords = ("id", "label", "anomaly", "target", "class", "port", "flag")
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            if not any(k in col.lower() for k in exclude_keywords):
                return col

    raise ValueError("Kolom numerik yang sesuai tidak ditemukan.")


def generate_demo_dataset(n_rows: int = 500, seed: int = RANDOM_SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    packet_counts = rng.poisson(lam=4.2, size=n_rows)
    return pd.DataFrame({
        "Observation_ID": np.arange(1, n_rows + 1),
        "Packet Count (5s)": packet_counts,
        "Is_Anomaly": np.where(packet_counts >= 9, 1, 0),
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, default=None)
    parser.add_argument("--col", type=str, default=None)
    parser.add_argument("--normal-only", action="store_true")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    os.makedirs(PROCESSED_DIR, exist_ok=True)

    if args.demo:
        df_raw = generate_demo_dataset()
    else:
        if args.input:
            csv_path = args.input
        else:
            csv_files = sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")))
            if not csv_files:
                print(f"Tidak ada file .csv di {RAW_DIR}")
                sys.exit(1)
            csv_path = csv_files[0]
        df_raw = pd.read_csv(csv_path)

    if args.normal_only:
        for label_col in ["Label", "label", "Anomaly", "Is_Anomaly", "is_anomaly", "Class"]:
            if label_col in df_raw.columns:
                df_raw = df_raw[df_raw[label_col].isin([0, "Normal", "normal", False])]
                break

    target_col = args.col if args.col else detect_target_column(df_raw)
    df_clean = df_raw.dropna(subset=[target_col]).copy()
    df_clean[target_col] = pd.to_numeric(df_clean[target_col], errors="coerce")
    df_clean = df_clean.dropna(subset=[target_col])
    df_clean = df_clean[df_clean[target_col] >= 0]
    df_clean[target_col] = df_clean[target_col].round().astype(int)

    if len(df_clean) < SAMPLE_SIZE:
        raise ValueError("Jumlah data valid kurang dari 100.")

    df_sample = df_clean.sample(n=SAMPLE_SIZE, random_state=RANDOM_SEED).reset_index(drop=True)
    df_sample.insert(0, "No_Observasi", np.arange(1, SAMPLE_SIZE + 1))
    if target_col != "X_Nilai":
        df_sample["X_Nilai"] = df_sample[target_col]

    df_sample.to_csv(OUTPUT_CSV, index=False)
    print(f"Tersimpan: {OUTPUT_CSV} | Mean: {df_sample['X_Nilai'].mean():.4f} | Var: {df_sample['X_Nilai'].var(ddof=1):.4f}")


if __name__ == "__main__":
    main()
