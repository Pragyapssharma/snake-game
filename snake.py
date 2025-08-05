import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with Slow Motion Power-Up")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Snake settings
snake_pos = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]
direction = "RIGHT"
change_to = direction
speed = 10

# Food settings
food_pos = [random.randint(0, WIDTH // 10 - 1) * 10, random.randint(0, HEIGHT // 10 - 1) * 10]
food_spawn = True

# Power-up settings
power_up_pos = [random.randint(0, WIDTH // 10 - 1) * 10, random.randint(0, HEIGHT // 10 - 1) * 10]
power_up_spawn = False
power_up_active = False
power_up_time = 0

# Score tracking
score = 0
high_score = 0  # Store highest score

# Font setup
font = pygame.font.SysFont("Arial", 24)

# Game loop
clock = pygame.time.Clock()
running = True
game_over = False

while running:
    win.fill(WHITE)

    if game_over:
        game_over_text = font.render(f"Game Over! Final Score: {score}", True, BLACK)
        win.blit(game_over_text, (WIDTH // 2 - 120, HEIGHT // 2 - 50))

        high_score_text = font.render(f"High Score: {high_score}", True, BLACK)
        win.blit(high_score_text, (WIDTH // 2 - 90, HEIGHT // 2 - 20))

        restart_text = font.render("Press 'R' to Play Again", True, BLACK)
        win.blit(restart_text, (WIDTH // 2 - 100, HEIGHT // 2 + 20))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                snake_pos = [100, 50]
                snake_body = [[100, 50], [90, 50], [80, 50]]
                direction = "RIGHT"
                speed = 10
                score = 0
                food_pos = [random.randint(0, WIDTH // 10 - 1) * 10, random.randint(0, HEIGHT // 10 - 1) * 10]
                food_spawn = True
                power_up_spawn = False
                game_over = False
        continue

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                change_to = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                change_to = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                change_to = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                change_to = "RIGHT"

    direction = change_to

    if direction == "UP":
        snake_pos[1] -= 10
    elif direction == "DOWN":
        snake_pos[1] += 10
    elif direction == "LEFT":
        snake_pos[0] -= 10
    elif direction == "RIGHT":
        snake_pos[0] += 10

    snake_body.insert(0, list(snake_pos))

    if snake_pos == food_pos:
        score += 10
        food_spawn = False
    else:
        snake_body.pop()

    if not food_spawn:
        food_pos = [random.randint(0, WIDTH // 10 - 1) * 10, random.randint(0, HEIGHT // 10 - 1) * 10]
    food_spawn = True

    if not power_up_spawn and random.randint(1, 10) > 7:
        power_up_pos = [random.randint(0, WIDTH // 10 - 1) * 10, random.randint(0, HEIGHT // 10 - 1) * 10]
        power_up_spawn = True

    if snake_pos == power_up_pos:
        power_up_active = True
        power_up_spawn = False
        power_up_time = pygame.time.get_ticks()
        speed -= 5  # Slow down instead of increasing speed!

    if power_up_active and pygame.time.get_ticks() - power_up_time > 5000:
        power_up_active = False
        speed += 5  # Restore normal speed after 5 seconds

    if snake_pos in snake_body[1:] or snake_pos[0] < 0 or snake_pos[1] < 0 or snake_pos[0] > WIDTH - 10 or snake_pos[
        1] > HEIGHT - 10:
        game_over = True
        if score > high_score:
            high_score = score

    for block in snake_body:
        pygame.draw.rect(win, GREEN, pygame.Rect(block[0], block[1], 10, 10))

    pygame.draw.rect(win, RED, pygame.Rect(food_pos[0], food_pos[1], 10, 10))

    if power_up_spawn:
        pygame.draw.rect(win, YELLOW, pygame.Rect(power_up_pos[0], power_up_pos[1], 10, 10))

    score_text = font.render(f"Score: {score}", True, BLACK)
    win.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(speed)

pygame.quit()