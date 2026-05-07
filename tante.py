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
        ("Sudah terbiasa terjadi tante", 0.01, 0.08),
        ("Teman datang ketika lagi butuh saja", 3.03, 0.09),
        ("Coba kalau lagi susah", 6.09, 0.08),
        ("Mereka semua menghilangg", 10.09, 0.07),
        ("Apakah", 10.02, 0.05),
        ("Spek standart seperti ini", 12.09, 0.05),
        ("Yang para pemirsa inginkan", 14.00, 0.05),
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