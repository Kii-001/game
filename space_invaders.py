import pygame
import random
import sys

# Inisialisasi Pygame
pygame.init()

# Setup layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders Python")

# Warna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Player
player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 10
player_speed = 5

# Musuh
enemy_size = 40
enemies = []
enemy_speed = 2
enemy_spawn_rate = 30

# Peluru
bullets = []
bullet_speed = 7
bullet_size = 5

# Skor
score = 0
font = pygame.font.SysFont(None, 36)

# Game loop
clock = pygame.time.Clock()
running = True

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x + player_size//2 - bullet_size//2, player_y])

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
        player_x += player_speed

    # Spawn musuh
    if random.randint(1, enemy_spawn_rate) == 1:
        enemies.append([random.randint(0, WIDTH - enemy_size), -enemy_size])

    # Update musuh
    for enemy in enemies[:]:
        enemy[1] += enemy_speed
        if enemy[1] > HEIGHT:
            enemies.remove(enemy)

    # Update peluru
    for bullet in bullets[:]:
        bullet[1] -= bullet_speed
        if bullet[1] < 0:
            bullets.remove(bullet)

    # Deteksi tabrakan peluru-musuh
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if (bullet[0] < enemy[0] + enemy_size and
                bullet[0] + bullet_size > enemy[0] and
                bullet[1] < enemy[1] + enemy_size and
                bullet[1] + bullet_size > enemy[1]):
                
                if bullet in bullets:
                    bullets.remove(bullet)
                if enemy in enemies:
                    enemies.remove(enemy)
                score += 10

    # Deteksi tabrakan player-musuh
    for enemy in enemies[:]:
        if (player_x < enemy[0] + enemy_size and
            player_x + player_size > enemy[0] and
            player_y < enemy[1] + enemy_size and
            player_y + player_size > enemy[1]):
            
            running = False

    # Gambar semua elemen
    screen.fill(BLACK)
    
    # Gambar player
    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_size, player_size))
    
    # Gambar musuh
    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))
    
    # Gambar peluru
    for bullet in bullets:
        pygame.draw.rect(screen, WHITE, (bullet[0], bullet[1], bullet_size, bullet_size))
    
    # Gambar skor
    score_text = font.render(f"Skor: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    
    pygame.display.flip()
    clock.tick(60)

# Game over
game_over_text = font.render(f"Game Over! Skor Akhir: {score}", True, WHITE)
screen.blit(game_over_text, (WIDTH//2 - 150, HEIGHT//2))
pygame.display.flip()
pygame.time.wait(3000)

pygame.qui()
sys.exit()