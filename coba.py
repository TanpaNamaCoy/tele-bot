import time
import sys
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def animate_text(text, delay=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def sing_song():
    lyrics = [
        ("Awalnya ku", 0.001, 0.09),
        ("Coba cobain", 1.03, 0.07),
        ("Tapi ku ketagihan", 2.90, 0.09),
        ("Ku bilang aamiin", 4.50, 0.07),
        ("Sampai ke pelaminan", 6.00, 0.09),
        ("Jangan di samain", 7.70, 0.09),
        ("Sama mantanmu bajingan", 9.04, 0.07),
        ("Ulang lagi...",11.50, 0.06),
        ("Ku cari yang lain",12.70, 0.08)
    ]

    start_time = time.time()
    for lyric, delay, speed in lyrics:
        now = time.time()
        wait_time = delay - (now - start_time)
        if wait_time > 0:
            time.sleep(wait_time)
        animate_text(lyric, speed)

if __name__ == "__main__":
    clear()
    sing_song()