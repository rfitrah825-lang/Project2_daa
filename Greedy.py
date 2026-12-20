import heapq


class Greedy:
    """Mencari jarak terpendek menggunakan algoritma Dijkstra."""

    def hitung(self, jalan, jumlah_node, awal=0):
        if jumlah_node <= 0:
            raise ValueError("Jumlah node harus lebih dari 0.")
        if awal < 0 or awal >= jumlah_node:
            raise ValueError("Node awal berada di luar jangkauan.")

        tetangga = [[] for _ in range(jumlah_node)]

        for u, v, cost in jalan:
            if not (0 <= u < jumlah_node and 0 <= v < jumlah_node):
                raise ValueError(f"Node pada jalan ({u}, {v}) tidak valid.")
            if cost < 0:
                raise ValueError("Dijkstra hanya dapat digunakan untuk cost nonnegatif.")
            tetangga[u].append((v, cost))

        jarak = [float("inf")] * jumlah_node
        jarak[awal] = 0
        antrean = [(0, awal)]

        while antrean:
            cost_sekarang, u = heapq.heappop(antrean)

            if cost_sekarang != jarak[u]:
                continue

            for v, cost_jalan in tetangga[u]:
                jarak_baru = cost_sekarang + cost_jalan

                if jarak_baru < jarak[v]:
                    jarak[v] = jarak_baru
                    heapq.heappush(antrean, (jarak_baru, v))

        return jarak
