from pathlib import Path

from baca_data import BacaData
from Greedy import Greedy
from Divide_counquer import DivideConquer
from Ukur import Ukur


class Program:
    def __init__(self):
        self.jumlah_node = 5000
        self.node_awal = 0
        self.node_tujuan = 4999
        self.nama_file = Path(__file__).resolve().parent / "disaster_routing_edges_L5_50000.csv"

    def jalankan(self):
        pembaca = BacaData()
        pengukur = Ukur()

        jalan = pembaca.baca_jalan(self.nama_file)
        print(f"Data berhasil dibaca: {len(jalan)} jalan")
        print(f"Rute: node {self.node_awal} ke node {self.node_tujuan}\n")

        algoritma_greedy = Greedy()
        algoritma_divide = DivideConquer()

        hasil_greedy = pengukur.ukur(
            "Greedy (Dijkstra)",
            lambda: algoritma_greedy.hitung(
                jalan, self.jumlah_node, self.node_awal
            ),
            self.node_tujuan,
        )

        hasil_divide = pengukur.ukur(
            "Divide and Conquer",
            lambda: algoritma_divide.hitung(
                jalan, self.jumlah_node, self.node_awal
            ),
            self.node_tujuan,
        )

        if hasil_greedy == hasil_divide:
            print("\nPemeriksaan: hasil kedua algoritma sama.")
        else:
            print("\nPemeriksaan: hasil kedua algoritma berbeda.")
            print("Periksa kembali data dan implementasi algoritma.")


if __name__ == "__main__":
    Program().jalankan()
