import random
import os

while True:
    shot = random.randint(1, 6)
    if shot == 6:
        os.system('shutdown /s /t 0')