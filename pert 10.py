import random
import matplotlib.pyplot as plt

# --- DATA BARANG ---
barang = [
    (10, 5),  # Barang1
    (40, 4),  # Barang2
    (30, 6),  # Barang3
    (50, 3),  # Barang4
    (35, 7)   # Barang5
]

# --- KONFIGURASI ALGORITMA GENETIKA ---
UKURAN_MAKSIMAL = 15
UKURAN_POPULASI = 10
GENERASI = 50
PROBABILITAS_CROSSOVER = 0.8
PROBABILITAS_MUTASI = 0.2

def hitung_fitness(kromosom):
    total_keuntungan = 0
    total_ukuran = 0
    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += barang[i][0]
            total_ukuran += barang[i][1]    
    if total_ukuran > UKURAN_MAKSIMAL:
        return 0
    return total_keuntungan

def inisialisasi_populasi():
    populasi = []
    for _ in range(UKURAN_POPULASI):
        kromosom = [random.randint(0, 1) for _ in range(len(barang))]
        populasi.append(kromosom)
    return populasi

# Tournament Selection
def tournament_selection(populasi):
    k = 3 # ukuran turnamen
    terpilih = []
    for _ in range(len(populasi)):
        turnamen = random.sample(populasi, k)
        pemenang = max(turnamen, key=hitung_fitness)
        terpilih.append(pemenang)
    return terpilih

# One Point Crossover
def one_point_crossover(induk1, induk2):
    if random.random() < PROBABILITAS_CROSSOVER:
        titik = random.randint(1, len(barang) - 1)
        anak1 = induk1[:titik] + induk2[titik:]
        anak2 = induk2[:titik] + induk1[titik:]
        return anak1, anak2
    return induk1, induk2

# Inversion Mutation
def inversion_mutation(kromosom):
    if random.random() < PROBABILITAS_MUTASI:
        titik1 = random.randint(0, len(kromosom) - 2)
        titik2 = random.randint(titik1 + 1, len(kromosom) - 1)
        kromosom[titik1:titik2+1] = kromosom[titik1:titik2+1][::-1]
    return kromosom

# --- PROSES ALGORITMA GENETIKA ---
populasi = inisialisasi_populasi()
sejarah_fitness_terbaik = []

for generasi in range(GENERASI):
    # Evaluasi Fitness
    populasi = sorted(populasi, key=hitung_fitness, reverse=True)
    sejarah_fitness_terbaik.append(hitung_fitness(populasi[0]))
    
    # Tournament Selection
    populasi_terpilih = tournament_selection(populasi)
    
    populasi_baru = []
    populasi_baru.append(populasi[0]) 
    populasi_baru.append(populasi[1])
    
    # Crossover dan Mutasi
    while len(populasi_baru) < UKURAN_POPULASI:
        induk1 = random.choice(populasi_terpilih)
        induk2 = random.choice(populasi_terpilih)
        
        # One Point Crossover
        anak1, anak2 = one_point_crossover(induk1, induk2)
        
        # Inversion Mutation
        anak1 = inversion_mutation(anak1)
        anak2 = inversion_mutation(anak2)
        
        populasi_baru.extend([anak1, anak2])
    
    populasi = populasi_baru[:UKURAN_POPULASI]

individu_terbaik = max(populasi, key=hitung_fitness)
fitness_terbaik = hitung_fitness(individu_terbaik)

print("=== HASIL ALGORITMA GENETIKA ===")
print(f"Kromosom Terbaik : {individu_terbaik}")
print(f"Keuntungan Maks : {fitness_terbaik}")
print("Barang yang dibeli:")
total_berat = 0
for i in range(len(individu_terbaik)):
    if individu_terbaik[i] == 1:
        print(f"- Barang {i+1} (Keuntungan: {barang[i][0]}, Ukuran: {barang[i][1]})")
        total_berat += barang[i][1]
print(f"Total Ukuran     : {total_berat} / {UKURAN_MAKSIMAL}")

# Grafik Pertumbuhan Fitness
plt.plot(sejarah_fitness_terbaik)
plt.title('Perkembangan Fitness Terbaik per Generasi')
plt.xlabel('Generasi')
plt.ylabel('Keuntungan (Fitness)')
plt.grid(True)
plt.show()