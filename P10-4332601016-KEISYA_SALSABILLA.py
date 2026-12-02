# Nama lengkap : Keisya Salsabilla
# NIM          : 4332601016
# Kelas        : RKS 1A Regular Pagi

import hashlib


# Soal 1
def hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        isi = f.read()
    return hashlib.sha256(isi).hexdigest()


# Soal 3
def muat_data(nama_berkas):
    try:
        with open(nama_berkas, "r") as f:
            daftar = []
            for baris in f:
                baris = baris.strip()
                if baris != "":
                    daftar.append(baris)
        return daftar
    except FileNotFoundError:
        # kalau ports.txt tidak ada, program tidak error dan mulai dari data kosong
        print(nama_berkas, "tidak ada, mulai dengan data kosong.")
        return []


# Soal 3 (memanggil fungsi di atas saat program mulai)
data_port = muat_data("ports.txt")

while True:
    pilihan = input("Pilih [1/2/3/0]: ")

    if pilihan == "1":
        if len(data_port) == 0:
            print("Belum ada port untuk dicek.")
        else:
            for p in data_port:
                print("Port:", p)

    elif pilihan == "2":
        port_baru = input("Masukkan port baru: ")
        if not port_baru.isdigit():
            print("Port harus berupa angka.")
        elif port_baru in data_port:
            print("Port sudah ada.")
        else:
            data_port.append(port_baru)
            print("Port ditambahkan.")

    # Soal 1
    elif pilihan == "3":
        nama = input("Nama berkas: ")
        nama_baseline = "baseline-" + nama

        try:
            hash_sekarang = hash_berkas(nama)
        except FileNotFoundError:
            print("Berkas", nama, "tidak ditemukan.")
            continue

        try:
            with open(nama_baseline, "r") as f:
                hash_lama = f.read().strip()
            if hash_sekarang == hash_lama:
                print("AMAN:", nama, "tidak berubah.")
            else:
                print("PERINGATAN:", nama, "BERUBAH!")
        except FileNotFoundError:
            with open(nama_baseline, "w") as f:
                f.write(hash_sekarang)
            print("Baseline disimpan ke", nama_baseline)

    elif pilihan == "0":
        print("Keluar dari program.")
        break

    else:
        print("Pilihan tidak valid.")