def kata_ke_biner(teks):
    hasil = []
    for huruf in teks:
        ascii_code = ord(huruf)
        biner = format(ascii_code, '08b')
        hasil.append(biner)
    return ' '.join(hasil)

kata = input("Masukkan kata: ")
print(kata_ke_biner(kata))