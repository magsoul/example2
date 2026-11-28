import os
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 360))
clock = pygame.time.Clock()

base_dir = os.path.dirname(os.path.abspath(__file__))


def make_object(name_of_sprite, size):
    sprite_path = os.path.join(base_dir, name_of_sprite + ".png")
    if os.path.exists(sprite_path):
        image = pygame.image.load(sprite_path).convert_alpha()
        w = int(image.get_width() * size)
        h = int(image.get_height() * size)
        return pygame.transform.scale(image, (w, h))
    else:
        side = int(32 * size)
        surface = pygame.Surface((side, side))
        surface.fill((100, 220, 120))
        return surface


hero = make_object("hero", 10)
mouse = make_object("mouse", 5)

x, y = 100, 100
target_x, target_y = x, y
speed = 6

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            target_x, target_y = pygame.mouse.get_pos()

    if pygame.mouse.get_pressed()[0]:
        target_x, target_y = pygame.mouse.get_pos()

    if x < target_x:
        x += min(speed, target_x - x)
    elif x > target_x:
        x -= min(speed, x - target_x)

    if y < target_y:
        y += min(speed, target_y - y)
    elif y > target_y:
        y -= min(speed, y - target_y)

    screen.fill((25, 35, 45))
    screen.blit(hero, (x, y))
    screen.blit(mouse, (target_x - 50, target_y - 50))
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
```[span_3](start_span)[span_3](end_span)

---

### 2. Куда: `buildozer.spec` (в корне репозитория)
Открой `buildozer.spec` через карандаш (**Edit this file**) и замени всё содержимое на это:

```ini
[app]

title = Frog Game
package.name = froggame
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ogg,mp3

version = 0.1

requirements = python3,pygame-ce

orientation = landscape
fullscreen = 1

android.accept_sdk_license = True
android.api = 33
android.minapi = 24
android.ndk = 27c
android.archs = arm64-v8a

[buildozer]

log_level = 2
warn_on_root = 1
