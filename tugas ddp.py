#tugas no1
kendaraan=["Vario", "Motor", 150, "Abu",2]
kendaraan.append(150000)
kendaraan.append("matic")
kendaraan.insert(1, "Honda")
print(kendaraan)

#tugas no2
print("===Alat menghitung luas bangun datar===")
print("pilih 1 untuk menghitung luas persegi")
print("pilih 2 untuk menghitung luas lingkaran")
print("pilih 3 untuk menghitung luas segitiga")

pilihan=int(input("Masukkan pilihan (1|2|3):"))

match pilihan:
  case 1:
    s=int(input("Masukkan panjang sisi persegi:"))
    luas=s*s
    print(f"Luas persegi adalah:{luas}")
  case 2:
    r=int(input("Masukkan jari jari lingkaran:"))
    pi=3.14
    luas=pi*r**2
    print(f"Luas lingkaran adalah:{luas}")
  case 3:
    a=int(input("Masukkan panjang alas segitiga:"))
    t=int(input("Masukkan panjang tinggi segitiga:"))
    luas=a*t/2
    print(f"Luas segitiga adalah:{luas}")

  case _:
    print("Masukkan pilihan dengan benar")

    #Tugas Abdul Rahman
    #Nim 0110126016
    #kelas 1si02