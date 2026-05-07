import random
opsi = ["batu", "gunting", "kertas"]

player = input("Pilih: batu, gunting, atau kertas? ").lower()
if player not in opsi:
    print("Pilihan tidak valid. Harus: batu, gunting, atau kertas.")
else:
   komputer = random.choice(opsi)
   print("Komputer memilih:", komputer)

if player == komputer:
  print("Hasil: Seri!")
elif (player == "batu" and komputer == "gunting") or \
     (player == "gunting" and komputer == "kertas") or \
     (player == "kertas" and komputer == "batu"):
    print("Hasil: Kamu menang!")
else:
  print("Hasil: Komputer menang!")