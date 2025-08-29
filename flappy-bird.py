import pygame
import random

# Inisialisasi Pygame
pygame.init()
random.randint(200, 400)

#ukuran jendela layar nanti
l_layar = 800
t_layar = 600

# Posisi dan ukuran burung
burung_x = 200
burung_y = 300
burung_lebar = 40
burung_tinggi = 40
   
# Properti pipa
jarak_antar_pipa = 200 # Ini bisa kita atur nanti
lebar_pipa = 60
kecepatan_pipa = 3
pipa_x = 800

# Skor
skor = 0
skor_str = str(skor)
sudah_lewat = False

# Font untuk skor
font_skor = pygame.font.SysFont('Arial', 30)

# Tinggi pipa atas dan bawah
pipa_tinggi_atas = random.randint(200, 400)
pipa_tinggi_bawah = t_layar - pipa_tinggi_atas - jarak_antar_pipa

# gravitasi
gravitasi = 0.2

# kecepatan burung
kecepatan_y = 5

#buat jendela game
layar = pygame.display.set_mode((l_layar, t_layar))
clock = pygame.time.Clock()
FPS = 60

run = True
while run:
    # Mengisi layar dengan warna
    layar.fill((0, 0, 0)) # Warna hitam

    # Menggambar burung
    burung_rect = pygame.draw.rect(layar, (0, 0, 255), (burung_x, burung_y, burung_lebar, burung_tinggi))

    # Menggambar pipa
    pipa_atas_rect = pygame.draw.rect(layar, (0, 255, 0), (pipa_x, 0, lebar_pipa, pipa_tinggi_atas))
    pipa_bawah_rect = pygame.draw.rect(layar, (0, 255, 0), (pipa_x, t_layar - pipa_tinggi_bawah, lebar_pipa, pipa_tinggi_bawah)) 

    # Menggambar skor
    skor_display = font_skor.render(skor_str, True, (255, 255, 255))
    layar.blit(skor_display, (400, 40))

    # deteksi event
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                kecepatan_y = -5
    
    # Deteksi tabrakan dengan dasar layar
    if burung_y + burung_tinggi > t_layar or burung_y < 0:
        run = False
    # Deteksi tabrakan antara burung dan pipa
    if burung_rect.colliderect(pipa_atas_rect) or burung_rect.colliderect(pipa_bawah_rect):
        run = False
    # Deteksi jika pipa sudah keluar dari layar
    if pipa_x < 0:
        pipa_x = 800
        pipa_tinggi_atas = random.randint(200, 400)
        pipa_tinggi_bawah = t_layar - pipa_tinggi_atas - jarak_antar_pipa
        sudah_lewat = False
    # Deteksi jika burung sudah melewati pipa
    if pipa_x + lebar_pipa < burung_x and not sudah_lewat:
        skor += 1
        skor_str = str(skor)
        sudah_lewat = True

    # Update posisi burung
    burung_y += kecepatan_y
    kecepatan_y += gravitasi
    
    # Update posisi pipa
    pipa_x -= kecepatan_pipa

    #set judul jendela
    pygame.display.set_caption("Flappy Bird")

    # Update layar 
    pygame.display.flip()

    # Batasi FPS
    clock.tick(FPS)  