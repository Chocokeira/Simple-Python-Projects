class Pegawai:
   def __init__(self, id_pegawai, nama, posisi):
       self.id = id_pegawai
       self.nama = nama
       self.posisi = posisi
       self.bawahan = []
       self.atasan = None

   def __repr__(self):
        return f'{self.nama} ({self.posisi})'
   
class Organisasi:
    def __init__(self):
        self.root = None
        self.pegawai_map = {}  #id_pegawai > Pegawai
    
    def tambah_pegawai(self, id_pegawai, nama, posisi, id_atasan=None):
        pegawai_baru = Pegawai(id_pegawai, nama, posisi)
        self.pegawai_map[id_pegawai] = pegawai_baru

        if id_atasan is None:
            # Pegawai ini adalah CEO
            self.root = pegawai_baru
            print(f'Pegawai {nama} ditambahkan sebagai CEO.')
        else:
            atasan = self.pegawai_map.get(id_atasan)
            if not atasan:
                print(f'Atasan dengan ID {id_atasan} tidak ditemukan')
                return
            pegawai_baru.atasan = atasan
            atasan.bawahan.append(pegawai_baru)
            print(f'Pegawai {nama} ditambahkan di bawah {atasan.nama}.')

    def tampilkan_organisasi(self):
        def dfs(node, level):
            print('  ' * level + f'- {node}')
            for bawahan in node.bawahan:
                dfs(bawahan, level + 1)
        print('\nStruktur Organisasi:')
        if self.root:
            dfs(self.root, 0)
        else:
            print('Organisasi belum memiliki pegawai.')

    def cari_jalur_karir(self, id_pegawai):
        path = []

        def cari(node):
            if not node:
                return False
            path.append(node)
            if node.id == id_pegawai:
                return True
            for bawahan in node.bawahan:
                if cari(bawahan):
                    return True
            path.pop()
            return False
        
        if cari(self.root):
            print('Jalur karir:',' >'.join(str(p)for p in path))
        else:
            print('Pegawai tidak ditemukan.')
    
    def hapus_pegawai(self, id_pegawai):
        pegawai = self.pegawai_map.get(id_pegawai)
        if not pegawai:
            print('Pegawai  tidak ditemukan.')
            return
        if pegawai == self.root:
            print('Tidak dapat menghapus CEO')
            return
        
        atasan = pegawai.atasan
        atasan.bawahan.remove(pegawai)
        for b in pegawai.bawahan:
            b.atasan = atasan
            atasan.bawahan.append(b)
        del self.pegawai_map[id_pegawai]
        print(f'Pegawai {pegawai.nama} telat dihapus dan bawahannya dipindahkan ke {atasan.nama}.')

    def cari_pegawai_dengan_posisi(self, posisi):
        hasil = []

        def dfs(node):
            if node.posisi == posisi:
                hasil.append(node)
            for b in node.bawahan:
                dfs(b)
        
        dfs(self.root)
        if hasil:
            print(f"Pegawai dengan posisi '{posisi}'.")
            for pegawai in hasil:
                print(f'- {pegawai}')
            else:
                print(f"Tidak ada pegawai dengan posisi '{posisi}'.")
    
    def kedalaman_tree(self):
        def dfs(node):
            if not node.bawahan:
                return 1
            return 1 + max(dfs(b) for b in node.bawahan)
        
        if self.root:
            print(f"Kedalman struktur organisasi: {dfs(self.root)} level")
        else:
            print('Organisasi kosong.')

org = Organisasi()

org.tambah_pegawai(1, 'Andi', 'CEO')
org.tambah_pegawai(2, 'Budi', 'Manager', 1)
org.tambah_pegawai(3, 'Citra', 'Supervisor', 2)
org.tambah_pegawai(4, 'Deni', 'Staff',3)
org.tambah_pegawai(5, 'Eva', 'Staff',3)
org.tambah_pegawai(6, 'Fajar', 'Manager',1)

org.tampilkan_organisasi()
org.cari_jalur_karir(5)
org.kedalaman_tree()
org.cari_pegawai_dengan_posisi('Staff')

org.hapus_pegawai(3)
org.tampilkan_organisasi()
