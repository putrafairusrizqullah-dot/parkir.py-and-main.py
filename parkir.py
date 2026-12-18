import math

# Tarif per jam (jam pertama) untuk tiap jenis kendaraan 
TARIF = {
    "sepeda": 2000,
    "motor": 5000,
    "mobil": 10000,
    "truk": 20000,
}

# Data kendaraan yang sedang parkir: nomor parkir -> info kendaraan
DATA_PARKIR = {
    "A01" : {"plat": "AB 1234 CD", "jenis": "motor", "lokasi": "Blok A, lantai 1"},
    "A02" : {"plat": "AB 5678 EF", "jenis": "motor", "lokasi": "Blok A, lantai 1"},
    "B01" : {"plat": "AB 4321 GH", "jenis": "mobil", "lokasi": "Blok B, lantai 1"},
    "B02" : {"plat": "B 9876 XY", "jenis": "mobil", "lokasi": "Blok B, lantai 2"},
    "C01" : {"plat": "AB 1111 ZZ", "jenis": "truk", "lokasi": "Blok C, Area Terbuka"},
    "D01" : {"plat": "-", "jenis": "sepeda", "lokasi": "Blok D, Area Sepeda"},
}

def lihat_tarif():
    print("\n=== Daftar Biaya Parkir (perjam) ===")
    for huruf, (jenis, harga) in zip("abcd", TARIF.items()):
        print(f" {huruf}. {jenis.capitalize():<8} Rp {harga:,}".replace(",", "."))
    print("Catatan: jam pertama tarif penuh, jam kedua dan seterusnya setengah harga.")


def hitung_biaya(jenis, durasi_jam):
    jenis = jenis.lower().strip()
    if jenis not in TARIF:
        raise ValueError(f"jenis kendaraan '{jenis}' tidak dikenal.")
    if durasi_jam <= 0:
        raise ValueError("Durasi harus lebih dari 0 jam.")

    jam = math.ceil(durasi_jam)
    tarif = TARIF[jenis]
    return tarif + (jam - 1) * (tarif / 2)

def check_lokasi(nomor_parkir):
    return DATA_PARKIR.get(nomor_parkir.upper().strip())   