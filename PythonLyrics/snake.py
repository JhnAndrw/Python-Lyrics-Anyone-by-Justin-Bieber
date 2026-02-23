import pygame
import time
import sys
from colorama import init, Fore


init(autoreset=True, strip=False, convert=True)  # Ensure color codes work on Windows

AUDIO_FILE = "anyone.mp3"

lyrics = [
    (Fore.WHITE, "", 1.3),
    (Fore.YELLOW, "You say that I won't lose you 💛🤝", 0.1),
    (Fore.CYAN, "But you can't predict the future 🔮⏳", 0.1),
    (Fore.GREEN, "So, just hold on like you will never let go 🤗❤️", 2.2),
    (Fore.MAGENTA, "Yeah, if you ever move on without me 💔🚶", 3.1),
    (Fore.BLUE, "I need to make sure you know 📝👀", 1.4),
    (Fore.YELLOW, "that 📌", 0.2),
    (Fore.RED, "You ❤️", 1.1),
    (Fore.WHITE, "", 0.0),
    (Fore.MAGENTA, "are the only one I'll ever love 💕🌎", 1.5),
    (Fore.WHITE, "(I gotta tell ya, gotta tell ya) 📣🗣️", 1.4),
    (Fore.CYAN, "Yeah, you, if it's not you, it's not anyone 💘🚫👤", 2.4),
    (Fore.WHITE, "(I gotta tell ya, gotta tell ya) 📣🗣️", 1.5),
    (Fore.YELLOW, "Looking back on my life 📜🔙", 0.5),
    (Fore.GREEN, "You're the only good I've ever done (ever done) 🌟👏", 3.9),
    (Fore.MAGENTA, "Yeah, you, if it's not you, it's not anyone (anyone) 💖🚫👥", 4.9),
    (Fore.RED, "not anyone 🚫👤", 1.5),
    (Fore.WHITE, "", 0.0),
]

def type_text(color, text, delay_between_lines):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(0.05)  # speed per letter
    print()  # move to next line
    time.sleep(delay_between_lines)

try:
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play()
except pygame.error as e:
    print(Fore.RED + f"Error loading or playing audio file '{AUDIO_FILE}': {e}")
    print(Fore.YELLOW + "Continuing without audio playback.")

for color, text, delay in lyrics:
    type_text(color, text, delay)

while pygame.mixer.music.get_busy():
    time.sleep(0.1)

pygame.mixer.music.stop()