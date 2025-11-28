ulang = 2
data_mahasiswa = []  # menyimpan semua data

for i in range(ulang):
    print("data ke - " + str(i + 1))
    nama = input("masukan nama anda : ")
    nim = input("masukan nim anda : ")
    uts = int(input("masukan nilai uts anda : "))
    uas = int(input("masukan nilai uas anda : "))
    tugas_1 = int(input("masukan nilai tugas 1 anda : "))
    tugas_2 = int(input("masukan nilai tugas 2 anda : "))
    nilai_absen = int(input("masukan nilai absen anda : "))

    jumlah_tugas = (tugas_1 + tugas_2) / 2
    jumlah = (uts * 0.30) + (uas * 0.40) + (jumlah_tugas * 0.20) + (nilai_absen * 0.10)

    print(uts * 0.30)
    print(uas * 0.40)
    print(jumlah_tugas * 0.20)
    print(nilai_absen * 0.10)

    if jumlah >= 80:
        grade = "A"
    elif jumlah >= 70:
        grade = "B"
    elif jumlah >= 60:
        grade = "C"
    else:
        grade = "E"

    data_mahasiswa.append({
        "nama": nama,
        "nim": nim,
        "uts": uts,
        "uas": uas,
        "tugas_1": tugas_1,
        "tugas_2": tugas_2,
        "jumlah_tugas": jumlah_tugas,
        "nilai_absen": nilai_absen,
        "jumlah": jumlah,
        "grade": grade
    })

# tampilkan hasil semua data tanpa enumerate
no = 1
for data in data_mahasiswa:
    print("Data ke -", no)
    print("nama anda adalah %s nim anda adalah %s nilai uts anda adalah %i nilai uas anda adalah %i nilai tugas 1 anda adalah %i nilai tugas 2 anda adalah %i jumlah %.2f grade %s nilai absen %i"
          % (data['nama'], data['nim'], data['uts'], data['uas'], data['tugas_1'], data['tugas_2'], data['jumlah'], data['grade'], data['nilai_absen']))
    print("--------------------TERIMAKASIH SEMUA------------------------------------")
    no += 1  # tambahkan nomor urut
