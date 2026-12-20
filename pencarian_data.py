def cari_mahasiswa(data_mahasiswa, nim):
    nim = nim.strip().upper()

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"].strip().upper() == nim:
            return mahasiswa

        return None

def tampilkan_detail_mahasiswa(mahasiswa):
    print ("===========================================")
    print (" DETAIL DATA DIRI MAHASISWA")
    print ("============================================")

    print(f"NIM             : {mahasiswa['nim']}")
    print(f"Nama            : {mahasiswa['nama']}")
    print(f"Alamat          : {mahasiswa['alamat']}")
    print(f"Tanggal Lahir   : {mahasiswa['tanggal_lahir']}")
    print(f"Gender          : {mahasiswa['gender']}")
    print(f"Nomor HP        : {mahasiswa['no_hp']}")
    print(f"Golongan Darah  : {mahasiswa['golongan_darah']}")
    print(f"Tinggi Badan    : {mahasiswa['tinggi']} cm")
    print(f"Berat Badan     : {mahasiswa['berat']} kg")

    print("==============================================")


def menu_cari_data(data_mahasiswa):
    print("==============================================")
    print(" CARI DATA MAHASIWA BERDASAR NIM")
    print("===============================================")

    nim = input("Masukkan NIM Mahasiswa : ").strip()

    mahasiswa = cari_mahasiswa(data_mahasiswa, nim)

    if mahasiswa is not None:
        print("Data Mahasiswa Tersedia")
        tampilkan_detail_mahasiswa(mahasiswa)
    else:
        print("Data Mahasiswa Tidak Ada")

def tampilkan_seluruh_data(data_mahasiswa):
    print("===============================================")
    print( "DATA SEMUA MAHASISWA")
    print("===============================================")

    if len(data_mahasiswa) == 0:
        print("Data Mahasiswa Kosong")
        return

    for nomor, mahasiswa in enumerate(data_mahasiswa, start=1):
        print(f"Data Mahasiswa ke-{nomor}")
        tampilkan_detail_mahasiswa(mahasiswa)

    print(f"Jumlah seluruh Mahasiswa : {len(data_mahasiswa)}")
    print("===============================================")

    