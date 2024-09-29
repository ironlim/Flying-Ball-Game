import pygame
import random
import time
import math

pygame.init()

animation_timer = 0
clock = pygame.time.Clock()

WIDTH, HEIGHT = 800, 600
BALL_RADIUS = 20
MOUTH_WIDTH, MOUTH_HEIGHT = 60, 60
BALL_SPEED = 6
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GRAY = (200, 200, 200)
FPS = 60

win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flying Ball")

pygame.font.init()
font = pygame.font.SysFont(None, 36)
large_font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 24)

background_image = pygame.image.load("background.jpg").convert()
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

hover_sound = pygame.mixer.Sound("hover.wav")

LANGUAGES = {
    "中文": {
        "title": "飞球游戏",
        "start": "开始游戏",
        "settings": "设置",
        "quit": "退出",
        "difficulty": "选择难度",
        "easy": "简单",
        "medium": "中等",
        "hard": "困难",
        "score": "得分",
        "pause": "暂停",
        "continue": "继续",
        "restart": "重新开始",
        "game_over": "游戏结束!",
        "game_paused": "游戏暂停",
        "main_menu": "主菜单",
        "settings_title": "设置",
        "resolution": "分辨率",
        "fullscreen": "全屏",
        "on": "开",
        "off": "关",
        "apply": "应用",
        "back": "返回",
        "general_settings": "常规设置",
        "display_settings": "显示设置",
        "ball_speed": "球速",
        "how_to_play": "如何游戏",
        "tutorial": "使用左右箭头键控制球的移动。\n让下落的黑色方块碰到球来得分。\n如果方块落到底部未碰到球，游戏结束。",
        "start_game": "开始游戏"
    },
    "English": {
        "title": "Flying Ball",
        "start": "Start Game",
        "settings": "Settings",
        "quit": "Quit",
        "difficulty": "Select Difficulty",
        "easy": "Easy",
        "medium": "Medium",
        "hard": "Hard",
        "score": "Score",
        "pause": "Pause",
        "continue": "Continue",
        "restart": "Restart",
        "game_over": "Game Over!",
        "game_paused": "Game Paused",
        "main_menu": "Main Menu",
        "settings_title": "Settings",
        "resolution": "Resolution",
        "fullscreen": "Fullscreen",
        "on": "On",
        "off": "Off",
        "apply": "Apply",
        "back": "Back",
        "general_settings": "General Settings",
        "display_settings": "Display Settings",
        "ball_speed": "Ball Speed",
        "how_to_play": "How to Play",
        "tutorial": "Use left and right arrow keys to move the ball.\nLet the falling black squares hit the ball to score points.\nIf a square reaches the bottom without hitting the ball,\n the game ends.",
        "start_game": "Start Game"
    }
}

current_language = "English"
current_resolution = (WIDTH, HEIGHT)
fullscreen = False
ball_speed = 6
particles = []

def create_particles(num):
    global particles
    particles = []
    for _ in range(num):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        size = random.randint(1, 3)
        speed = random.uniform(0.5, 2)
        particles.append([x, y, size, speed])

def update_particles():
    for particle in particles:
        particle[1] += particle[3]
        if particle[1] > HEIGHT:
            particle[1] = 0
            particle[0] = random.randint(0, WIDTH)

def draw_particles():
    for particle in particles:
        pygame.draw.circle(win, WHITE, (int(particle[0]), int(particle[1])), particle[2])

def draw_animated_title(text, x, y, color):
    global animation_timer
    title_surf = large_font.render(text, True, color)
    title_rect = title_surf.get_rect(center=(x, y))
    offset = math.sin(animation_timer * 2) * 10
    win.blit(title_surf, (title_rect.x, title_rect.y + offset))

def draw_ball(x, y):
    pygame.draw.circle(win, RED, (x, y), BALL_RADIUS)

def draw_mouth(x, y):
    pygame.draw.rect(win, BLACK, (x, y, MOUTH_WIDTH, MOUTH_HEIGHT))

def draw_animated_button(text, x, y, width, height, color, hover_color=None, text_color=WHITE):
    global animation_timer
    button_rect = pygame.Rect(x, y, width, height)
    mouse_pos = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    if hover_color is None:
        hover_color = tuple(min(c + 20, 255) for c in color)

    pulse = math.sin(animation_timer) * 5
    expanded_rect = button_rect.inflate(pulse, pulse)

    if button_rect.collidepoint(mouse_pos):
        if click[0] == 1:
            pygame.draw.rect(win, tuple(max(c - 20, 0) for c in color), expanded_rect)
            hover_sound.play()
        else:
            pygame.draw.rect(win, hover_color, expanded_rect)
    else:
        pygame.draw.rect(win, color, expanded_rect)

    text_surf = font.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=button_rect.center)
    win.blit(text_surf, text_rect)

    return button_rect

def draw_pause_button():
    pygame.draw.rect(win, GRAY, (WIDTH - 70, 10, 60, 30))
    pause_text = small_font.render(LANGUAGES[current_language]["pause"], True, BLACK)
    win.blit(pause_text, (WIDTH - 55, 15))

def draw_language_button():
    pygame.draw.rect(win, GRAY, (WIDTH - 100, 10, 90, 30))
    lang_text = small_font.render(current_language, True, BLACK)
    win.blit(lang_text, (WIDTH - 90, 15))

def toggle_language():
    global current_language
    current_language = "English" if current_language == "中文" else "中文"

def draw_version_info():
    version_text = small_font.render("Version 1.0", True, GRAY)
    copyright_text = small_font.render("© 2023 wc6nm", True, GRAY)
    win.blit(version_text, (10, HEIGHT - 40))
    win.blit(copyright_text, (10, HEIGHT - 20))

def show_tutorial():
    tutorial_screen = True
    while tutorial_screen:
        win.blit(background_image, (0, 0))
        update_particles()
        draw_particles()
        title = large_font.render(LANGUAGES[current_language]["how_to_play"], True, BLUE)
        win.blit(title, (WIDTH/2 - title.get_width()/2, 50))

        tutorial_text = LANGUAGES[current_language]["tutorial"].split('\n')
        for i, line in enumerate(tutorial_text):
            text = font.render(line, True, BLACK)
            win.blit(text, (WIDTH/2 - text.get_width()/2, 150 + i * 40))

        start_button = draw_animated_button(LANGUAGES[current_language]["start_game"], WIDTH/2 - 100, HEIGHT - 100, 200, 50, GREEN)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button.collidepoint(event.pos):
                    return True

    return False

def show_splash_screen():
    global clock
    splash_screen = True
    start_time = pygame.time.get_ticks()
    fade_duration = 2000
    display_duration = 3000

    while splash_screen:
        current_time = pygame.time.get_ticks()
        elapsed_time = current_time - start_time

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                return True

        win.blit(background_image, (0, 0))
        update_particles()
        draw_particles()

        if elapsed_time < fade_duration:
            alpha = int(255 * (elapsed_time / fade_duration))
        elif elapsed_time > display_duration + fade_duration:
            alpha = int(255 * (1 - (elapsed_time - display_duration - fade_duration) / fade_duration))
            if alpha <= 0:
                return True
        else:
            alpha = 255

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((255, 255, 255, 255 - alpha))
        win.blit(overlay, (0, 0))

        title_text = large_font.render(LANGUAGES[current_language]["title"], True, BLUE)
        title_text.set_alpha(alpha)
        title_rect = title_text.get_rect(center=(WIDTH/2, HEIGHT/2 - 50))
        win.blit(title_text, title_rect)

        author_text = font.render("by wc6nm", True, BLACK)
        author_text.set_alpha(alpha)
        author_rect = author_text.get_rect(center=(WIDTH/2, HEIGHT/2 + 50))
        win.blit(author_text, author_rect)

        pygame.display.update()
        clock.tick(60)

    return True

def settings_menu():
    global current_resolution, fullscreen, WIDTH, HEIGHT, win, ball_speed, animation_timer, background_image
    
    temp_resolution = current_resolution
    temp_fullscreen = fullscreen
    temp_ball_speed = ball_speed
    
    resolutions = [(800, 600), (1024, 768), (1280, 720), (1920, 1080)]
    
    running = True
    while running:
        clock.tick(FPS)
        animation_timer += 0.1

        win.blit(background_image, (0, 0))
        update_particles()
        draw_particles()

        title = large_font.render(LANGUAGES[current_language]["settings_title"], True, BLUE)
        win.blit(title, (WIDTH/2 - title.get_width()/2, 50))

        resolution_button = draw_animated_button(f"{LANGUAGES[current_language]['resolution']}: {temp_resolution[0]}x{temp_resolution[1]}", WIDTH/2 - 150, 150, 300, 50, GREEN)
        fullscreen_button = draw_animated_button(f"{LANGUAGES[current_language]['fullscreen']}: {LANGUAGES[current_language]['on'] if temp_fullscreen else LANGUAGES[current_language]['off']}", WIDTH/2 - 150, 220, 300, 50, GREEN)
        ball_speed_button = draw_animated_button(f"{LANGUAGES[current_language]['ball_speed']}: {temp_ball_speed}", WIDTH/2 - 150, 290, 300, 50, GREEN)

        apply_button = draw_animated_button(LANGUAGES[current_language]["apply"], WIDTH/2 - 100, HEIGHT - 180, 200, 50, GREEN)
        back_button = draw_animated_button(LANGUAGES[current_language]["back"], WIDTH/2 - 100, HEIGHT - 100, 200, 50, RED)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if resolution_button.collidepoint(mouse_pos):
                    current_index = resolutions.index(temp_resolution)
                    temp_resolution = resolutions[(current_index + 1) % len(resolutions)]
                elif fullscreen_button.collidepoint(mouse_pos):
                    temp_fullscreen = not temp_fullscreen
                elif ball_speed_button.collidepoint(mouse_pos):
                    temp_ball_speed = (temp_ball_speed % 20) + 1
                elif apply_button.collidepoint(mouse_pos):
                    display_changed = (current_resolution != temp_resolution) or (fullscreen != temp_fullscreen)
                    
                    current_resolution = temp_resolution
                    fullscreen = temp_fullscreen
                    ball_speed = temp_ball_speed
                    
                    if display_changed:
                        fade_surface = pygame.Surface((WIDTH, HEIGHT))
                        fade_surface.fill(BLACK)
                        for alpha in range(0, 255, 5):
                            fade_surface.set_alpha(alpha)
                            win.blit(background_image, (0, 0))
                            update_particles()
                            draw_particles()
                            win.blit(fade_surface, (0, 0))
                            pygame.display.update()
                            pygame.time.wait(20)
                        
                        WIDTH, HEIGHT = current_resolution
                        win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN if fullscreen else 0)
                        background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))
                        create_particles(100)
                        
                        for alpha in range(255, 0, -5):
                            fade_surface.set_alpha(alpha)
                            win.blit(background_image, (0, 0))
                            update_particles()
                            draw_particles()
                            win.blit(fade_surface, (0, 0))
                            pygame.display.update()
                            pygame.time.wait(20)
                    
                    return True
                elif back_button.collidepoint(mouse_pos):
                    return True

    return True

def main_menu():
    global current_language, animation_timer, background_image
    menu = True
    selected_difficulty = None
    create_particles(100)

    while menu:
        clock.tick(FPS)
        animation_timer += 0.1

        win.blit(background_image, (0, 0))
        update_particles()
        draw_particles()

        draw_animated_title(LANGUAGES[current_language]["title"], WIDTH/2, 100, BLUE)

        start_button = draw_animated_button(LANGUAGES[current_language]["start"], WIDTH/2 - 100, HEIGHT/2 - 75, 200, 50, GREEN)
        settings_button = draw_animated_button(LANGUAGES[current_language]["settings"], WIDTH/2 - 100, HEIGHT/2, 200, 50, BLUE)
        quit_button = draw_animated_button(LANGUAGES[current_language]["quit"], WIDTH/2 - 100, HEIGHT/2 + 75, 200, 50, RED)
        
        draw_language_button()
        draw_version_info()

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, None
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if WIDTH - 100 <= mouse_pos[0] <= WIDTH - 10 and 10 <= mouse_pos[1] <= 40:
                    toggle_language()
                elif start_button.collidepoint(mouse_pos):
                    difficulty_menu = True
                    while difficulty_menu:
                        win.blit(background_image, (0, 0))
                        update_particles()
                        draw_particles()
                        draw_animated_title(LANGUAGES[current_language]["difficulty"], WIDTH/2, 100, BLUE)

                        easy_button = draw_animated_button(LANGUAGES[current_language]["easy"], WIDTH/2 - 100, HEIGHT/2 - 120, 200, 50, GREEN)
                        medium_button = draw_animated_button(LANGUAGES[current_language]["medium"], WIDTH/2 - 100, HEIGHT/2 - 55, 200, 50, BLUE)
                        hard_button = draw_animated_button(LANGUAGES[current_language]["hard"], WIDTH/2 - 100, HEIGHT/2 + 10, 200, 50, RED)
                        back_button = draw_animated_button(LANGUAGES[current_language]["main_menu"], WIDTH/2 - 100, HEIGHT/2 + 75, 200, 50, GRAY)

                        pygame.display.update()

                        for diff_event in pygame.event.get():
                            if diff_event.type == pygame.QUIT:
                                return False, None
                            if diff_event.type == pygame.MOUSEBUTTONDOWN:
                                mouse_pos = pygame.mouse.get_pos()
                                if easy_button.collidepoint(mouse_pos):
                                    return True, 2
                                elif medium_button.collidepoint(mouse_pos):
                                    return True, 3
                                elif hard_button.collidepoint(mouse_pos):
                                    return True, 4
                                elif back_button.collidepoint(mouse_pos):
                                    difficulty_menu = False
                        
                        clock.tick(FPS)
                        animation_timer += 0.1
                elif settings_button.collidepoint(mouse_pos):
                    settings_menu()
                elif quit_button.collidepoint(mouse_pos):
                    return False, None

    return False, None

def main():
    global WIDTH, HEIGHT, win, ball_speed, clock, animation_timer, background_image

    if not show_splash_screen():
        return

    create_particles(100)

    while True:
        play_game, mouth_drop_speed = main_menu()
        if not play_game:
            break
        
        if not show_tutorial():
            break
        
        def reset_game():
            nonlocal ball_x, ball_y, mouths, score, extra_mouth_added, waiting_for_extra_mouth, extra_mouth_timer
            ball_x = WIDTH // 2
            ball_y = HEIGHT - BALL_RADIUS
            mouths = [{"x": random.randint(0, WIDTH - MOUTH_WIDTH), "y": -MOUTH_HEIGHT}]
            score = 0
            extra_mouth_added = False
            waiting_for_extra_mouth = False
            extra_mouth_timer = 0

        ball_x = WIDTH // 2
        ball_y = HEIGHT - BALL_RADIUS
        mouths = [{"x": random.randint(0, WIDTH - MOUTH_WIDTH), "y": -MOUTH_HEIGHT}]
        score = 0
        extra_mouth_added = False
        waiting_for_extra_mouth = False
        extra_mouth_timer = 0

        game_over = False
        paused = False
        run = True

def main():
    global WIDTH, HEIGHT, win, ball_speed, clock, animation_timer, background_image

    if not show_splash_screen():
        return

    create_particles(100)

    running = True
    while running:
        play_game, mouth_drop_speed = main_menu()
        if not play_game:
            running = False
            break

        if not show_tutorial():
            running = False
            break

        ball_x = WIDTH // 2
        ball_y = HEIGHT - BALL_RADIUS
        mouths = [{"x": random.randint(0, WIDTH - MOUTH_WIDTH), "y": -MOUTH_HEIGHT}]
        score = 0
        extra_mouth_added = False
        waiting_for_extra_mouth = False
        extra_mouth_timer = 0

        game_over = False
        paused = False
        game_running = True

        while game_running:
            clock.tick(FPS)
            animation_timer += 0.1
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    game_running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_x, mouse_y = event.pos
                    if WIDTH - 70 <= mouse_x <= WIDTH - 10 and 10 <= mouse_y <= 40:
                        paused = not paused
                    elif game_over or paused:
                        if WIDTH/2 - 100 <= mouse_x <= WIDTH/2 + 100:
                            if HEIGHT/2 - 95 <= mouse_y <= HEIGHT/2 - 45:
                                if paused:
                                    paused = False
                            elif HEIGHT/2 - 30 <= mouse_y <= HEIGHT/2 + 20:
                                ball_x = WIDTH // 2
                                ball_y = HEIGHT - BALL_RADIUS
                                mouths = [{"x": random.randint(0, WIDTH - MOUTH_WIDTH), "y": -MOUTH_HEIGHT}]
                                score = 0
                                extra_mouth_added = False
                                waiting_for_extra_mouth = False
                                extra_mouth_timer = 0
                                game_over = False
                                paused = False
                            elif HEIGHT/2 + 35 <= mouse_y <= HEIGHT/2 + 85:
                                game_running = False
                            elif HEIGHT/2 + 100 <= mouse_y <= HEIGHT/2 + 150:
                                running = False
                                game_running = False

            if not game_over and not paused:
                keys = pygame.key.get_pressed()

                if keys[pygame.K_LEFT] and ball_x - ball_speed > 0:
                    ball_x -= ball_speed
                if keys[pygame.K_RIGHT] and ball_x + ball_speed < WIDTH:
                    ball_x += ball_speed

                for mouth in mouths:
                    mouth["y"] += mouth_drop_speed

                for mouth in mouths:
                    if (ball_x - BALL_RADIUS < mouth["x"] + MOUTH_WIDTH and
                        ball_x + BALL_RADIUS > mouth["x"] and
                        ball_y - BALL_RADIUS < mouth["y"] + MOUTH_HEIGHT and
                        ball_y + BALL_RADIUS > mouth["y"]):
                        score += 1
                        mouth["y"] = -MOUTH_HEIGHT
                        mouth["x"] = random.randint(0, WIDTH - MOUTH_WIDTH)
                        
                        if score == 5 and not extra_mouth_added and not waiting_for_extra_mouth:
                            waiting_for_extra_mouth = True
                            extra_mouth_timer = pygame.time.get_ticks()

                if waiting_for_extra_mouth and not extra_mouth_added:
                    current_time = pygame.time.get_ticks()
                    if current_time - extra_mouth_timer >= random.randint(1000, 2000):
                        new_mouth = {"x": random.randint(0, WIDTH - MOUTH_WIDTH), "y": -MOUTH_HEIGHT}
                        mouths.append(new_mouth)
                        extra_mouth_added = True
                        waiting_for_extra_mouth = False

                for mouth in mouths[:]:
                    if mouth["y"] > HEIGHT:
                        game_over = True
                        break

            win.blit(background_image, (0, 0))
            update_particles()
            draw_particles()
            draw_ball(ball_x, ball_y)
            for mouth in mouths:
                draw_mouth(mouth["x"], mouth["y"])
            
            score_text = font.render(f"{LANGUAGES[current_language]['score']}: {score}", True, BLUE)
            win.blit(score_text, (10, 10))
            
            draw_pause_button()
            
            if game_over or paused:
                overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                overlay.fill((0, 0, 0, 128))
                win.blit(overlay, (0, 0))
                
                if game_over:
                    game_over_text = font.render(LANGUAGES[current_language]["game_over"], True, RED)
                    win.blit(game_over_text, (WIDTH/2 - game_over_text.get_width()/2, HEIGHT/2 - 160))
                    
                    restart_button = draw_animated_button(LANGUAGES[current_language]["restart"], WIDTH/2 - 100, HEIGHT/2 - 30, 200, 50, GREEN)
                    main_menu_button = draw_animated_button(LANGUAGES[current_language]["main_menu"], WIDTH/2 - 100, HEIGHT/2 + 35, 200, 50, GRAY)
                    quit_button = draw_animated_button(LANGUAGES[current_language]["quit"], WIDTH/2 - 100, HEIGHT/2 + 100, 200, 50, RED)
                
                elif paused:
                    pause_text = font.render(LANGUAGES[current_language]["game_paused"], True, WHITE)
                    win.blit(pause_text, (WIDTH/2 - pause_text.get_width()/2, HEIGHT/2 - 160))
                    
                    continue_button = draw_animated_button(LANGUAGES[current_language]["continue"], WIDTH/2 - 100, HEIGHT/2 - 95, 200, 50, BLUE)
                    restart_button = draw_animated_button(LANGUAGES[current_language]["restart"], WIDTH/2 - 100, HEIGHT/2 - 30, 200, 50, GREEN)
                    main_menu_button = draw_animated_button(LANGUAGES[current_language]["main_menu"], WIDTH/2 - 100, HEIGHT/2 + 35, 200, 50, GRAY)
                    quit_button = draw_animated_button(LANGUAGES[current_language]["quit"], WIDTH/2 - 100, HEIGHT/2 + 100, 200, 50, RED)

            pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
    input("按回车键退出...")
