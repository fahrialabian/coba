#variable yang berulang menggunankan list/matriks
list_nama=[]
list_nim=[]
list_uts=[]
list_uas=[]
list_total=[]

ulang=2
for i in range(ulang):
    print("data ke- " + str(i+1))
    list_nama.append(input("masukan nama anda :"))
    list_nim.append(input("masukan nim anda : "))
    list_uts.append(int(input("masukan nilai uts anda : ")))
    list_uas.append(int(input("masukan nilai uas anda : ")))

#proses 
for i in range(ulang):
    list_total.append(list_uts[i] + list_uas[i]/2)

#cetak
print("-----------------------------------")
print("nama   nim   nilai UTS   nilai UAS ")
print("-----------------------------------")

for i in range(ulang):
  print("%s\%s\t%i\t\t%i\t\t\t%i" % (list_nama[i],list_nim[i],list_uts[i],list_uas[i],list_total[i]))