import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Darren Ping Pong")

# Colors
BLUE = (0, 90, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 20, 60)
NEON = (57, 255, 20)

# Fonts
title_font = pygame.font.SysFont("Arial", 55)
font = pygame.font.SysFont("Arial", 35)

clock = pygame.time.Clock()
FPS = 60

# Paddle
PADDLE_W, PADDLE_H = 15, 120
PADDLE_SPEED = 8

# Ball
BALL_SIZE = 20
ball_speed_x = 5
ball_speed_y = 5
speed_increase = 0.7

# Score
darren_score = 0
melmar_score = 0
MAX_SCORE = 5

# Paddles
left_paddle = pygame.Rect(40, HEIGHT//2 - 60, PADDLE_W, PADDLE_H)
right_paddle = pygame.Rect(WIDTH - 55, HEIGHT//2 - 60, PADDLE_W, PADDLE_H)

# Ball
ball = pygame.Rect(WIDTH//2, HEIGHT//2, BALL_SIZE, BALL_SIZE)

# Buttons
start_button = pygame.Rect(WIDTH//2 - 120, 250, 240, 80)
restart_button = pygame.Rect(WIDTH//2 - 150, 340, 300, 80)

# Game states
game_started = False
game_over = False
winner = ""

def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_speed_x = random.choice([-5, 5])
    ball_speed_y = random.choice([-5, 5])

running = True

while running:
    clock.tick(FPS)
    screen.fill(BLUE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            # START GAME
            if not game_started and start_button.collidepoint(event.pos):
                game_started = True
                game_over = False
                darren_score = 0
                melmar_score = 0
                reset_ball()

            # RESTART GAME
            if game_over and restart_button.collidepoint(event.pos):
                game_started = False
                game_over = False
                darren_score = 0
                melmar_score = 0
                reset_ball()

    # ---------------- START SCREEN ----------------
    if not game_started:

        title = title_font.render("DARREN PING PONG", True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        pygame.draw.rect(screen, BLACK, start_button, border_radius=20)
        start_text = font.render("START GAME", True, NEON)
        screen.blit(start_text, (
            start_button.x + start_button.width//2 - start_text.get_width()//2,
            start_button.y + 20
        ))

    # ---------------- GAME OVER ----------------
    elif game_over:

        win_text = title_font.render(winner, True, NEON)
        screen.blit(win_text, (WIDTH//2 - win_text.get_width()//2, 160))

        score_text = font.render(
            f"Darren {darren_score} - {melmar_score} Melmar",
            True,
            WHITE
        )
        screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 240))

        pygame.draw.rect(screen, BLACK, restart_button, border_radius=20)
        restart_text = font.render("START AGAIN", True, NEON)
        screen.blit(restart_text, (
            restart_button.x + restart_button.width//2 - restart_text.get_width()//2,
            restart_button.y + 20
        ))

    # ---------------- GAME SCREEN ----------------
    else:

        keys = pygame.key.get_pressed()

        # Left paddle (Darren)
        if keys[pygame.K_w] and left_paddle.top > 0:
            left_paddle.y -= PADDLE_SPEED
        if keys[pygame.K_s] and left_paddle.bottom < HEIGHT:
            left_paddle.y += PADDLE_SPEED

        # Right paddle (Melmar)
        if keys[pygame.K_UP] and right_paddle.top > 0:
            right_paddle.y -= PADDLE_SPEED
        if keys[pygame.K_DOWN] and right_paddle.bottom < HEIGHT:
            right_paddle.y += PADDLE_SPEED

        # Move ball
        ball.x += int(ball_speed_x)
        ball.y += int(ball_speed_y)

        # Top/bottom bounce
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1

        # Paddle collision + speed increase
        if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
            ball_speed_x *= -1

            if ball_speed_x > 0:
                ball_speed_x += speed_increase
            else:
                ball_speed_x -= speed_increase

            if ball_speed_y > 0:
                ball_speed_y += speed_increase
            else:
                ball_speed_y -= speed_increase

        # Score system
        if ball.left <= 0:
            melmar_score += 1
            reset_ball()

        if ball.right >= WIDTH:
            darren_score += 1
            reset_ball()

        # Win check
        if darren_score >= MAX_SCORE:
            winner = "DARREN WINS!"
            game_over = True

        if melmar_score >= MAX_SCORE:
            winner = "MELMAR WINS!"
            game_over = True

        # ---------------- DRAW CENTER LINE ----------------
        for i in range(0, HEIGHT, 30):
            pygame.draw.rect(screen, WHITE, (WIDTH//2 - 2, i, 4, 20))

        # Paddles (RED)
        pygame.draw.rect(screen, RED, left_paddle)
        pygame.draw.rect(screen, RED, right_paddle)

        # Neon ball (glow effect)
        pygame.draw.circle(screen, NEON, ball.center, BALL_SIZE//2 + 6)
        pygame.draw.circle(screen, BLACK, ball.center, BALL_SIZE//2)

        # Scores
        d_text = title_font.render(str(darren_score), True, WHITE)
        m_text = title_font.render(str(melmar_score), True, WHITE)

        screen.blit(d_text, (WIDTH//4, 40))
        screen.blit(m_text, (WIDTH*3//4, 40))

    pygame.display.update()

pygame.quit()