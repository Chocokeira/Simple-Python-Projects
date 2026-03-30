
motor = ['5000', 'mtr']
mobil = ['10000', 'mbl']
truk = ['15000', 'trk']

def diskon(kendaraan):
    biayaparkir = float(kendaraan[0])
    match kendaraan[1]:
        case 'mtr':
            return biayaparkir - biayaparkir  * 0.3
        case 'mbl':
            return biayaparkir - biayaparkir * 0.5
        case 'trk':
            return biayaparkir - biayaparkir * 0.6
        
print(f'Selamat! Anda Mendapatkan Diskon 30% u/Parkir Motor,\n Harga Setelah Diskon : {diskon(motor)}')
print(f'Selamat! Anda Mendapatkan Diskon 50% u/Parkir Mobil,\n Harga Setelah Diskon : {diskon(mobil)}')
print(f'Selamat! Anda Mendapatkan Diskon 60% u/Parkir Truk,\n Harga Setelah Diskon : {diskon(truk)}')

