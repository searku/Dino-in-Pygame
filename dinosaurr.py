import pygame
import random

pygame.init()
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.mixer.init()

black = (0, 0, 0)
white = (255, 255, 255)
green = (0, 255, 0)

screen_width = 1000
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))

clock = pygame.time.Clock()
FPS = 60

dino_img = pygame.image.load("dino.webp")
obstacle_img = pygame.image.load("cactus.webp")
ground_img = pygame.image.load("ground.png")

dino_img = pygame.transform.scale(dino_img, (60, 60))

impact_sfx = pygame.mixer.Sound('impact.sfx.mp3')
impact_sfx.set_volume(0.5)

soundtrack = pygame.mixer.Sound('soundtrack.mp3')
soundtrack.play(-1)
soundtrack.set_volume(0.3)

jump_sfx = pygame.mixer.Sound('jump.sfx.wav')
jump_sfx.set_volume(0.5)

class Dino:
    def __init__(self):
        self.x = 50
        self.y = 300
        self.width = 60
        self.height = 60
        self.is_jumping = False
        self.jump_count = 15
        self.image = dino_img
        self.jump_counter = 0

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def jump(self):
        if self.is_jumping:

            if self.jump_count >= -15:

                neg = 1

                if self.jump_count < 0:
                    neg = -1

                self.y -= (self.jump_count ** 2) * 0.2 * neg
                self.jump_count -= 1

            else:
                self.is_jumping = False
                self.jump_count = 15

class Obstacle:
    def __init__(self, x, y, speed, width, height):

        self.x = x
        self.y = y

        self.speed = speed

        self.width = width
        self.height = height

        self.passed = False

        self.image = pygame.transform.scale(
            obstacle_img,
            (self.width, self.height)
        )

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def move(self):
        self.x -= self.speed

        if self.x < -self.width:

            self.x = random.randint(1000, 1300)

            self.speed = random.uniform(game_speed, game_speed + 5)

            self.width = random.randint(30, 60)
            self.height = random.randint(50, 100)

            self.passed = False

            self.image = pygame.transform.scale(
                obstacle_img,
                (self.width, self.height)
            )

class Ground:
    def __init__(self, y, speed):
        self.image = ground_img
        self.x1 = 0
        self.x2 = self.image.get_width()
        self.y = y
        self.speed = speed

    def move(self):
        self.x1 -= self.speed
        self.x2 -= self.speed

        if self.x1 <= -self.image.get_width():
            self.x1 = self.x2 + self.image.get_width()

        if self.x2 <= -self.image.get_width():
            self.x2 = self.x1 + self.image.get_width()

    def draw(self, screen):
        screen.blit(self.image, (self.x1, self.y))
        screen.blit(self.image, (self.x2, self.y))

def check_collision(dino, obstacle):

    if dino.x < obstacle.x + obstacle.width and dino.x + dino.width > obstacle.x:

        if dino.y + dino.height > obstacle.y:
            impact_sfx.play()
            print("Столкновение!")
            return True

    return False

def display_score(score, high_score, screen):
    font = pygame.font.Font(None, 36)

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    high_score_text = font.render(f'High Score: {high_score}', True, (0, 0, 0))

    screen.blit(score_text, (10, 10))
    screen.blit(high_score_text, (10, 50))

def pygame_over(screen):
    font = pygame.font.Font(None, 48)

    text = font.render(
        'Game Over! press SPACE to restart',
        True,
        (255, 0, 0)
    )

    screen.blit(
        text,
        (
            screen_width // 2 - text.get_width() // 2,
            screen_height // 2 - text.get_height() // 2
        )
    )

    pygame.display.update()

    waiting = True

    while waiting:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    waiting = False

def main_menu():

    menu = True

    title_font = pygame.font.Font(None, 72)
    text_font = pygame.font.Font(None, 42)

    while menu:

        screen.fill((255, 255, 255))

        title = title_font.render("DINO GAME", True, (0, 0, 0))
        text = text_font.render("Press SPACE to Start", True, (50, 50, 50))

        screen.blit(
            title,
            (
                screen_width // 2 - title.get_width() // 2,
                180
            )
        )

        screen.blit(
            text,
            (
                screen_width // 2 - text.get_width() // 2,
                300
            )
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    menu = False

main_menu()

running = True

game_speed = 5

ground = Ground(350, game_speed)

dino = Dino()

obstacles = [
    Obstacle(
        1000,
        300,
        game_speed,
        random.randint(20, 80),
        random.randint(20,100)
    )
]

score = 0
high_score = 0

while running:

    screen.fill((255, 255, 255))

    ground.speed = game_speed

    ground.move()
    ground.draw(screen)

    dino.draw(screen)

    for obstacle in obstacles:
        obstacle.speed = game_speed
        obstacle.draw(screen)
        obstacle.move()

    for obstacle in obstacles:

        if check_collision(dino, obstacle):

            if score > high_score:
                high_score = score

            pygame_over(screen)

            score = 0
            game_speed = 5

            dino.y = 300

            for obstacle in obstacles:
                obstacle.x = random.randint(1000, 1600)
                obstacle.passed = False

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not dino.is_jumping:

        if keys[pygame.K_SPACE]:
            dino.is_jumping = True
            jump_sfx.play()

    dino.jump()

    for obstacle in obstacles:

        if obstacle.x + obstacle.width < dino.x and not obstacle.passed:

            score += 1
            obstacle.passed = True

            game_speed += 0.3

    display_score(score, high_score, screen)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()