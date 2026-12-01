#1 zadaniye
import random
import time


list_1 = []
list_2 = []
list_3 = []


for i in range(10000):
    list_1.append(random.randint(0, 10000))
    list_2.append(random.randint(0, 10000))
    list_3.append(random.randint(0, 10000))

searching_num = random.randint(0, 10000)
list_1[10] = searching_num
list_2[5000] = searching_num
list_3[9999] = searching_num

def lin_pishyk(num, listttt):
    start = time.time()
    konez = 0
    for i in listttt:
        if i == num:
            konez = time.time()
            return f"{num}, {start}, {konez} "



print(lin_pishyk(searching_num,list_1 ))
print(lin_pishyk(searching_num,list_2))
print(lin_pishyk(searching_num,list_3))








