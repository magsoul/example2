import os
import pygame

pygame.init()

# Размер игрового окна
WIDTH = 640
HEIGHT = 360

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Frog Game")

clock = pygame.time.Clock()

# Папка, в которой находится main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Создание игрового объекта
def make_object(image, x, y, scale):
    path = os.path.join(BASE_DIR, image)

    picture = pygame.image.load(path).convert_alpha()

    width = picture.get_width() * scale
    height = picture.get_height() * scale

    picture = pygame.transform.scale(
        picture,
        (width, height)
    )

    rect = picture.get_rect(topleft=(x, y))

    return picture, rect


# Загрузка изображений
hero_image, hero_rect = make_object(
    "hero.png", 100, 100, 10
)

mouse_image, mouse_rect = make_object(
    "mouse.png", 300, 100, 5
)


# Игровой цикл
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Перемещение героя по нажатию мыши
        if event.type == pygame.MOUSEBUTTONDOWN:
            hero_rect.center = event.pos

    # Очистка экрана
    screen.fill((30, 30, 30))

    # Отрисовка объектов
    screen.blit(hero_image, hero_rect)
    screen.blit(mouse_image, mouse_rect)

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
