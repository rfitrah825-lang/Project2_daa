import csv


class BacaData:
    """Membaca data jalan dari file CSV."""

    def baca_jalan(self, nama_file):
        jalan = []

        with open(nama_file, mode="r", newline="", encoding="utf-8-sig") as file:
            pembaca = csv.DictReader(file)

            kolom_wajib = {"u", "v", "cost"}
            if not kolom_wajib.issubset(pembaca.fieldnames or []):
                raise ValueError("CSV harus memiliki kolom: u, v, dan cost.")

            for nomor, baris in enumerate(pembaca, start=2):
                try:
                    u = int(baris["u"])
                    v = int(baris["v"])
                    cost = float(baris["cost"])
                except (TypeError, ValueError):
                    raise ValueError(f"Data tidak valid pada baris {nomor}.")

                jalan.append((u, v, cost))

        return jalan
