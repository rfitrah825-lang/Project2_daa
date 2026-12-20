class DivideConquer:
    def hitung(self, jalan, jumlah_node, awal=0):
        jarak = [float("inf")] * jumlah_node
        jarak[awal] = 0

        for _ in range(jumlah_node - 1):
            if not self.bagi(jalan, 0, len(jalan), jarak):
                break

        return jarak

    def bagi(self, jalan, kiri, kanan, jarak):
        if kanan - kiri <= 1000:
            berubah = False
            for i in range(kiri, kanan):
                u, v, cost = jalan[i]
                if jarak[u] + cost < jarak[v]:
                    jarak[v] = jarak[u] + cost
                    berubah = True
            return berubah

        tengah = (kiri + kanan) // 2
        a = self.bagi(jalan, kiri, tengah, jarak)
        b = self.bagi(jalan, tengah, kanan, jarak)
        return a or b