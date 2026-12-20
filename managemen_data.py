
from datetime import datetime


def input_tanggal():
    while True:
        tanggal = input("Tanggal lahir (DD-MM-YYYY): ")

        try:
            datetime.strptime(tanggal, "%d-%m-%Y")
            return tanggal
        except ValueError:
            print("Tanggal tidak valid! Gunakan format DD-MM-YYYY.")


def input_gender():
    while True:
        gender = input("Gender (L/P): ").upper()

        if gender == "L" or gender == "P":
            return gender
        else:
            print("Gender hanya boleh L atau P!")


def input_golongan_darah():
    while True:
        golongan = input("Golongan darah (A/B/AB/O): ").upper()

        if golongan in ["A", "B", "AB", "O"]:
            return golongan
        else:
            print("Golongan darah tidak valid!")


def input_angka_positif(pesan):
    while True:
        try:
            angka = int(input(pesan))

            if angka > 0:
                return angka
            else:
                print("Angka harus lebih dari 0!")

        except ValueError:
            print("Input harus berupa bilangan bulat!")


def input_data_mahasiswa():
    while True:
        nama = input("Nama: ").strip()

        if nama != "":
            break
        print("Nama tidak boleh kosong!")

    while True:
        alamat = input("Alamat: ").strip()

        if alamat != "":
            break
        print("Alamat tidak boleh kosong!")

    tanggal_lahir = input_tanggal()
    gender = input_gender()

    while True:
        no_hp = input("Nomor HP: ").strip()

        if no_hp != "":
            break
        print("Nomor HP tidak boleh kosong!")

    golongan_darah = input_golongan_darah()

    tinggi = input_angka_positif("Tinggi badan (cm): ")
    berat = input_angka_positif("Berat badan (kg): ")

    data_baru = {
        "nama": nama,
        "alamat": alamat,
        "tanggal_lahir": tanggal_lahir,
        "gender": gender,
        "no_hp": no_hp,
        "golongan_darah": golongan_darah,
        "tinggi": tinggi,
        "berat": berat
    }

    return data_baru

def tambah_data(data_mahasiswa):
    print("\n=== TAMBAH DATA MAHASISWA ===")

    while True:
        nim = input("NIM: ").strip()

        if nim == "":
            print("NIM tidak boleh kosong!")
            continue

        nim_ada = False

        for mahasiswa in data_mahasiswa:
            if mahasiswa["nim"] == nim:
                nim_ada = True
                break

        if nim_ada:
            print("NIM sudah terdaftar! Masukkan NIM lain.")
        else:
            break

    data_baru = input_data_mahasiswa()

    data_baru["nim"] = nim

    data_mahasiswa.append(data_baru)

    print("\nData mahasiswa berhasil ditambahkan!")

def hapus_data(data_mahasiswa):
    print("\n=== HAPUS DATA MAHASISWA ===")

    nim = input("Masukkan NIM: ").strip()

    mahasiswa_ditemukan = None

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"] == nim:
            mahasiswa_ditemukan = mahasiswa
            break

    if mahasiswa_ditemukan is None:
        print("Data mahasiswa tidak ditemukan!")
        return

    # Menampilkan identitas mahasiswa
    print("\nData ditemukan.")
    print("NIM  :", mahasiswa_ditemukan["nim"])
    print("Nama :", mahasiswa_ditemukan["nama"])

    konfirmasi = input(
        "\nYakin ingin menghapus data? (y/n): "
    ).lower()

    if konfirmasi == "y":
        data_mahasiswa.remove(mahasiswa_ditemukan)
        print("Data mahasiswa berhasil dihapus!")

    elif konfirmasi == "n":
        print("Penghapusan dibatalkan.")

    else:
        print("Pilihan tidak valid. Data tidak dihapus.")



def edit_data(data_mahasiswa):
    print("\n=== EDIT DATA MAHASISWA ===")

    nim = input("Masukkan NIM: ").strip()

    mahasiswa_ditemukan = None

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"] == nim:
            mahasiswa_ditemukan = mahasiswa
            break

    if mahasiswa_ditemukan is None:
        print("Data mahasiswa tidak ditemukan!")
        return

    print("\nData ditemukan.")
    print("NIM             :", mahasiswa_ditemukan["nim"])
    print("Nama lama       :", mahasiswa_ditemukan["nama"])
    print("Alamat lama     :", mahasiswa_ditemukan["alamat"])
    print("Tanggal lahir   :", mahasiswa_ditemukan["tanggal_lahir"])
    print("Gender          :", mahasiswa_ditemukan["gender"])
    print("Nomor HP lama   :", mahasiswa_ditemukan["no_hp"])
    print("Golongan darah  :", mahasiswa_ditemukan["golongan_darah"])
    print("Tinggi badan    :", mahasiswa_ditemukan["tinggi"], "cm")
    print("Berat badan     :", mahasiswa_ditemukan["berat"], "kg")

    print("\nMasukkan data baru:")

    data_baru = input_data_mahasiswa()

    mahasiswa_ditemukan.update(data_baru)

    print("\nData mahasiswa berhasil diperbarui!")
