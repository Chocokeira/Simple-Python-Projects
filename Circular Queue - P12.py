class CircularQueue:
    def __init__(self,max_size):
        self.queue = [None] * max_size
        self.max_size = max_size
        self.front = -1
        self.rear= -1

    def is_empty(self):
        return self.front  ==  -1
    
    def is_full(self):
        return (self.rear + 1) % self.max_size == self.front
    
    def enqueue(self, data):
        if self.is_full():
            print("Antrian penuh! Tidak bisa menambahkan :", data)
            return
        
        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.max_size
        self.queue[self.rear] = data
        print(f"{data} berhasil ditambahkan ke antrian")

    def dequeue(self):
        if self.is_empty():
            print("Antrian kosong! Tidak ada yang bisa dilayani.")
            return None
            
        data = self.queue[self.front]
        if self.front == self.rear:
                self.front  = self.rear = -1
        else:
            self.front = (self.front + 1) % self.max_size

        print(f"{data} telah dilayani dan dikeluarkan dari antrian")
        return data
        
    def display(self):
        if self.is_empty():
            print("Antrian Kosong.")
            return
            
        print("Isi antrian:")
        i = self.front
        while True:
            print(f"- {self.queue[i]}")
            if i == self.rear:
                break
            i = (i + 1) % self.max_size

    def peek_front(self):
        if self.is_empty():
            print("Antrian kosong.")
        else:
            print(f"Pelanggan pertama: {self.queue[self.front]}")

    def peek_rear(self):
        if self.is_empty():
            print("Antrian kosong.")
        else:
            print(f"Pelanggan  terakhir: {self.queue[self.rear]}")
        
    def size(self):
        if self.is_empty():
            return 0
        if self.rear >= self.front:
            return self.rear - self.front + 1
        return self.max_size - (self.front - self.rear - 1)
        
def show_menu():
    print("\n=== Menu Antrian Bioskop (Circular Queue) ===")
    print("1.Tambah Pesanan")
    print("2. Layani Pesanan")
    print("3. Lihat Antrian")
    print("4. Lihat Pesanan Pertama")
    print("5. Lihat Pesanan Terakhir")
    print("6. Jumlah Antrian")
    print("7. Keluar")

def main():
    max_capacity = 5
    cq = CircularQueue(max_capacity)

    while True:
        show_menu()
        pilihan = input("Pilih menu (1-7): ")

        if pilihan == '1':
            try:
                jumlah = int(input("Masukkan jumlah pelanggan: "))
                for i in range(jumlah):
                    if cq.is_full():
                        print("Antrian penuh! Tidak semua pelanggan bisa ditambahkan.")
                        break
                    kode = input(f"Masukkan kode pelanggan ke-{i+1}:")
                    cq.enqueue(kode)
            except ValueError:
                print("Input tidak valid. Masukkan angka yang benar.")

        elif pilihan == '2':
            cq.dequeue()
                
        elif pilihan == '3':
            cq.display()

        elif pilihan == '4':
            cq.peek_front()
                
        elif pilihan == '5':
            cq.peek_rear()

        elif pilihan == '6':
            print(f"Jumlah pelanggan dalam antrian: {cq.size()}")
                
        elif pilihan == '7':
            print("Keluar dari program.")
            break

        else:
            print("Pilihan tidak valid, silahkan coba lagi.")

if __name__ == "__main__":
    main()    