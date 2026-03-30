class CircularQueue:
    def __init__(self, max_size):
        self.queue = [None] * max_size
        self.max_size = max_size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.max_size == self.front

    def enqueue(self, data):
        if self.is_full():
            print("Antrian penuh! Tidak bisa menambahkan:", data)
            return

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.max_size
        self.queue[self.rear] = data
        print(f"{data[0]} ({data[1]}) berhasil ditambahkan ke antrian")

    def dequeue(self):
        if self.is_empty():
            return None

        data = self.queue[self.front]
        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.max_size
        return data

    def display(self):
        if self.is_empty():
            print("-")
            return

        i = self.front
        while True:
            nama, _ = self.queue[i]
            print(nama, end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.max_size
        print()

    def peek_front(self):
        if self.is_empty():
            return None
        return self.queue[self.front]

    def size(self):
        if self.is_empty():
            return 0
        if self.rear >= self.front:
            return self.rear - self.front + 1
        return self.max_size - (self.front - self.rear - 1)


def show_menu():
    print("\n=== Menu Antrian Tiket Konser ===")
    print("1. Tambah Pelanggan")
    print("2. Layani Pelanggan")
    print("3. Lihat Antrian")
    print("4. Keluar")


def main():
    max_capacity = 5
    vip_queue = CircularQueue(max_capacity)
    reguler_queue = CircularQueue(max_capacity)
    umum_queue = CircularQueue(max_capacity)

    while True:
        show_menu()
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == '1':
            nama = input("Masukkan nama pelanggan: ")
            kategori = input("Masukkan kategori (VIP/Reguler/Umum): ").capitalize()
            waktu = input("Masukkan waktu kedatangan: ")

            data = (nama, kategori)
            if kategori == "Vip":
                vip_queue.enqueue(data)
            elif kategori == "Reguler":
                reguler_queue.enqueue(data)
            elif kategori == "Umum":
                umum_queue.enqueue(data)
            else:
                print("Kategori tidak valid!")

        elif pilihan == '2':
            if not vip_queue.is_empty():
                data = vip_queue.dequeue()
            elif not reguler_queue.is_empty():
                data = reguler_queue.dequeue()
            elif not umum_queue.is_empty():
                data = umum_queue.dequeue()
            else:
                print("Semua antrian kosong!")
                continue

            print(f"Melayani pelanggan: {data[0]} ({data[1]})")

        elif pilihan == '3':
            print("Antrian saat ini:")
            print("VIP: ", end="")
            vip_queue.display()
            print("Reguler: ", end="")
            reguler_queue.display()
            print("Umum: ", end="")
            umum_queue.display()

        elif pilihan == '4':
            print("Terima kasih, program selesai.")
            break

        else:
            print("Pilihan tidak valid, coba lagi.")


if __name__ == "__main__":
    main()
