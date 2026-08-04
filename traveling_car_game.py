import pygame
import random
import sys

pygame.init()

WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Traveling Car Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 42)

ROAD_LEFT = 80
ROAD_RIGHT = 420

player = pygame.Rect(225, 570, 50, 90)
player_speed = 7

enemy = pygame.Rect(random.choice([135, 225, 315]), -100, 50, 90)
enemy_speed = 6

road_line_y = 0
score = 0
game_over = False


def reset_game():
    global player, enemy, enemy_speed, score, game_over

    player.x = 225
    player.y = 570
    enemy.x = random.choice([135, 225, 315])
    enemy.y = -100
    enemy_speed = 6
    score = 0
    game_over = False


def draw_car(car, color):
    pygame.draw.rect(screen, color, car, border_radius=10)
    pygame.draw.rect(screen, (170, 220, 255),
                     (car.x + 8, car.y + 12, 34, 25), border_radius=5)
    pygame.draw.circle(screen, (20, 20, 20), (car.x + 8, car.y + 18), 8)
    pygame.draw.circle(screen, (20, 20, 20), (car.x + 42, car.y + 18), 8)
    pygame.draw.circle(screen, (20, 20, 20), (car.x + 8, car.y + 72), 8)
    pygame.draw.circle(screen, (20, 20, 20), (car.x + 42, car.y + 72), 8)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if game_over:
        if keys[pygame.K_r]:
            reset_game()
    else:
        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        player.x = max(ROAD_LEFT + 10, min(ROAD_RIGHT - player.width - 10, player.x))

        enemy.y += enemy_speed
        road_line_y += enemy_speed

        if enemy.y > HEIGHT:
            enemy.y = -100
            enemy.x = random.choice([135, 225, 315])
            score += 1
            enemy_speed += 0.3

        if player.colliderect(enemy):
            game_over = True

    # Background and road
    screen.fill((48, 150, 65))
    pygame.draw.rect(screen, (55, 55, 55), (ROAD_LEFT, 0, ROAD_RIGHT - ROAD_LEFT, HEIGHT))
    pygame.draw.rect(screen, "white", (ROAD_LEFT, 0, 6, HEIGHT))
    pygame.draw.rect(screen, "white", (ROAD_RIGHT - 6, 0, 6, HEIGHT))

    # Moving road lines
    for y in range(-80, HEIGHT, 100):
        pygame.draw.rect(screen, (240, 220, 0), (247, y + road_line_y % 100, 6, 55))

    draw_car(player, (50, 160, 255))
    draw_car(enemy, (235, 60, 60))

    score_text = font.render(f"Distance: {score}", True, "white")
    screen.blit(score_text, (15, 15))

    if game_over:
        text = big_font.render("CRASHED!", True, "white")
        screen.blit(text, (145, 290))

        restart = font.render("Press R to restart", True, "white")
        screen.blit(restart, (145, 345))

    pygame.display.flip()
    clock.tick(60)