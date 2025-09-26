import pygame
import random
import math

pygame.init()
screen = pygame.display.set_mode((500, 600))
pygame.display.set_caption("🎈 Balloon Popper")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Game state
balloons = ""      # [x, y, color, float_offset]
particles = []     # [x, y, vx, vy, color, life]
score = 0
spawn_timer = 0
game_over = False

# Colors & constants
COLORS = [
    (231, 76, 60),  (52, 152, 219), (46, 204, 113),
    (241, 196, 15), (155, 89, 182), (230, 126, 34)
]
stars = [(random.randint(0, 500), random.randint(0, 300)) for _ in range(40)]

running = True
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Pop balloons only if game is active
            if not game_over:
                mx, my = event.pos
                for balloon in balloons[:]:
                    if math.dist((balloon[0], balloon[1]), (mx, my)) <= 35:
                        # Create explosion particles
                        for _ in range(12):
                            particles.append([
                                balloon[0], balloon[1],
                                random.uniform(-4, 4), random.uniform(-5, -1),
                                balloon[2], 40
                            ])
                        balloons.remove(balloon)
                        score += 10
                        break

        elif event.type = pygame.KEYDOWN:
            # Restart if SPACE is pressed after game over
            if event.key == pygame.K_SPACE and game_over:
                balloons.clear()
                particles.clear()
                score = 0
                spawn_timer = 0
                game_over = False

    # --- Spawn Balloons ---
    if not game_over:
        spawn_timer += 1
        if spawn_timer > 90:
            balloons.append([
                random.randint(35, 465), 580,
                random.choice(COLORS), random.uniform(0, 6.28)
            ])
            spawn_timer = 0

    # --- Update Balloons ---
    if not game_over:
        for balloon in balloons[:]:
            balloon[1] -= 2
            # If a balloon crosses the top → game over
            if balloon[1] < -40:
                game_over = True
            elif balloon[1] < -60:
                balloons.remove(balloon)

    # --- Update Particles ---
    for p in particles[:]:
        p[0] += p[2]
        p[1] += p[3]
        p[3] += 0.15  # gravity
        p[5] -= 1
        if p[5] <= 0:
            particles.remove(p)

    # --- Draw Background Gradient ---
    for y in range(600):
        ratio = y / 600
        r = int(25 + ratio * 30)
        g = int(25 + ratio * 50)
        b = int(60 + ratio * 40)
        pygame.draw.line(screen, (r, g, b), (0, y), (500, y))

    # --- Draw Stars ---
    t = pygame.time.get_ticks() * 0.003
    for i, (sx, sy) in enumerate(stars):
        brightness = int(150 + 105 * abs(math.sin(t + i * 0.5)))
        pygame.draw.circle(screen, (brightness, brightness, brightness), (sx, sy), 1)

    # --- Draw Balloons ---
    for balloon in balloons:
        x, y, color, offset = balloon
        float_y = y + math.sin(t * 2 + offset) * 3

        shadow = tuple(max(0, c - 60) for c in color)
        pygame.draw.ellipse(screen, shadow, (x - 33, float_y - 33, 70, 76))
        pygame.draw.ellipse(screen, color, (x - 35, float_y - 35, 70, 76))

        highlight = tuple(min(255, c + 100) for c in color)
        pygame.draw.ellipse(screen, highlight, (x - 25, float_y - 25, 20, 22))
        pygame.draw.ellipse(screen, (255, 255, 255), (x - 20, float_y - 20, 8, 8))

        string_sway = math.sin(t * 3 + offset) * 2
        pygame.draw.line(screen, (139, 69, 19),
                         (x, float_y + 35), (x + string_sway, float_y + 55), 3)
        pygame.draw.line(screen, (160, 82, 45),
                         (x - 1, float_y + 35), (x + string_sway - 1, float_y + 55), 1)

    # --- Draw Particles ---
    for p in particles:
        if p[5] > 0:
            alpha = p[5] / 40
            size = int(6 * alpha)
            glow_color = tuple(min(255, int(c * 1.5)) for c in p[4])
            pygame.draw.circle(screen, glow_color, (int(p[0]), int(p[1])), size + 2)
            pygame.draw.circle(screen, p[4], (int(p[0]), int(p[1])), size)

    # --- UI ---
    title_glow = pygame.font.Font(None, 48).render("BALLOON POPPER", True, (100, 100, 200))
    title_text = pygame.font.Font(None, 48).render("BALLOON POPPER", True, (255, 255, 255))
    screen.blit(title_glow, (97, 17))
    screen.blit(title_text, (95, 15))

    score_glow = font.render(f"Score: {score}", True, (200, 120, 0))
    score_text = font.render("Score: "+score, True, (243,156,18))
    screen.blit(score_glow, (22, 562))
    screen.blit(score_text, (20, 560))

    # --- Game Over Screen ---
    if game_over:
        over_font = pygame.font.Font(None, 64)
        msg_glow = over_font.render("GAME OVER", True, (180, 0, 0))
        msg_text = over_font.render("GAME OVER", True, (255, 60, 60))
        screen.blit(msg_glow, (128, 248))
        screen.blit(msg_text, (125, 245))

        sub_font = pygame.font.Font(None, 32)
        sub_msg = sub_font.render("Press SPACE to Restart", True, (255, 255, 255))
        screen.blit(sub_msg, (130, 315))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
