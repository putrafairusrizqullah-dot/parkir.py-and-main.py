import parkir

def menu_hitung_biaya():
    jenis = input("jenis kendaraan (sepeda/motor/mobil/truk):")
    try:
        durasi = float(input("Lama parki (jam): "))
        total = parkir.hitung_biaya(jenis, durasi)
        print(f"Biaya parkir yang harus dibayar: Rp {total:,.0f}". replace(",", "."))
    except ValueError as e:
        print(f"Error: {e}")

def menu_check_lokasi():
    nomor = input("Masukkan nomor parkir (contoh: A01): ")
    data = parkir.check_lokasi(nomor)
    if data:
        print(f"Nomor parkir : {nomor.upper()}")
        print(f"Plat nomor : {data['plat']}")
        print(f"jenis : {data['jenis'].capitalize()}")
        print(f"Lokasi : {data['lokasi']}")
    else:
        print("Nomor parkir tidak ditemukan.")


def main():
    while True:
        print("\n===== LAYANAN PARKIR =====")
        print("1. Lihat List Biaya Parkir")
        print("2. Hitung Biaya Parkir")
        print("3. Check Lokasi Kendaraan")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            parkir.lihat_tarif()
        elif pilihan == "2":
            menu_hitung_biaya()
        elif pilihan == "3":
            menu_check_lokasi()
        elif pilihan == "0":
            print("Terimakasih!")
            break
        else:
            print("Pilihan Tidak Valid.")

if __name__ == "__main__":
    main()