from datetime import date, datetime, timedelta
RENTANG_HARI = 14
GARIS = "-" * 40

def ambil_tanggal_hari_ini():
    return date.today()

def ubah_ke_tanggal(teks):
    return datetime.strptime(teks, "%d-%m-%Y").date()

def buat_tanggal_ulang_tahun(tahun, bulan, hari):
    try:
        return date(tahun, bulan, hari)
    except ValueError:
        return date(tahun, 2, 28)

def hitung_ulang_tahun_berikutnya(tanggal_lahir, hari_ini):
    ulang_tahun = buat_tanggal_ulang_tahun(hari_ini.year, tanggal_lahir.month, tanggal_lahir.day)
    if ulang_tahun < hari_ini:
        ulang_tahun = buat_tanggal_ulang_tahun(hari_ini.year + 1, tanggal_lahir.month, tanggal_lahir.day)
    return ulang_tahun

def hitung_selisih_hari(tanggal_awal, tanggal_akhir):
    return (tanggal_akhir - tanggal_awal).days

def hitung_usia_berikutnya(tanggal_lahir, ulang_tahun):
    return ulang_tahun.year - tanggal_lahir.year

def format_tanggal(tanggal):
    return tanggal.strftime("%d-%m-%Y")

def ambil_selisih(item):
    return item["selisih"]

def cari_ulang_tahun(data_mahasiswa, hari_ini):
    hasil = []

    for mhs in data_mahasiswa:
        try:
            tanggal_lahir = ubah_ke_tanggal(mhs["tanggal_lahir"])
        except(ValueError, KeyError):
            continue

        ulang_tahun = hitung_ulang_tahun_berikutnya(tanggal_lahir, hari_ini)
        selisih = hitung_selisih_hari(hari_ini, ulang_tahun)

        if 0 <= selisih <= RENTANG_HARI:
            hasil.append({
                "nama" : mhs["nama"],
                "nim": mhs["nim"],
                "tanggal_lahir": tanggal_lahir,
                "ulang_tahun": ulang_tahun,
                "usia": hitung_usia_berikutnya(tanggal_lahir, ulang_tahun),
                "selisih": selisih,
            })

    hasil.sort(key=ambil_selisih)
    return hasil

def tampilkan_hasil(hasil, hari_ini):
    batas_akhir = hari_ini + timedelta(days=RENTANG_HARI)

    print("\n=== SIAPA AKAN ULANG TAHUN? ===")
    print(f"Tanggal hari ini : {format_tanggal(hari_ini)}")
    print(f"Periode          : {format_tanggal(hari_ini)} s.d. {format_tanggal(batas_akhir)}")
    print(GARIS)

    if len(hasil) == 0:
        print("Tidak ada mahasiswa yang akan berulang tahun")
        print(f"dalam {RENTANG_HARI} hari ke depan.")
        return

    nomor = 1
    for item in hasil:
        print(f"{nomor}. {item['nama']}")
        print(f"   NIM           : {item['nim']}")
        print(f"   Tanggal lahir : {format_tanggal(item['tanggal_lahir'])}")
        print(f"   Ulang tahun   : {format_tanggal(item['ulang_tahun'])}")
        print(f"   Usia          : {item['usia']} tahun")
        if item["selisih"] == 0:
            print("   Sisa waktu    : Hari ini!")
        else:
            print(f"   Sisa waktu    : {item['selisih']} hari lagi")
        print()
        nomor += 1

    print(GARIS)
    print(f"Jumlah mahasiswa yang akan ulang tahun: {len(hasil)}")

def menu_ulang_tahun(data_mahasiswa, hari_ini=None):
    if hari_ini is None:
        hari_ini = ambil_tanggal_hari_ini()

    hasil = cari_ulang_tahun(data_mahasiswa, hari_ini)
    tampilkan_hasil(hasil, hari_ini)

