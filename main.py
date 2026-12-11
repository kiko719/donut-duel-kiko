"""Donat Duel entry: Donat Ubi Ungu Gula Aren, Glaze Santan Pandan.

Writes one original donut recipe to /output/entry.txt.
Stdlib only. Deterministic.
"""

import os

RECIPE = """Donat Ubi Ungu Gula Aren, Glaze Santan Pandan (8 donat)

Bahan adonan: 250 g tepung terigu protein tinggi, 150 g ubi ungu kukus yang dihaluskan, 40 g gula aren disisir, 1 sdt (4 g) ragi instan, 120 ml susu hangat 40°C, 1 butir telur, 30 g mentega suhu ruang, 1/2 sdt garam.

Glaze: 100 g gula halus, 60 ml santan kental, 2 sdm jus pandan; taburan 30 g kelapa parut sangrai.

1. Campur ragi, susu hangat, dan 1 sdt gula aren; diamkan 10 menit sampai berbusa.
2. Aduk tepung, gula aren, ubi, telur, dan larutan ragi; uleni 8 menit, lalu masukkan mentega dan garam, uleni 5 menit sampai kalis.
3. Tutup adonan; proofing 60 menit di suhu ruang sampai mengembang 2 kali lipat.
4. Kempiskan, bagi jadi 8 bulatan ±80 g, lubangi tengahnya, istirahatkan 20 menit.
5. Goreng 2-3 donat sekali goreng dalam minyak 170°C, 2 menit per sisi sampai cokelat keemasan; tiriskan.
6. Aduk gula halus, santan, dan jus pandan jadi glaze; celup donat selagi hangat, taburi kelapa sangrai. Sajikan.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
