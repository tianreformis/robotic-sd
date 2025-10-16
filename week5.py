import pygame
#Inisialisasi PyGame
pygame.init()
#Pengaturan Layar
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Moving Cursors With Circle")
#Pengaturan Warna
BLACK = (0,0,0)
RED = (255,0,0)

#Buat Lingkaran
circle_radius = 20
circle_pos = (SCREEN_WIDTH //2, SCREEN_HEIGHT//2)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
        if event.type == pygame.MOUSEMOTION:
            circle_pos == event.pos

    screen.fill(BLACK)
    pygame.draw.circle(screen, RED, circle_pos, circle_radius)

    pygame.display.flip()
pygame.quit()
