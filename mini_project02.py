import os

# [FUNGSI] : Membersihkan layar terminal antarmuka
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

#tambhkan data
def validasi_nim_input(pesan_input="Masukkan NIM : "):

    nim = input(pesan_input).strip()

    if not nim:
        print("PERINGATAN: Input NIM kosong.")
        return None

    if not nim.isdigit():
        print("PERINGATAN: NIM harus berupa angka!")
        return None
    
    if len(nim) != 12:
        print("PERINGATAN: NIM Harus terdiri dari 12 ANGKA!")
        return None
    return nim


# Membaca dan memuat data dari file eksternal
def baca_file(nama_file):
    data_mahasiswa = {}
    try:

        with open(nama_file, "r") as file:
            for baris in file:
                if baris.strip(): 
                    nim, nilai = baris.strip().split(",")
                    data_mahasiswa[nim] = float(nilai)
    except FileNotFoundError:
       
        print("PERINGATAN: File tidak ada.")
        print("Membuat file baru...")
        with open(nama_file, "w") as file:
            pass
    except ValueError:
        
        print("PERINGATAN: Format data dalam file tidak valid.")
    return data_mahasiswa


# Menyimpan data dari memori ke file eksternal
def simpan_file(nama_file, data_mahasiswa):

    if not data_mahasiswa:
        print("PERINGATAN: Data kosong. Tidak ada yang disimpan.")
        return
    try:
       
        with open(nama_file, "w") as file:
            for nim, nilai in data_mahasiswa.items():
                file.write(f"{nim},{nilai}\n")
        print("Data berhasil disimpan.")
    except Exception as e:
       
        print("TERJADI KESALAHAN:", e)


# Menambahkan entri data baru ke dalam memori
def tambah_data(data_mahasiswa):
    nim = validasi_nim_input()
    if not nim:
        return

    if nim in data_mahasiswa:
        print("PERINGATAN: Duplikasi NIM. Data gagal ditambahkan!")
        return

    # Perulangan validasi nilai
    while True:
        try:
            nilai = float(input("Masukkan Nilai (0-100) : "))

            if nilai < 0 or nilai > 100:
                print("PERINGATAN: Nilai harus berada pada rentang 0 sampai 100!")
                continue

            break   # keluar dari perulangan jika nilai valid

        except ValueError:
            print("PERINGATAN: Input nilai harus berupa angka!")

    data_baru = {nim: nilai}
    data_baru.update(data_mahasiswa)
    data_mahasiswa.clear()
    data_mahasiswa.update(data_baru)

    print("Data berhasil ditambahkan.")

# [FUNGSI] : Menampilkan seluruh entri data di layar
def tampilkan_data(data_mahasiswa):
   
    if not data_mahasiswa:
        print("PERINGATAN: Data kosong.")
        return
   
    print("\n===== DAFTAR NILAI MAHASISWA =====")
    for nim, nilai in data_mahasiswa.items():
        print(f"NIM : {nim} | Nilai : {nilai}")

# [FUNGSI] : Mengurutkan data nilai menggunakan Insertion Sort
def sorting_nilai(data_mahasiswa):

    if not data_mahasiswa:
        print("PERINGATAN: Data kosong.")
        return []

    daftar_nilai = list(data_mahasiswa.items())

    for i in range(1, len(daftar_nilai)):
        kunci = daftar_nilai[i]
        j = i - 1
        while j >= 0 and daftar_nilai[j][1] > kunci[1]:
            daftar_nilai[j + 1] = daftar_nilai[j]
            j -= 1
        daftar_nilai[j + 1] = kunci
    return daftar_nilai


# [FUNGSI] : Mencari nilai spesifik berdasarkan kunci (NIM)
def cari_data(data_mahasiswa):

    if not data_mahasiswa:
        print("PERINGATAN: Data kosong.")
        return

    # [PROSES] Menampilkan seluruh data mahasiswa
    print("\n===== DAFTAR DATA MAHASISWA =====")
    for nim, nilai in data_mahasiswa.items():
        print(f"NIM : {nim} | Nilai : {nilai}")

    # [PROSES] Meminta input NIM
    while True:
        nim = input("\nMasukkan NIM yang dicari (0 untuk batal) : ").strip()

        # Membatalkan pencarian
        if nim == "0":
            print("Pencarian dibatalkan.")
            return

        # Validasi NIM
        if not nim:
            print("PERINGATAN: Input NIM kosong.")
            continue

        if not nim.isdigit():
            print("PERINGATAN: NIM harus berupa angka!")
            continue

        if len(nim) != 12:
            print("PERINGATAN: NIM harus terdiri dari 12 ANGKA!")
            continue

        # Keluar dari perulangan jika NIM valid
        break

    if nim in data_mahasiswa:
        print("\n===== DATA DITEMUKAN =====")
        print(f"NIM   : {nim}")
        print(f"Nilai : {data_mahasiswa[nim]}")
    else:
        print("DATA TIDAK DITEMUKAN!")

#fungsi hapus data 
# [FUNGSI] : Menghapus entri data spesifik dari memori
def hapus_data(data_mahasiswa):
    
    if not data_mahasiswa:
        print("PERINGATAN: Data kosong.")
        return

    print("\n===== DAFTAR DATA MAHASISWA =====")
    for nim, nilai in data_mahasiswa.items():
        print(f"NIM : {nim} | Nilai : {nilai}")

    # [PROSES] Meminta NIM yang akan dihapus
    while True:
        nim = input("\nMasukkan NIM yang akan dihapus (0 untuk batal) : ").strip()

        # Membatalkan proses
        if nim == "0":
            print("Penghapusan dibatalkan.")
            return

        # Validasi input
        if not nim:
            print("PERINGATAN: Input NIM kosong.")
            continue

        if not nim.isdigit():
            print("PERINGATAN: NIM harus berupa angka!")
            continue

        if len(nim) != 12:
            print("PERINGATAN: NIM harus terdiri dari 12 ANGKA!")
            continue

        # Jika valid keluar dari perulangan
        break

    # [PROSES] Mencari data yang akan dihapus
    if nim in data_mahasiswa:
        print("\n===== DATA YANG AKAN DIHAPUS =====")
        print(f"NIM   : {nim}")
        print(f"Nilai : {data_mahasiswa[nim]}")

        konfirmasi = input("\nYakin ingin menghapus data ini? (Y/T) : ").upper()

        if konfirmasi == "Y":
            del data_mahasiswa[nim]
            print("Data berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")
    else:
        print("DATA TIDAK DITEMUKAN!")

#fungsi edit data
def edit_data(data_mahasiswa):

    if not data_mahasiswa:
        print("PERINGATAN: Data Kosong.")
        return
    
    print("\n===== DAFTAR DATA MAHASISWA =====")
    for nim, nilai in data_mahasiswa.items():
        print(f"NIM : {nim} | Nilai : {nilai}")

    nim = validasi_nim_input("\nMasukkan NIM yang akan diedit : ")

    if not nim:
        return
    
    if nim not in data_mahasiswa:
        print("DATA TIDAK DITEMUKAN!")
        return
    
    print(f"\nNilai Lama : {data_mahasiswa[nim]}")

    while True:
        try:
            nilai_baru = float(input("Masukka Nilai Baru (0-100) : "))

            if nilai_baru < 0 or nilai_baru > 100:
                print("PERINGATAN: Nilai harus 0 sampai 100!")
                continue

            break
        except ValueError:
            print("PERINGATAN: Input harus berupa angka!")

    data_mahasiswa[nim] = nilai_baru

    nilai = data_mahasiswa.pop(nim)

    data_baru = {nim: nilai}
    data_baru.update(data_mahasiswa)

    data_mahasiswa.clear()
    data_mahasiswa.update(data_baru)
    print("Data berhasil diperbarui.")

# [FUNGSI] : Menghitung parameter statistik dasar dari data
def statistik_data(data_mahasiswa):

    if not data_mahasiswa:
        print("PERINGATAN: Data kosong.")
        return
    # [PROSES] Kalkulasi fungsi agregasi
    total_data = len(data_mahasiswa)
    rata_rata = sum(data_mahasiswa.values()) / total_data
    nilai_tertinggi = max(data_mahasiswa.values())
    nilai_terendah = min(data_mahasiswa.values())
    # [PROSES] Menampilkan hasil analisis ke layar
    print("\n===== STATISTIK DATA =====")
    print("Total Mahasiswa :", total_data)
    print("Rata-rata Nilai :", round(rata_rata, 2))
    print("Nilai Tertinggi :", nilai_tertinggi)
    print("Nilai Terendah  :", nilai_terendah)


# [FUNGSI] : Menampilkan daftar perintah yang tersedia
def tampilkan_menu():
    print("\n===== MINI PROJECT NILAI MAHASISWA =====")
    print("1. Tambah Data")
    print("2. Tampilkan Data")
    print("3. Sorting Nilai")
    print("4. Cari Data")
    print("5. Hapus Data")
    print("6. Edit Data")
    print("7. Statistik Data")
    print("8. Simpan Data")
    print("9. Keluar")

# [FUNGSI] : Inisialisasi program dan perulangan sistem
def main():

    clear_screen()
    print("====== PROGRAM_MINI_PROJECT_02 ======")
    print("======  Rahmadi_552012105009   ======")

    nama_file = "HASIL_PROJECT02.csv"
    data_mahasiswa = baca_file(nama_file)

    while True:
        tampilkan_menu()
        pilih = input("Pilih Menu : ").strip()

        if pilih not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("PERINGATAN: Input tidak valid. HARUS ANGKA DARI 1-9!")
            continue

        if pilih == "1":
            tambah_data(data_mahasiswa)

        elif pilih == "2":
            tampilkan_data(data_mahasiswa)

        elif pilih == "3":
            hasil = sorting_nilai(data_mahasiswa)
            if hasil:
                print("\n===== DATA TERURUT BERDASARKAN NILAI =====")
                for nim, nilai in hasil:
                    print(f"{nim} : {nilai}")

        elif pilih == "4":
            cari_data(data_mahasiswa)

        elif pilih == "5":
            hapus_data(data_mahasiswa)

        elif pilih == "6":
            edit_data(data_mahasiswa)

        elif pilih == "7":
            statistik_data(data_mahasiswa)

        elif pilih == "8":
            simpan_file(nama_file, data_mahasiswa)

        elif pilih == "9":
            print("Program dihentikan. Memori dibersihkan. Terima Kasih.")
            break


if __name__ == "__main__":
    main()

#kompleksitasnya
# ALASAN TEKNIS :
# Operasi paling berat (bottleneck) dalam seluruh rangkaian program 
# di atas terletak pada fungsi 'sorting_nilai' (Insertion Sort). 
# Karena terdapat perulangan di dalam perulangan (nested loop),
# semakin besar jumlah mahasiswa (n), maka beban kalkulasinya akan 
# tumbuh secara kuadratik. Berdasarkan hukum Big-O (Mencari tingkat 
# pertumbuhan tertinggi dalam algoritma), tingkat kuadratik O(n^2)
# selalu lebih dominan dan "menelan" kompleksitas konstan O(1) 
# ataupun kompleksitas linear O(n).