def cari_mahasiswa(data_mahasiswa, nim):
    nim = nim.strip().upper()

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"].strip().upper() == nim:
            return mahasiswa

        return None

def tampilkan_detail_mahasiswa(mahasiswa)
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


