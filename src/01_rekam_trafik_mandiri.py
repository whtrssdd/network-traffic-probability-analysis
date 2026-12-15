import argparse
import os
import time
from datetime import datetime
import pandas as pd
import psutil

RAW_CSV = os.path.join("data", "raw", "trafik_jaringan_mandiri.csv")
PROCESSED_CSV = os.path.join("data", "processed", "sample_100_observasi.csv")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--interval", type=float, default=5.0)
    args = parser.parse_args()

    os.makedirs(os.path.dirname(RAW_CSV), exist_ok=True)
    os.makedirs(os.path.dirname(PROCESSED_CSV), exist_ok=True)

    records = []
    prev = psutil.net_io_counters()

    print(f"Merekam {args.count} observasi (interval {args.interval} detik)...")
    for i in range(1, args.count + 1):
        time.sleep(args.interval)
        curr = psutil.net_io_counters()
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        pkt_in = max(0, curr.packets_recv - prev.packets_recv)
        pkt_out = max(0, curr.packets_sent - prev.packets_sent)
        total_pkt = pkt_in + pkt_out
        prev = curr

        records.append({
            "No_Observasi": i,
            "Timestamp": waktu,
            "Interval_Detik": args.interval,
            "Paket_Masuk": pkt_in,
            "Paket_Keluar": pkt_out,
            "Total_Paket": total_pkt,
            "X_Nilai": total_pkt,
        })
        print(f"[{i}/{args.count}] {waktu} | Total Paket: {total_pkt}")

    df = pd.DataFrame(records)
    df.to_csv(RAW_CSV, index=False)
    df.to_csv(PROCESSED_CSV, index=False)
    print(f"\nSelesai! Tersimpan di {RAW_CSV} dan {PROCESSED_CSV}")
    print(f"Mean: {df['X_Nilai'].mean():.4f} | Varians: {df['X_Nilai'].var(ddof=1):.4f}")


if __name__ == "__main__":
    main()
