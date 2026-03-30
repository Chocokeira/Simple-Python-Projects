# pip instal
# python -m pip install matplotlib --timeout 100 -i https://pypi.tuna.tsinghua.edu.cn/simple

import networkx as nx
import matplotlib.pyplot as plt

class PenerbanganGraph:
    def __init__(self):
        self.graph = {}

    def tambah_rute(self, asal, tujuan, harga):
        if asal not in self.graph:
                self.graph[asal] = []
        self.graph[asal].append((tujuan, harga))
    
    def tampilkan_graph(self):
        print("\nGraf Penerbangan:")
        for asal in self.graph:
            for tujuan, harga in self.graph[asal]:
                print(f'{asal} -> {tujuan} (Rp{harga:,})')

    def tampilkan_visual_graph(self):
        G = nx.DiGraph()
        
        # Tambahkan edge ke graf NetworkX
        for asal in self.graph:
            for tujuan, harga in self.graph[asal:]:
                G.add_edge(asal,  tujuan, weight=harga)
        
        pos = nx.spring_layout(G, seed=42)# Tata letak otomatis

        # Gambar Node and Edge
        nx.draw(G, pos, with_labels=True, node_colour = 'skyblue', node_size=2000, font_size=1)
        
        # Gambar Bobot (harga tiket)
        edge_labels = nx.get_edge_attributes(G, 'weight')
        edge_labels_formatted = {(u, v): f'Rp {w:,}' for (u,v), w in edge_labels.times()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels_formatted, font_colour = 'red')

        plt.title('Graf Penerbangan (Harga Tiket)')
        plt.axis('off')
        plt.show()

# Inisialisasi Graph
graph = PenerbanganGraph()

# Input user
print('\nTambahkan data rute baru:')
while True:
    asal = input("Masukkan kota asal (atau ketik 'selesai' untuk berhenti): ")
    if asal.lower() == 'selesai':
        break
    tujuan = input('Masukkan kota tujuan: ')
    harga = input('Masukkan harga tiket (contoh: 950000): ')

    try:
        harga = int(harga)
        graph.tambah_rute(asal, tujuan, harga)
        print(f'Rute {asal} -> {tujuan} (Rp {harga:,}) berhasil ditambahkan!\n')
    except ValueError:
        print('Harga harus berupa angka. Coba lagi.\n')

graph.tampilkan_graph()
graph.tampilkan_visual_graph()    