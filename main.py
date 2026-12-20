from managemen_data import tambah_data, hapus_data, edit_data
from ulang_tahun import menu_ulang_tahun

data_mahasiswa = []

while True:
    print("1. Tambah Data")
    print("2. Hapus Data")
    print("3. Edit Data")
    print("4. Cari Data")
    print("5. Tampil Semua Data")
    print("6. Rekomendasi Donor Darah")
    print("7. Siapa Akan Ulang Tahun?")
    print("8. Exit")

    print("======================================")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_data(data_mahasiswa)

    elif pilihan == "2":
        hapus_data(data_mahasiswa)

    elif pilihan == "3":
        edit_data(data_mahasiswa)

    elif pilihan == "7":
        menu_ulang_tahun(data_mahasiswa)

    elif pilihan == "8":
        print("Terima kasih telah menggunakan aplikasi!")
        break

    else:
        print("Pilihan tidak valid!")