teks = input("Masukkan kata: ")
for huruf in teks:
    kode_biner = bin(ord(huruf))[2:].zfill(8)
    print(f"{huruf} => {kode_biner}")