import time
import tracemalloc


class Ukur:
    """Mengukur waktu proses dan perkiraan penggunaan memori."""

    def ukur(self, nama, fungsi, tujuan):
        mulai = time.perf_counter()
        jarak = fungsi()
        waktu_ms = (time.perf_counter() - mulai) * 1000

        tracemalloc.start()
        try:
            fungsi()
            _, puncak_memori = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()

        memori_mb = puncak_memori / (1024 * 1024)

        if jarak[tujuan] == float("inf"):
            biaya = "Tidak terjangkau"
        else:
            biaya = f"{jarak[tujuan]:g}"

        print(
            f"{nama:<27} "
            f"cost = {biaya:<16} "
            f"waktu = {waktu_ms:8.2f} ms   "
            f"memori = {memori_mb:.2f} MB"
        )

        return jarak
