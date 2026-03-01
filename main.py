import random
import os
import time

print("---RULETKA---")
time.sleep(5)
while True:
    shot = random.randint(1, 6)
    if shot == 6:
        os.system('shutdown /s /t 0')