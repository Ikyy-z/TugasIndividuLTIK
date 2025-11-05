# Muhammad Rizky Fadhilah
# 2502815
# RPL 1A

# Latihan 3

def selisih_waktu():
    print("=== Input mulai ===")
    jam_mulai = int(input("Jam: "))
    menit_mulai = int(input("Menit: "))
    detik_mulai = int(input("Detik: "))

    print("\n=== Input selesai ===")
    jam_selesai = int(input("Jam: "))
    menit_selesai = int(input("Menit: "))
    detik_selesai = int(input("Detik: "))

    # Konversi ke detik
    total_mulai = jam_mulai * 3600 + menit_mulai * 60 + detik_mulai
    total_selesai = jam_selesai * 3600 + menit_selesai * 60 + detik_selesai

    # total dalam detik
    selisih = total_selesai - total_mulai

    # Konversi kembali ke jam, menit, detik
    jam = selisih // 3600
    sisa = selisih % 3600
    menit = sisa // 60
    detik = sisa % 60

    print("\n=== Hitung selisih ===")
    print("Output :", jam, "jam -", menit, "menit -", detik, "detik")


selisih_waktu()


print("terimakasih")
