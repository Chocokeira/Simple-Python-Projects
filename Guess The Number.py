import random

angka_random = random.randint(1,100)
ronde = 0
max_ronde = 5

print('=====GAME TEBAK ANGKA=====')
print('Tebak Angka yang Saya Pikirkan, dari 1-100')
print('Kesempatan Anda = ' + str(max_ronde))

while(ronde < max_ronde):
    tebakan = int(input('Tebakan Anda: '))
    ronde += 1

    if (tebakan < angka_random):
        print('Coba Naikkan Nilainya!')
    elif (tebakan > angka_random):
        print('Coba Kecilkan Nilainya!')
    else:
        print('Selamat!, Jawaban Anda Benar ^^')
        break
    print ('Kesempatan Tersisa: ' + str(max_ronde - ronde))
    print('======================')

print('Kesempatan Telah Habis, Silahkan Coba Lagi')
print('Angka yang Saya Pikirkan Adalah = ' + str(angka_random))


