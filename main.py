# створено на пайтанє 3

import random
import os
import time
import platform

print("Created on paiton 3.14")
time.sleep(3)


print("---RULETKA---") # це рулетка якшо шо
time.sleep(5)


plat = platform.system()


while True:
    shot = random.randint(1, 6)
    if shot == 6:
        if plat == "Linux": # тут якшо шо лінух
            os.system("poweroff")
        else:
            os.system('shutdown /s /t 0') # тут нє

