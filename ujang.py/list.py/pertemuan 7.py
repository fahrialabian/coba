#program struk pembelian
print("           ALFAMART UYEEE           ")
print("====================================")
print("Kode     Jenis Barang     Harga (RP)")
print("====================================")
print("A        Aquviva          3500")
print("F        Frestea          4700")

#inisisalilsasi list
kode_barang=[]
jenis_barang=[]
harga_barang=[]
jumlah_barang=[]

# #input jenis barang(kuantitas)
# kuantitas = int(input("\n Berapa Barang Yang Dibeli : "))

#input data pembelian
kuantitas = int(input("\n Berapa Barang Yang Dibeli : "))

for i in range(kuantitas) :
    print(f"\nJenis Ke - {i+1}")
    kode = input("Kode Barang [A/F] : ").upper()
    jumlah = int(input("Banyak Barang : "))

    if kode == "A" : 
        nama = "Aquviva"
        harga = 3500
    elif kode == "F" : 
        nama = "Frestea"
        harga = 4700
    else : 
        nama = "kode salah"
        harga = 0

    kode_barang.append(kode)
    jenis_barang.append(nama)
    harga_barang.append(harga)
    jumlah_barang.append(jumlah * harga)

    #tampilan tabel hasil
    print("\n              ALFAMART UYEEE                           ")
    print("=========================================================")
    print("No     Jenis Barang     Harga     Banyak     Jumlah Harga")
    print("=========================================================")

    total_harga=0
    for i in range(kuantitas) : 
        print(f"{i+1:<5}{jenis_barang[i]:<10}{harga_barang[i]:<10}{jumlah_barang[i]:<10}{total_harga}")
        total_harga +=jumlah_barang[i]

    # print("============================================================================")

    #hitung pajak dan total
    pajak = total_harga * 0.1
    total_bayar = total_harga + pajak
    

    print(f"Total Harga         : RP. {int(total_harga)}")
    print(f"Pajak 10%           : RP. {int(pajak)}")
    print(f"Total Bayar         : RP. {int(total_bayar)}")

#input uang bayar dan hitung kembalian
uang_bayar =(int(input("Masukan Uang Bayar : ")))
kembalian = uang_bayar - total_bayar

print(f"Kembali Pembeli      :RP. {int(kembalian)}")
print("===========================================================")
print("Terima Kasih telah memblei di ALFAMART UYEEE")

