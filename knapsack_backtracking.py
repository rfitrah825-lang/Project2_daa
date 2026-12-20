import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
file = folder / "disaster_allocation_items_S5_2000.csv"

barang = []
with open(file, newline="", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        barang.append((int(r["item_id"]), int(r["weight_kg"]), int(r["urgency_value"])))

W = int(input("Kapasitas truk (kg): "))
n = int(input("Jumlah barang (maks 20): "))
if n > 20:
    raise SystemExit("Maksimal 20 barang.")
barang = barang[:n]

sisa = [0] * (n + 1)
for i in range(n - 1, -1, -1):
    sisa[i] = sisa[i + 1] + barang[i][2]

terbaik = [0, []]


def cari(i, berat, nilai, pilih):
    if nilai > terbaik[0]:
        terbaik[0], terbaik[1] = nilai, pilih.copy()
    if i == n or nilai + sisa[i] <= terbaik[0]:
        return
    if berat + barang[i][1] <= W:
        pilih.append(barang[i])
        cari(i + 1, berat + barang[i][1], nilai + barang[i][2], pilih)
        pilih.pop()
    cari(i + 1, berat, nilai, pilih)


cari(0, 0, 0, [])

print("Nilai urgensi maksimum:", terbaik[0])
print("Total berat:", sum(b[1] for b in terbaik[1]), "kg")
for id_, berat, nilai in terbaik[1]:
    print(f"ID {id_}: {berat} kg, urgensi {nilai}")