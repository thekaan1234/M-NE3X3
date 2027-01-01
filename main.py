import pygame
import random
import sys

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
W, H = screen.get_size()
clock = pygame.time.Clock()

BG = (10, 10, 15)
PANEL = (22, 22, 30)
PANEL2 = (35, 35, 45)
RED = (235, 25, 45)
DARK_RED = (100, 10, 20)
WHITE = (245, 245, 250)
GRAY = (145, 145, 155)
GREEN = (40, 220, 65)
YELLOW = (255, 205, 30)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("arial", 22, bold=True)
small = pygame.font.SysFont("arial", 15, bold=True)
big = pygame.font.SysFont("arial", 34, bold=True)
logo_font = pygame.font.SysFont("arial", 30, bold=True)

balance = 5000
bet = 100
mine = random.randrange(9)
opened = set()
game_over = False
cashed = False
admin_revealed = False

multipliers = [0.60, 1.20, 1.80, 2.40, 3.00, 3.60, 4.20, 4.80]
ADMIN_PASSWORD = "2641"
mode = "game"
password = ""
bet_input = ""
message = ""

CELL = min(75, (H - 145)//3, (W - 400)//3)
CELL = max(35, CELL)
GAP = 8
GRID_SIZE = CELL * 3 + GAP * 2
grid_x = (W - GRID_SIZE)//2
grid_y = 85

left_panel = pygame.Rect(10, 75, 155, H-145)
right_panel = pygame.Rect(W-170, 75, 160, H-145)
cash_btn = pygame.Rect(W//2-115, H-48, 230, 38)
restart_btn = pygame.Rect(W//2-115, H-48, 230, 38)
bet_btn = pygame.Rect(20, 110, 135, 42)
admin_btn = pygame.Rect(20, H-105, 135, 42)
close_btn = pygame.Rect(W-55, 10, 42, 42)

KEY = min(65, W//6, H//8)
KGAP = 9
key_x = W//2 - (KEY*3+KGAP*2)//2
key_y = H//2 - KEY*2
key_rects = {}

for n in range(1, 10):
    row = (n-1)//3
    col = (n-1)%3
    key_rects[n] = pygame.Rect(key_x+col*(KEY+KGAP), key_y+row*(KEY+KGAP), KEY, KEY)

zero_rect = pygame.Rect(W//2-KEY//2, key_y+3*(KEY+KGAP), KEY, KEY)
delete_rect = pygame.Rect(key_x+2*(KEY+KGAP), key_y+3*(KEY+KGAP), KEY, KEY)
confirm_rect = pygame.Rect(W//2-85, zero_rect.bottom+12, 170, 42)

def text(value, x, y, f=font, color=WHITE):
    img = f.render(str(value), True, color)
    screen.blit(img, img.get_rect(center=(x, y)))

def panel(rect):
    pygame.draw.rect(screen, RED, rect, 2, border_radius=12)
    pygame.draw.rect(screen, PANEL, rect.inflate(-4, -4), border_radius=10)

def button(rect, label, color=RED, f=small):
    pygame.draw.rect(screen, DARK_RED, rect, border_radius=10)
    pygame.draw.rect(screen, color, rect, 2, border_radius=10)
    text(label, rect.centerx, rect.centery, f)

def new_game():
    global mine, opened, game_over, cashed, admin_revealed, message
    mine = random.randrange(9)
    opened = set()
    game_over = False
    cashed = False
    admin_revealed = False
    message = ""

def lose_game():
    global balance, game_over, cashed, message
    balance -= bet
    game_over = True
    cashed = False
    message = "KAYBETTIN!"

def cashout():
    global balance, game_over, cashed, message
    if opened and not game_over:
        reward = int(bet * multipliers[len(opened)-1])
        balance += reward
        game_over = True
        cashed = True
        message = "KAZANDIN!"

def draw_game():
    screen.fill(BG)
    pygame.draw.line(screen, RED, (10, 58), (W-10, 58), 2)
    text("MINE", 80, 30, logo_font, WHITE)
    text("3X3", 145, 30, logo_font, RED)
    text("BAKIYE", W//2-45, 17, small, GRAY)
    text(f"{balance:,} TL", W//2-45, 40, font, YELLOW)
    text("CARPAN", W-130, 17, small, GRAY)
    current = multipliers[len(opened)-1] if opened else 0
    text(f"{current:.2f}x", W-130, 40, font, YELLOW)

    panel(left_panel)
    text("BAHIS TUTARI", 87, 91, small, GRAY)
    text(f"{bet:,} TL", 87, 133, font, WHITE)
    button(bet_btn, "BAHIS AYARLA", RED)
    text("KONTROLLER", 87, 185, small, YELLOW)
    text("Gizli kareyi ac", 87, 211, small)
    text("Bombadan kac", 87, 235, small)
    text("Odulu tahsil et", 87, 259, small)
    button(admin_btn, "ADMIN PANELI", DARK_RED)

    for i in range(9):
        row, col = i//3, i%3
        x, y = grid_x+col*(CELL+GAP), grid_y+row*(CELL+GAP)
        rect = pygame.Rect(x, y, CELL, CELL)
        color, label = PANEL2, "?"
        if i in opened:
            color, label = (15, 100, 45), "OK"
        if (game_over or admin_revealed) and i == mine:
            color, label = DARK_RED, "BOMBA"
        pygame.draw.rect(screen, BLACK, rect.inflate(5, 5), border_radius=12)
        pygame.draw.rect(screen, RED, rect, width=2, border_radius=12)
        pygame.draw.rect(screen, color, rect.inflate(-4, -4), border_radius=10)
        text(label, rect.centerx, rect.centery, small if label == "BOMBA" else big,
             GREEN if i in opened else WHITE)

    panel(right_panel)
    text("ODUL TABLOSU", W-90, 94, small, RED)
    for i, multiplier in enumerate(multipliers):
        y = 122+i*23
        color = GREEN if len(opened) == i+1 else YELLOW
        text(f"{i+1}. KARE", W-125, y, small, WHITE)
        text(f"{multiplier:.2f}x", W-55, y, small, color)

    if game_over:
        text("KAZANDIN!" if cashed else "KAYBETTIN!", W//2, H-75, font,
             GREEN if cashed else RED)
        button(restart_btn, "YENI TUR", YELLOW)
    else:
        button(cash_btn, "TAHSIL ET", GREEN, font)

    if admin_revealed:
        text("BOMBA KONUMU GOSTERILDI", W//2, H-65, small, YELLOW)

def draw_keypad(title, value, hidden=False):
    overlay = pygame.Surface((W, H))
    overlay.set_alpha(245)
    overlay.fill(BG)
    screen.blit(overlay, (0, 0))
    text(title, W//2, key_y-65, big, RED)
    shown = "*"*len(value) if hidden else (value or "0")
    text(shown, W//2, key_y-25, font, WHITE)
    button(close_btn, "X", RED)
    for n, rect in key_rects.items():
        button(rect, str(n), RED, font)
    button(zero_rect, "0", RED, font)
    button(delete_rect, "DEL", DARK_RED)
    if mode == "bet":
        button(confirm_rect, "ONAYLA", GREEN)

running = True
while running:
    draw_game()
    if mode == "admin":
        draw_keypad("ADMIN GIRISI", password, True)
    elif mode == "bet":
        draw_keypad("BAHIS BELIRLE", bet_input)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if mode != "game":
                mode = "game"
            else:
                running = False
        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            continue

        mx, my = event.pos

        if mode == "admin":
            if close_btn.collidepoint(mx, my):
                mode, password = "game", ""
                continue
            if delete_rect.collidepoint(mx, my):
                password = password[:-1]
            elif zero_rect.collidepoint(mx, my):
                if len(password) < 4:
                    password += "0"
            else:
                for n, rect in key_rects.items():
                    if rect.collidepoint(mx, my) and len(password) < 4:
                        password += str(n)
            if len(password) == 4:
                if password == ADMIN_PASSWORD:
                    admin_revealed = True
                password = ""
                mode = "game"
            continue

        if mode == "bet":
            if close_btn.collidepoint(mx, my):
                mode, bet_input = "game", ""
                continue
            if delete_rect.collidepoint(mx, my):
                bet_input = bet_input[:-1]
            elif zero_rect.collidepoint(mx, my):
                if len(bet_input) < 9:
                    bet_input += "0"
            elif confirm_rect.collidepoint(mx, my):
                if bet_input.isdigit():
                    amount = int(bet_input)
                    if 100 <= amount <= balance:
                        bet = amount
                        mode, bet_input = "game", ""
            else:
                for n, rect in key_rects.items():
                    if rect.collidepoint(mx, my) and len(bet_input) < 9:
                        bet_input += str(n)
            continue

        if admin_btn.collidepoint(mx, my):
            mode, password = "admin", ""
            continue

        if bet_btn.collidepoint(mx, my):
            if not game_over and len(opened) == 0:
                mode, bet_input = "bet", ""
            continue

        if game_over:
            if restart_btn.collidepoint(mx, my):
                new_game()
            continue

        if cash_btn.collidepoint(mx, my):
            cashout()
            continue

        for i in range(9):
            row, col = i//3, i%3
            x, y = grid_x+col*(CELL+GAP), grid_y+row*(CELL+GAP)
            rect = pygame.Rect(x, y, CELL, CELL)
            if rect.collidepoint(mx, my):
                if i in opened:
                    break
                if balance < bet:
                    message = "BAKIYE YETERSIZ"
                    break
                if i == mine:
                    lose_game()
                else:
                    opened.add(i)
                    if len(opened) == 8:
                        balance += int(bet*4.80)
                        game_over = True
                        cashed = True
                        message = "KAZANDIN!"
                break

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
