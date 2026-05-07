import time
import os
import platform
from colorama import Fore, Style, init

init(autoreset=True)

def clear_screen():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def show_lirik(lirik, judul):
    for eng, indo, warna, jeda in lirik:
        clear_screen()
        print(Fore.MAGENTA + judul + Style.RESET_ALL + "\n")
        print(warna + eng + Style.RESET_ALL)
        print(Fore.WHITE + indo + Style.RESET_ALL + "\n")
        time.sleep(jeda)

def main():
    judul = "\n🎵 Her - JVKE 🎵\n"

    lirik_lagu = [
        ("I'VE RUN FOR MANY MILES", "Aku sudah berlari bermil-mil", Fore.CYAN, 1.7),
        ("TRYING TO FIND LOVE FROM A WOMAN THAT COULD LOVE ME", "Mencoba menemukan cinta dari seorang wanita yang bisa mencintaiku", Fore.CYAN, 3.0),
        ("AND NEVER LEAVE MY SIDE", "Dan tidak pernah meninggalkanku", Fore.CYAN, 1.7),
        ("AND I'VE RUN FOR MANY MILES", "Dan aku sudah berlari bermil-mil", Fore.CYAN, 1.8),
        ("TRYING TO GET AWAY FROM THE THINGS I′M AFRAID OF", "Berusaha menjauh dari hal-hal yang aku takuti", Fore.CYAN, 3.2),
        ("AND EVERYTHING INSIDE", "Dan semua yang ada di dalam", Fore.CYAN, 2.7),
        ("YOU SAY THAT WE'RE ALREADY DONE (DONE)", "Kamu bilang kita sudah selesai (selesai)", Fore.CYAN, 1.6),
        ("BUT WHAT DOES THAT EVEN MEAN?", "Tapi apa artinya itu?", Fore.CYAN, 1.7),
        ("YOU TELL ME TO OPEN MY EYES", "Kau menyuruhku untuk membuka mataku", Fore.CYAN, 1.6),
        ("THANK GOD IT WAS JUST A DREAM", "Alhamdulillah itu hanya mimpi", Fore.CYAN, 1.6),
        ("I GUESS THAT′S HOW YOU KNOW THAT IT'S LOVE", "Kurasa begitulah caramu mengetahui bahwa itu cinta", Fore.CYAN, 1.6),
        ("WHEN YOU'RE SCARED TO DEATH THEY′LL LEAVE", "Ketika kamu takut setengah mati, mereka akan pergi", Fore.CYAN, 1.7),
        ("JUST SAY THAT YOU′LL NEVER LEAVE, NEVER LEAVE", "Katakan saja kau tak akan pernah pergi, tak akan pernah pergi", Fore.CYAN, 2.6),
        ("(BABY, HOLD ME CLOSE) LOOK ME DEAD IN MY EYES", "(Sayang, peluk aku erat) Tatap mataku lekat-lekat", Fore.CYAN, 3.2),
        ("(DEAD IN MY) 'TIL THE DAY THAT I DIE", "(Mati dalam) Sampai hari aku mati", Fore.CYAN, 3.1),
        ("(DEAD INSIDE) I JUST WANNA FEEL ALIVE", "(Mati di dalam) Aku hanya ingin merasa hidup", Fore.CYAN, 3.0),
        ("(WITH YOU, I′M ALIVE) WITH YOU, I'M A -UH", "(Denganmu aku hidup) Denganmu aku hidup -uh", Fore.CYAN, 3.2),
        ("FELL IN LOVE, BUT IT LEFT ME LONELY", "Jatuh cinta tapi membuatku kesepian", Fore.CYAN, 3.6),
        ("TRIED TO TRUST, BUT IT BURNED ME SLOWLY", "Mencoba untuk percaya tapi itu membakarku perlahan", Fore.CYAN, 3.7),
        ("I DIDN′T KNOW WHAT I WAS LOOKING FOR", "Aku tidak tahu apa yang aku cari", Fore.CYAN, 3.9),
        ("'TIL...", "Sampai", Fore.CYAN, 1.0),
        ("I...", "Aku", Fore.CYAN, 1.0),
        ("FOUND...", "Menemukan", Fore.CYAN, 1.0),
    ]
    
    show_lirik(lirik_lagu, judul)

    print(Fore.MAGENTA + "\n_-_ Follow Instagram : @sndi_alpyn _-_\n")

if __name__ == "__main__":
    main()