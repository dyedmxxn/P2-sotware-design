import random
import os
import time
import platform


print("---RULETKA---")
time.sleep(5)

plat = platform.system()

while True:
    shot = random.randint(1, 6)
    if shot == 6:
        if plat == "Linux":
            os.system("poweroff")
        else:
            os.system('shutdown /s /t 0')
