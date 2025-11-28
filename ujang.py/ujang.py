print("    KERJAAN LU BIAR DIGAJI    ")

#input data karyawan
nama_karyawan = input("Nama Karyawan : ")
golongan =int(input("golongan [1/2/3] : "))
pendidikan =input("pendidikan [SMK/D3/s1] : ")
gaji_pokok=int(input("masukan jumlah gaji : "))
jam_kerja =int(input("jumlah jam kerja : "))


#gaji pokok

lembur = 0
uang_lembur = int(input("masukan uang lembur :"))

if jam_kerja > 8 : 
    lembur = (jam_kerja- 8)*uang_lembur

                        
tunjangan_golongan = 0
if golongan == "1" : 
    tunjangan_golongan = 0.10*gaji_pokok
elif golongan == "2" : 
    tunjangan_golongan = 0.20*gaji_pokok
elif golongan == "3" : 
    tunjangan_golongan = 0.30*gaji_pokok

if pendidikan == "SMK" : 
    tunjangan_pendidikan = 0.025*gaji_pokok
elif pendidikan == "D3" : 
    tunjangan_pendidikan = 0.10*gaji_pokok
elif pendidikan == "S1" : 
    tunjangan_pendidikan = 0.20*gaji_pokok
else : 
    print("ga valid.")

#total gaji
total_gaji = gaji_pokok + tunjangan_golongan + tunjangan_pendidikan + lembur

#hasil
print("nama_karyawan : ", nama_karyawan)
print("golongan : ", golongan)
print("pendidikan : ", pendidikan)
print("gaji : ", gaji_pokok)
print("total_gaji :", total_gaji)
print("jam_lembur : ", lembur)