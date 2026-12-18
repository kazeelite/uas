def hitung_bbi(tinggi, gender):
    dasar = tinggi - 100
    gender = gender.upper()

    if gender == "L":
        return dasar - (0.1 * dasar)
    elif gender == "P":
        return dasar - (0.15 * dasar)
    return 0


def cek_status(tinggi, gender, berat):
    bbi = hitung_bbi(tinggi, gender)
    if bbi <= 0:
        return "Tidak valid"

    batas_atas = bbi * 1.1
    batas_bawah = bbi * 0.9

    if batas_bawah <= berat <= batas_atas:
        return "Ideal"
    elif berat < batas_bawah:
        return "Kurus"
    else:
        return "Gemuk"


def format_gender(gender):
    gender = gender.upper()
    if gender == "L":
        return "Laki-laki"
    elif gender == "P":
        return "Perempuan"
    else:
        return "Tidak valid"


def rekomendasi_donor_darah(data_mahasiswa):
    print("\nRekomendasi Donor Darah:")

    if not data_mahasiswa:
        print("Tidak ada data mahasiswa.")
        return

    gol_valid = ["A", "B", "AB", "O"]
    while True:
        golongan = input("Masukkan golongan darah (A/B/AB/O): ").strip().upper()

        if golongan in gol_valid:
            break
        else:
            print("Golongan darah tidak valid!")

    calon_donor = []
    for mhs in data_mahasiswa:  # Sudah diperbaiki dari data_dummy
        gol_mhs = mhs["gol_darah"].upper()
        status_bbi = cek_status(mhs["tinggi"], mhs["gender"], mhs["berat"])

        if gol_mhs == golongan and status_bbi == "Ideal":
            calon_donor.append((mhs, status_bbi))

    print("\nDaftar calon donor berdasarkan kriteria:")

    if not calon_donor:
        print("Tidak ada calon donor yang memenuhi kriteria.")
    else:
        for i, (mhs, status_bbi) in enumerate(calon_donor, start=1):
            print(f"{i}. {mhs['nama']}")
            print(f"  Nim: {mhs['nim']}")
            print(f"  Gender: {format_gender(mhs['gender'])}")
            print(f"  Golongan Darah: {mhs['gol_darah'].upper()}")
            print(f"  Tinggi: {mhs['tinggi']} cm")  # Sudah dirapikan ke baris baru
            print(f"  Berat: {mhs['berat']} kg")
            print(f"  Status BBI: {status_bbi}")
            print(f"  Nomor HP: {mhs['no_hp']}\n")

    print("-" * 40)
    print(f"Jumlah calon donor: {len(calon_donor)}\n")
    print("Kelayakan donor darah harus dikonfirmasi")
    print("melalui pemeriksaan petugas kesehatan.")


if __name__ == "__main__":
    data_dummy = [
        {
            "nim": "M001", "nama": "Andi", "gender": "L",
            "gol_darah": "A", "tinggi": 170, "berat": 63, "no_hp": "081234560001"
        },
        {
            "nim": "M003", "nama": "Citra", "gender": "P",
            "gol_darah": "A", "tinggi": 160, "berat": 51, "no_hp": "081234560003"
        },
        {
            "nim": "M005", "nama": "Eko", "gender": "L",
            "gol_darah": "A", "tinggi": 170, "berat": 90, "no_hp": "081234560005"
        },
    ]
    rekomendasi_donor_darah(data_dummy)