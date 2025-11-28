#UNIVERSITAN JAYA JAYA

print("                   (J3)JETRI (JAYA JAYA JAYA)                    ")
print("=================================================================")
print("                          FAKULTAS JAHAT                         ")
print("                          FAKULTAS BAIK                          ")
print("=================================================================")

#identitas mahasiswa 
print("\n          IDENTITAS WARGA           ")
print("--------------------------------------")
nik=input("NIK (Nomor Induk Kewarganegaraan) : ")
nama_warga=input("Nama Asli Lau Pakos DERRR : ")

#daftar mata kuliah
print("\n| kode   | Nama Jurusan         | JK    | Keterangan |")
print("=======================================================")
print("| AAA    | Maling Korek         | 2     | Wajib      |")
print("| BBB    | Nyuri Perhatian      | 3     | Wajib      |")
print("| CCC    | Korupsi              | 4     | Wajib      |")
print("| DDD    | Jambret              | 5     | Wajib      |")
print("| EEE    | Warga Biasa          | 6     | Wajib      |")
print("=======================================================")

# #identitas mahasiswa 
# print("\n IDENTITAS MAHASISWA")
# print("----------------------")
# nim=input("NIM (Nomor Induk Mahasiswa) : ")
# nama=input("Nama Mahasiswa : ")

#input data mahasiswa
data_warga = int(input("\n masukan jumlah jurusan yang diambil : "))

kode_kerjaan = []
nama_jurusan = []
jam_kerja = []

for i in range(data_warga) :
    print(f"\ndata Ke - {i+1}")
    kode = input("Masukan Kode Jurusan yang diambil [AAA/BBB/CCC/DDD/EEE] : ").upper()
    Jam_yang_diambil = input("Jumlah Jam Kerja : ")

    if kode == "AAA" : 
        nama = "Maling Korek"
        jam = 2
    elif kode == "BBB" : 
        nama = "Nyuri Perhatian"
        jam = 3
    elif kode == "CCC" : 
        nama = "Korupsi"
        jam = 4
    elif kode == "DDD" : 
        nama = "Jambret"
        jam = 5
    elif kode == "EEE" : 
        nama = "Warga Biasa"
        jam = 6


    kode_kerjaan.append(kode)
    nama_jurusan.append(nama)
    jam_kerja.append(jam)


# #tampilan tabel hasil
#     print("\n              UNIVERSITAS JETRI                        ")
#     print("=========================================================")
#     print(" No  Kode MK      Nama Mata Kuliah    SKS Kelas    Kerterangan")
#     print("=========================================================")

    # total_sks=0
    # for i in range(data_kuliah) : 
    #     print(f"{i+1:<5}{jenis_barang[i]:<10}{harga_barang[i]:<10}{jumlah_barang[i]:<10}{total_harga}")
    #     total_harga +=jumlah_barang[i]

#tampilan table hasil

# Tampilkan hasil akhir
print("\n=========================================================")
print("               KARTU RENCANA JURUSAN (KRJ)                ")
print("=========================================================")
print(f"NIM   : {nik}")
print(f"Nama  : {nama_warga}")
print("---------------------------------------------------------------")
print(" No  | Kode | Nama Jurusan             | Jam Kerja | Keterangan")
print("================================================================")

total_jam_kerja = 0
for i in range(len(kode_kerjaan)):
    print(f" {i+1:<3} | {kode_kerjaan[i]:<4} | {nama_jurusan[i]:<24} | {jam_kerja[i]:<9} | Wajib")
    total_jam_kerja += jam_kerja[i]


print("---------------------------------------------------------")
print(f"Total Jam Kerja yang diambil : {total_jam_kerja}")
print("=========================================================")



