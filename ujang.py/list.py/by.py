# ==========================
# Program Input Nilai Mahasiswa
# ==========================

# list kosong untuk menyimpan data
list_nama = []
list_nim = []
list_uts = []
list_uas = []
list_tugas_1 = []
list_tugas_2 = []
list_nilai_absen = []
list_jumlah_tugas = []
list_jumlah = []
list_grade = []

# jumlah data yang ingin dimasukkan
ulang = 1

print("===== INPUT DATA NILAI MAHASISWA =====\n")

for i in range(ulang):
    print(f"Data ke-{i + 1}")
    nama = input("Masukkan Nama\t\t: ")
    nim = input("Masukkan NIM\t\t: ")
    uts = int(input("Masukkan Nilai UTS\t: "))
    uas = int(input("Masukkan Nilai UAS\t: "))
    tugas_1 = int(input("Masukkan Nilai Tugas 1\t: "))
    tugas_2 = int(input("Masukkan Nilai Tugas 2\t: "))
    absen = int(input("Masukkan Nilai Absen\t: "))
    print("-" * 50)

    # hitung rata-rata tugas dan total nilai akhir
    rata_tugas = (tugas_1 + tugas_2) / 2
    total = (uts * 0.30) + (uas * 0.40) + (rata_tugas * 0.20) + (absen * 0.10)

    # tentukan grade
    if total >= 80:
        grade = "A"
    elif total >= 70:
        grade = "B"
    elif total >= 60:
        grade = "C"
    elif total >= 50:
        grade = "D"
    else:
        grade = "E"

    # simpan semua hasil ke list
    list_nama.append(nama)
    list_nim.append(nim)
    list_uts.append(uts)
    list_uas.append(uas)
    list_tugas_1.append(tugas_1)
    list_tugas_2.append(tugas_2)
    list_nilai_absen.append(absen)
    list_jumlah_tugas.append(rata_tugas)
    list_jumlah.append(total)
    list_grade.append(grade)

# tampilkan hasil akhir
print("\n==================== HASIL NILAI MAHASISWA ====================")
print(f"{'No':<3} {'Nama':<12} {'NIM':<8} {'UTS':<4} {'UAS':<4} {'T1':<4} {'T2':<4} " #<
      f"{'Rata Tugas':<12} {'Absen':<6} {'Total':<8} {'Grade':<6}")
print("-" * 80) #cetak tanda strip (-) sebanyak 80 kali

# tampilkan data hasil input
for i in range(ulang):
    print(f"{i+1:<3} {list_nama[i]:<12} {list_nim[i]:<8} {list_uts[i]:<4} {list_uas[i]:<4} "
          f"{list_tugas_1[i]:<4} {list_tugas_2[i]:<4} {list_jumlah_tugas[i]:<12.2f} "
          f"{list_nilai_absen[i]:<6} {list_jumlah[i]:<8.2f} {list_grade[i]:<6}")

print("-" * 80) #cetak tanda strip (-) sebanyak 80 kali
print("TERIMA KASIH SEMUA 🙏")
