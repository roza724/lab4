# Напишіть програму, яка дозволяє згенерувати поле лабіринту з
# одним входом та одним виходом розмірністю 25 на 25 позицій та
# реалізуйте ігровий процес, який дозволяє покроково провести персонажа
# від початку до кінця лабіринту.
# Позиція персонажа (клітинка 1*1) задається указуванням пари
# координат.
# При кожному кроці відбувається виведення поточного розміщення
# на псевдо карті, яка також по новому перерисовується.
# Персонаж може переміщатися лише по горизонталі і вертикалі, та
# не може проходити через стіни лабіринту.
# Гравець виграє, якщо персонаж досягає виходу.

import pygame
import random 

PINK=(221,160,221)
WHITE=(255,255,255)
BLUE=(29,32,76)
GREEN=(0, 200, 0)
RED=(200, 0, 0)

CELL_SIZE = 20
GRID_SIZE = 25
SCREEN_WIDTH = CELL_SIZE * GRID_SIZE
SCREEN_HEIGHT = CELL_SIZE * GRID_SIZE

class Player(pygame.sprite.Sprite):
    def __init__(self, x,y, img='cat.png'):
        super().__init__()
        self.image=pygame.image.load(img).convert_alpha()
        self.image=pygame.transform.scale(self.image,(CELL_SIZE,CELL_SIZE))
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
        self.change_x=0
        self.change_y=0
        self.walls=None

    def update(self):
        self.rect.x += self.change_x
        block_hit_list=pygame.sprite.spritecollide(self, self.walls, False)
        for block in block_hit_list:
            if self.change_x>0:
                self.rect.right=block.rect.left
            elif self.change_x<0:
                self.rect.left=block.rect.right

        self.rect.y += self.change_y
        block_hit_list=pygame.sprite.spritecollide(self,self.walls, False)
        for block in block_hit_list:
            if self.change_y>0:
                self.rect.bottom=block.rect.top
            elif self.change_y<0:
                self.rect.top=block.rect.bottom

class Wall(pygame.sprite.Sprite):
    def __init__(self, x,y,width,height,color=BLUE):
        super().__init__()
        self.image=pygame.Surface([width, height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y

def generate_maze(width, height):
    maze = [[1 for _ in range(width)] for _ in range(height)]

    def carve(x, y):
        maze[y][x] = 0
        dirs = [(2,0),(-2,0),(0,2),(0,-2)]
        random.shuffle(dirs)
        for dx,dy in dirs:
            nx, ny = x+dx, y+dy
            if 0 < nx < width and 0 < ny < height and maze[ny][nx] == 1:
                maze[y+dy//2][x+dx//2] = 0
                carve(nx, ny)

    carve(1,1)
    return maze

pygame.init()
screen=pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption('Maze')
all_sprite_list=pygame.sprite.Group()
wall_list=pygame.sprite.Group()

for i in range(GRID_SIZE):
    wall_top = Wall(i*CELL_SIZE, 0, CELL_SIZE, CELL_SIZE)
    wall_bottom = Wall(i*CELL_SIZE, (GRID_SIZE-1)*CELL_SIZE, CELL_SIZE, CELL_SIZE)
    wall_list.add(wall_top, wall_bottom)
    all_sprite_list.add(wall_top, wall_bottom)

for j in range(GRID_SIZE):
    wall_left = Wall(0, j*CELL_SIZE, CELL_SIZE, CELL_SIZE)
    wall_right = Wall((GRID_SIZE-1)*CELL_SIZE, j*CELL_SIZE, CELL_SIZE, CELL_SIZE)
    wall_list.add(wall_left, wall_right)
    all_sprite_list.add(wall_left, wall_right)

maze = generate_maze(GRID_SIZE, GRID_SIZE)

for y in range(GRID_SIZE):
    for x in range(GRID_SIZE):
        if maze[y][x] == 1:  
            wall = Wall(x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE)
            wall_list.add(wall)
            all_sprite_list.add(wall)


start_x, start_y = CELL_SIZE, CELL_SIZE
start_block = Wall(start_x, start_y, CELL_SIZE, CELL_SIZE, GREEN)
all_sprite_list.add(start_block)

end_x, end_y = (GRID_SIZE-2)*CELL_SIZE, (GRID_SIZE-2)*CELL_SIZE
end_block = Wall(end_x, end_y, CELL_SIZE, CELL_SIZE, RED)
all_sprite_list.add(end_block)

player=Player(start_x, start_y)
player.walls=wall_list
all_sprite_list.add(player)

clock=pygame.time.Clock()
done=False
win=False
font=pygame.font.SysFont('Arial',24,True)
text_vin=font.render('Лабіринт пройдено!', True, WHITE)

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                player.change_x=-CELL_SIZE
                player.change_y=0
            elif event.key==pygame.K_RIGHT:
                player.change_x=CELL_SIZE
                player.change_y=0
            elif event.key==pygame.K_UP:
                player.change_y=-CELL_SIZE
                player.change_x=0
            elif event.key==pygame.K_DOWN:
                player.change_y=CELL_SIZE
                player.change_x=0
        elif event.type==pygame.KEYUP:
            player.change_x=0
            player.change_y=0

    screen.fill(PINK)

    if not win:
        all_sprite_list.update()
        all_sprite_list.draw(screen)

        if player.rect.colliderect(end_block.rect):
            win=True
    else:
        screen.blit(text_vin,(SCREEN_WIDTH//3,SCREEN_HEIGHT//2))

    pygame.display.flip()
    clock.tick(15)

pygame.quit()
