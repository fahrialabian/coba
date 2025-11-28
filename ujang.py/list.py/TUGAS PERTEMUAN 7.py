#UNIVERSITAN JAYA JAYA

#dunction
def garis():
    print("=" * 54)

def garis_satu():
    print("-" * 54)

#universitas jetri(JAYA JAYA JAYA)
print("                  UNIVERSITAS JETRI                    ")
garis()
print("              FAKULTAS TEKNOLOGI INFORMASI             ")
print("              FAKULTAS SISTEM INFORMASI                ")
garis()

#identitas mahasiswa 
print("\n IDENTITAS MAHASISWA")
garis_satu()
nim=input("NIM (Nomor Induk Mahasiswa) : ")
nama_mahasiswa=input("Nama Mahasiswa : ")

#daftar mata kuliah
print("| kode   | Nama Mata Kuliah     | SKS   | Keterangan |")
garis()
print("| AAA    | Aljabar Linear       | 2     | Wajib      |")
print("| BBB    | Struktur Data        | 3     | Wajib      |")
print("| CCC    | Pemograman Objek     | 4     | Wajib      |")
print("| DDD    | Sistem Operasi       | 5     | Wajib      |")
print("| EEE    | Kewirausahaan        | 6     | Wajib      |")
garis()

# #identitas mahasiswa 
# print("\n IDENTITAS MAHASISWA")
# print("----------------------")
# nim=input("NIM (Nomor Induk Mahasiswa) : ")
# nama=input("Nama Mahasiswa : ")

#input data mahasiswa
data_kuliah = int(input("\n masukan jumlah mata kuliah yang diambil : "))

kode_matkul = []
nama_matkul = []
sks_matkul = []

for i in range(data_kuliah) :
    print(f"\ndata Ke - {i+1}")
    kode = input("Masukan Kode Mata KUliah [AAA/BBB/CCC/DDD/EEE] : ").upper()
    kelas = input("Jumlah SKS : ")

    if kode == "AAA" : 
        nama = "Aljabar Linear"
        sks = 2
    elif kode == "BBB" : 
        nama = "Struktur Data"
        sks = 3
    elif kode == "CCC" : 
        nama = "Pemograman Objek"
        sks = 4
    elif kode == "DDD" : 
        nama = "Sistem Informasi"
        sks = 5
    elif kode == "EEE" : 
        nama = "Kewirausahaan"
    else : 
        nama = "kode salah"
        sks = 0


    kode_matkul.append(kode)
    nama_matkul.append(nama)
    sks_matkul.append(sks)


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

garis()
print()
print("               KARTU RENCANA STUDI (KRS)                 ")
garis()
print(f"NIM   : {nim}")
print(f"Nama  : {nama_mahasiswa}")
garis()
print(" No  | Kode | Nama Mata Kuliah       | SKS | Keterangan")
garis_satu()

total_sks = 0
for i in range(len(kode_matkul)):
    print(f" {i+1:<3} | {kode_matkul[i]:<4} | {nama_matkul[i]:<22} | {sks_matkul[i]:<3} | Wajib")
    total_sks += sks_matkul[i]


garis_satu()
print(f"Total SKS yang diambil : {total_sks}")
garis()



