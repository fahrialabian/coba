print(" PERHITUNGAN NILAI ")

import pandas as pd
# variable yg menggunakan list/matriks
list_nama=[]
list_nim=[]
list_uts=[]
list_uas=[]
list_tugas_1=[]
list_tugas_2=[]
list_nilai_absen=[]
list_jumlah_tugas=[]
list_tugas=[]
list_jumlah=[]
list_grade=[]
list_rata_tugas=[]
list_nilai_akhir=[]

#kode program
ulang = 2
for i in range(ulang) : 
    print("data ke - " + str(i+1))
    list_nama.append(input("masukan nama anda : "))
    list_nim.append(input("masukan nim anda : "))
    list_uts.append(int(input("masukan nila i uts anda : ")))
    list_uas.append(int(input("masukan nilai uas anda : ")))
    list_tugas_1.append(int(input("masukan nilai tugas 1 anda : ")))
    list_tugas_2.append(int(input("masukan nilai tugas 2 anda : ")))
    list_nilai_absen.append(int(input("masukan nilai absen anda : ")))
   
#proses
for i in range(ulang):
    list_jumlah_tugas.append((list_tugas_1[i]+list_tugas_2[i])/2)

    list_tugas.append((list_tugas_1[i]+list_tugas_2[i])*0.30)
    list_jumlah.append((list_uts[i]*0.30)+(list_uas[i]*0.40)+(list_jumlah_tugas[i]*0.20)+(list_nilai_absen[i]*0.10))

    list_nilai_akhir.append((list_uts[i] * 0.30) + (list_uas[i] * 0.40) + (list_jumlah_tugas[i] * 0.20) + (list_nilai_absen[i] * 0.10))

    # print(list_uts[i]*0.30)
    # print(list_uas[i]*0.40)
    # print(list_jumlah_tugas[i]*0.20)
    # print(list_nilai_absen[i]*0.10)



for i in range(ulang):

    if list_jumlah[i] >=80 :
        list_grade="a"
    elif list_jumlah[i] >=70 :
        list_grade="b"
    elif list_jumlah[i] >= 60 :
        list_grade="c"
    else : 
        list_grade="e"
    


tamu = {
"nama" : list_nama,
"nim" : list_nim,
"uts" : list_uts,
"uas" : list_uts,
"tugas 1" : list_tugas_1,
"tugas 2" : list_tugas_2,
"nilai absen" : list_nilai_absen,
"jumlah tugas" : list_jumlah,
"tugas" : list_tugas,
"nilai akhir" : list_jumlah,
"grade" : list_grade
}
data_tamu=pd.DataFrame(tamu)

#cetak
# print("DAFTAR NILAI MAHASISWA".center(80))
print("-------------------------------------------------------------------------")
print("---------------------------DAFTAR NILAI----------------------------------")
print(data_tamu)
print("-------------------------------------------------------------------------")




#catatan tambahan tugas tugas
#1.ditambah nilai  tugas (inputannya ada 2, tugas 1 dan tugas 2)
#2. uts 30%, uas 40% , sisanya nilai tugas setelah jumlah , jumlah tugas 30%
#3.  nilai rata rata (jumlah tugas)

#tambahan
#4.tambahkan nilai absen



