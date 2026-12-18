#perhitungan dengan rumus Broca, tinggi - 100, dikurangi 10% untuk laki-laki dan 15% untuk perempuan.
def hitung_bbi(tinggi, gender):
    dasar = tinggi - 100
    gender = gender.upper()

    if gender == "L":
        return dasar - (0.1 * dasar)
    elif gender == "P":
        return dasar - (0.15 * dasar)
    return 0


#menentukan status berat badan berdasarkan BBI dengan toleransi 10%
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
    print("\n Rekomendasi Donor Darah:")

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
    for mahasiswa in data_mahasiswa:  
        golongan_mahasiswa = mahasiswa["golongan_darah"].upper()
        status_bbi = cek_status(mahasiswa["tinggi"], mahasiswa["gender"], mahasiswa["berat"])

        if golongan_mahasiswa == golongan and status_bbi == "Ideal":
            calon_donor.append((mahasiswa, status_bbi))

    print("\nDaftar calon donor berdasarkan kriteria:")

    if not calon_donor:
        print("Tidak ada calon donor yang memenuhi kriteria.")
    else:
        i = 1
        for (mahasiswa, status_bbi) in calon_donor:
            print(f"{i}. {mahasiswa['nama']}")
            print(f"  Nim: {mahasiswa['nim']}")
            print(f"  Gender: {format_gender(mahasiswa['gender'])}")
            print(f"  Golongan Darah: {mahasiswa['gol_darah'].upper()}")
            print(f"  Tinggi: {mahasiswa['tinggi']} cm")  
            print(f"  Berat: {mahasiswa['berat']} kg")
            print(f"  Status BBI: {status_bbi}")
            print(f"  Nomor HP: {mahasiswa['no_hp']}\n")
            i += 1

    print("-" * 40)
    print(f"Jumlah calon donor: {len(calon_donor)}\n")
    print("Kelayakan donor darah harus dikonfirmasi melalui pemeriksaan petugas kesehatan.")

