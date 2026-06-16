import pygame
import sys
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong - Chaos Update")

# Fonts
font = pygame.font.SysFont(None, 48)
big_font = pygame.font.SysFont(None, 72)

clock = pygame.time.Clock()

# Background
background_img = pygame.image.load("background.png").convert()
background_img = pygame.transform.scale(background_img, (WIDTH, HEIGHT))


# ---------------- MENU ----------------
def menu():
    while True:
        screen.blit(background_img, (0, 0))

        title = big_font.render("PONG", True, (0, 0, 0))
        normal = font.render("1 - Normal Pong", True, (0, 0, 0))
        kaizo = font.render("2 - Kaizo Pong", True, (0, 0, 0))

        screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))
        screen.blit(normal, (WIDTH//2 - normal.get_width()//2, 300))
        screen.blit(kaizo, (WIDTH//2 - kaizo.get_width()//2, 360))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "normal"
                if event.key == pygame.K_2:
                    return "kaizo"


# ---------------- GAME ----------------
def game(mode):

    # SETTINGS
    if mode == "normal":
        platform_size = (20, 120)
        ball_size = (20, 20)
        platform_speed = 10
        ball_speed_x = 5
        ball_speed_y = 3
    else:
        platform_size = (12, 70)
        ball_size = (12, 12)
        platform_speed = 14
        ball_speed_x = 9
        ball_speed_y = 6

    platform_img = pygame.image.load("platform.png").convert_alpha()
    platform_img = pygame.transform.scale(platform_img, platform_size)

    ball_img = pygame.image.load("ball.png").convert_alpha()
    ball_img = pygame.transform.scale(ball_img, ball_size)

    # Objects
    left = platform_img.get_rect()
    left.x = 30
    left.y = HEIGHT // 2 - left.height // 2

    right = platform_img.get_rect()
    right.x = WIDTH - 30 - right.width
    right.y = HEIGHT // 2 - right.height // 2

    ball = ball_img.get_rect()
    ball.center = (WIDTH // 2, random.randint(ball.height, HEIGHT - ball.height))

    score = 0
    game_over = False
    chaos_mode = False

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Restart
            if event.type == pygame.KEYDOWN:
                if game_over and event.key == pygame.K_r:
                    return

        if not game_over:

            keys = pygame.key.get_pressed()

            speed_boost = platform_speed + 6 if chaos_mode else platform_speed

            # Left movement
            if keys[pygame.K_w]:
                left.y -= speed_boost
            if keys[pygame.K_s]:
                left.y += speed_boost

            # Right movement
            if keys[pygame.K_UP]:
                right.y -= speed_boost
            if keys[pygame.K_DOWN]:
                right.y += speed_boost

            # Clamp
            left.top = max(0, left.top)
            left.bottom = min(HEIGHT, left.bottom)

            right.top = max(0, right.top)
            right.bottom = min(HEIGHT, right.bottom)

            # Ball movement
            ball.x += ball_speed_x
            ball.y += ball_speed_y

            # Wall bounce
            if ball.top <= 0:
                ball_speed_y = abs(ball_speed_y)
            if ball.bottom >= HEIGHT:
                ball_speed_y = -abs(ball_speed_y)

            # Collision
            if ball.colliderect(left) and ball_speed_x < 0:
                ball_speed_x = abs(ball_speed_x)
                score += 1

            if ball.colliderect(right) and ball_speed_x > 0:
                ball_speed_x = -abs(ball_speed_x)
                score += 1

            # CHAOS MODE trigger
            if mode == "kaizo" and score >= 3:
                chaos_mode = True

            # Lose condition
            if ball.left > WIDTH or ball.right < 0:
                game_over = True

        # DRAW
        screen.blit(background_img, (0, 0))

        screen.blit(platform_img, left)
        screen.blit(platform_img, right)
        screen.blit(ball_img, ball)

        # Score
        score_text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(score_text, (20, 20))

        # Chaos red tint
        if chaos_mode:
            red_overlay = pygame.Surface((WIDTH, HEIGHT))
            red_overlay.set_alpha(80)
            red_overlay.fill((255, 0, 0))
            screen.blit(red_overlay, (0, 0))

        # Game over
        if game_over:
            text = big_font.render("YOU LOST (R to restart)", True, (255, 0, 0))
            screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2))

        pygame.display.flip()


# ---------------- MAIN LOOP ----------------
while True:
    mode = menu()
    game(mode)