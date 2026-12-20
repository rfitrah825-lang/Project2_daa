import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
file = folder / "disaster_allocation_items_S5_2000.csv"

barang = []
with open(file, newline="", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        barang.append((int(r["item_id"]), int(r["weight_kg"]), int(r["urgency_value"])))

W = int(input("Kapasitas truk (kg): "))
n = int(input(f"Jumlah barang (1-{len(barang)}): "))
barang = barang[:n]

dp = [[0] * (W + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    _, berat, nilai = barang[i - 1]
    for w in range(W + 1):
        dp[i][w] = dp[i - 1][w]
        if berat <= w:
            dp[i][w] = max(dp[i][w], nilai + dp[i - 1][w - berat])

pilih, w = [], W
for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        pilih.append(barang[i - 1])
        w -= barang[i - 1][1]

print("Nilai urgensi maksimum:", dp[n][W])
print("Total berat:", sum(b[1] for b in pilih), "kg")
for id_, berat, nilai in reversed(pilih):
    print(f"ID {id_}: {berat} kg, urgensi {nilai}")