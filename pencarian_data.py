def cari_mahasiswa(data_mahasiswa, nim):
    nim = nim.strip().upper()

    for mahasiswa in data_mahasiswa:
        if mahasiswa["nim"].strip().upper() == nim:
            return mahasiswa

        return None
