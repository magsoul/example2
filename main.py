import os
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 360))
clock = pygame.time.Clock()
move = 1
target_x,target_y = 0,0
player_x,player_y = 5,8
map=[[0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,1,0,0,0,1,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,1,0,0,0,1,0,0],
     [0,0,0,0,0,0,0,0,0],
     [0,0,0,0,0,0,0,0,0]]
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
        surface.fill((250, 0, 0))
        return surface
square = make_object("bricks",6)
wall = make_object("wall",6)
hero = make_object("hero", 10)
window = make_object("window", 10)
target = make_object("target",4)
player = make_object("player",6)
button = make_object("button",3)
def map_on():
  for i in range(len(map)):
    for j in range(len(map[i])):
      if map[i][j]==1 :
         screen.blit(wall,(750+98*i,100+98*j))
      elif map[i][j]==0:
         screen.blit(square,(750+98*i,100+98*j))
      else: return 0
      
running = True
while running:
    #
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            target_x, target_y = pygame.mouse.get_pos()
            if target_x<296 and target_x>200 and target_y<696 and target_y>600 and map[player_x-2][player_y-1]==0:
              player_x-=1
              move+=1
            target_x, target_y = pygame.mouse.get_pos()
            if target_x<396 and target_x>300 and target_y<696 and target_y>600 and map[player_x-1][player_y]==0:
              player_y+=1
              move+=1
            target_x, target_y = pygame.mouse.get_pos()
            if target_x<496 and target_x>400 and target_y<696 and target_y>600 and map[player_x][player_y-1]==0:
              player_x+=1
              move+=1
            target_x, target_y = pygame.mouse.get_pos()
            if target_x<396 and target_x>300 and target_y<596 and target_y>500 and map[player_x-1][player_y-2]==0:
              player_y-=1
              move+=1
            if player_x>9:
              player_x=9
            if player_x<1:
              player_x=1
            if player_y>9:
              player_y=9
            if player_y<1:
              player_y=1
              
            
        if pygame.mouse.get_pressed()[0]:  
            target_x, target_y = pygame.mouse.get_pos()
    #
    

    #
    screen.fill((100, 100, 100))
    map_on()
    screen.blit(player,(750-98+98*player_x,100-98+98*player_y))
    screen.blit(button,(200,600))
    screen.blit(button,(300,600))
    screen.blit(button,(400,600))
    screen.blit(button,(300,500))
    screen.blit(target,(target_x,target_y))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
