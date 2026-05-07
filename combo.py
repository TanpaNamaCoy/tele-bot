print ('=' * 28)
print ('| konversi Biner            |')
print ('=' * 28)
print ('| 1. Teks ke Biner          |')
print ('| 2. Angka desimal ke Biner |')
print ('| 3. Biner ke Teks          |')
print ('=' * 28)

operasi = int(input('Pilih operasi (1/2/3):'))

if operasi == 1:
  teks = input("Masukkan kata: ")
  for huruf in teks:
    kode_biner = bin(ord(huruf))[2:].zfill(8)
    print(f"{huruf} => {kode_biner}")
  
elif operasi == 2:
  angka = int(input('Bilangan bulat: '))
  biner = bin(angka)
  print(biner[2:])
  
elif operasi == 3:
  biner_input = input('Masukan kode biner, pisahkan setiap byte menggunakan spasi:')
  hasil = ''
  biner_list = biner_input.split()
  for b in biner_list:
    if len(b) == 8 and set(b).issubset({'0', '1'}):
            huruf = chr(int(b, 2))
            hasil += huruf
    else:
      print(f"Biner tidak valid: {b}")
      break
  else:
     print("Hasil teks:", hasil)

else:
    print('Ga ada di opsi')