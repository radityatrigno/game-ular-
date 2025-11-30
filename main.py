from pygame import *
from random import randint

init()

# --- WINDOW ---
win_w = 600
win_h = 500
window = display.set_mode((win_w, win_h))
display.set_caption("Snake Game by Radit")

clock = time.Clock()
FPS = 10

# --- FONT ---
font1 = font.Font(None, 36)
font_big = font.Font(None, 72)

# --- COLORS ---
GREEN = (50, 200, 50)
RED = (200, 50, 50)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# --- GAME SPRITE UNTUK APPLE ---
class GameSprite(sprite.Sprite):
    def __init__(self, color, x, y, size):
        super().__init__()
        self.image = Surface((size, size))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# --- OBJEK GAME ---
cell = 20

snake = [(300, 240), (280, 240), (260, 240)]  # 3 bagian awal
direction = "RIGHT"

apple = GameSprite(RED, randint(0, 29)*20, randint(0, 24)*20, cell)

score = 0
game_over = False

# =========================
#        MAIN LOOP
# =========================
run = True
while run:

    for e in event.get():
        if e.type == QUIT:
            run = False

        if e.type == KEYDOWN:
            if e.key == K_UP and direction != "DOWN":
                direction = "UP"
            if e.key == K_DOWN and direction != "UP":
                direction = "DOWN"
            if e.key == K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            if e.key == K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

            if game_over and e.key == K_r:
                # RESET GAME
                snake = [(300, 240), (280, 240), (260, 240)]
                direction = "RIGHT"
                score = 0
                apple.rect.x = randint(0, 29)*20
                apple.rect.y = randint(0, 24)*20
                game_over = False

    if not game_over:
        window.fill((150, 200, 150))

        # --- GERAK Ular ---
        head_x, head_y = snake[0]

        if direction == "UP": head_y -= cell
        if direction == "DOWN": head_y += cell
        if direction == "LEFT": head_x -= cell
        if direction == "RIGHT": head_x += cell

        new_head = (head_x, head_y)

        # CEK TABRAK TEMBOK → GAME OVER
        if head_x < 0 or head_x >= win_w or head_y < 0 or head_y >= win_h:
            game_over = True

        # CEK TABRAK BADAN SENDIRI
        if new_head in snake:
            game_over = True

        snake.insert(0, new_head)

        # CEK MAKAN APPLE
        if head_x == apple.rect.x and head_y == apple.rect.y:
            score += 1
            apple.rect.x = randint(0, 29)*20
            apple.rect.y = randint(0, 24)*20
        else:
            snake.pop()  # buang ekor jika tidak makan

        # --- DRAW ULAR ---
        for block in snake:
            draw.rect(window, GREEN, (block[0], block[1], cell, cell))

        # --- DRAW APPLE ---
        apple.reset()

        # --- SHOW SCORE ---
        score_text = font1.render(f"Skor: {score}", True, BLACK)
        window.blit(score_text, (10, 10))

    else:
        window.fill((180, 100, 100))  # warna lain biar beda, tidak hitam

        over_text = font_big.render("GAME OVER", True, WHITE)
        window.blit(over_text, (150, 200))

        restart_text = font1.render("Tekan R untuk Restart", True, WHITE)
        window.blit(restart_text, (170, 280))

        score_text = font1.render(f"Skor Akhir: {score}", True, WHITE)
        window.blit(score_text, (220, 320))

    display.update()
    clock.tick(FPS)
