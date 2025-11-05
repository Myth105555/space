import math
import random
import pygame
SCREEN_HEIGHT=500
SCREEN_WIDTH=500
PLAYER_START_X=370
PLAYER_START_Y=380
ENEMY_START_Y_MIN=50
ENEMY_START_Y_MAX=150
ENEMY_SPEED_Y=4
ENEMY_SPEED_X=40
BULLET_SPEED_Y=10
COLLISION_DISTANCE=15
pygame.init()
screen=pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH))
background=pygame.image.load("background png")
pygame.display.set_caption("space vader")
icon=pygame.image.load("ufo png")
pygame.display.set_icon(icon)
player=pygame.image.load("player png")
playerx=[]
playery=[]
playerx_change=PLAYER_START_X
playery_change=PLAYER_START_Y
player_change=0
enemyimg=[]
enemy=[]
enemyx=[]
enemyy=[]
enemyx_change=[]
enemyy_change=[]
num_of_enemy=10
for i in range(num_of_enemy):
    enemyimg.append[pygame.image.load("enemy png")]
    enemyx.append(random.randint(0,SCREEN_WIDTH - 64))
    enemyx_change.append(random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX))
    enemyx_change.append(ENEMY_SPEED_X)
    enemyy_change.append(ENEMY_SPEED_Y)
bulletimg=pygame.image.load("bullet png")
bulletx=0
bullety=PLAYER_START_Y
bulletx_change=0
bullety_change=0
bullety_change=BULLET_SPEED_Y
bullet_state="ready"
score_value=0
font=pygame.font.Font("freesnabold.ttf",33)
textx=10
texty=10
over_font=pygame.font.Font("freesanbold.ttf",64)
def show_score(x,y):
    score=font.render("Score :" + str(score_value), True,(255,255,255))
    screen.blit(x,y)
def game_over_text():
    over_text=over_font.render("game over",True,(255,255,255))
    screen.blit(over_text(200,250))
def player(x,y):
    screen.blit(enemyimg,(x,y))
def enemy(x,y,i):
    screen.blit(enemyimg[i],x,y)
def fire_bullet():
    global bullet_state
    bullet_state="fire"
    screen.blit(bulletimg( x + 16,y+18))
def iscollision( enemyx ,enemyy,bulletx,bullety):
    distance=math.sqrt((enemyx-bulletx)**2+(enemyy-bullety)**2)
    return distance<COLLISION_DISTANCE
running=True
while running:
    screen.fill(0,0,0)
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_LEFT:
                    if event.key==pygame.K_RIGHT:
                        playerx_change=5
                        if event.key==pygame.KEY and event.key in[pygame.K_LEFT,pygame.K_RIGHT]:
                            bulletx=playerx
                            fire_bullet=(bulletx,bullety)
    if event.type==pygame.KEYUP and event.key in[pygame.K_LEFT,pygame.K_RIGHT]:
        playerx_change=0
    playerx+=playerx_change
    playerx=max(0,min(playerx,SCREEN_WIDTH - 64))
    for i in range(num_of_enemy):
        enemyy=[i]>340
        for i in range (num_of_enemy):
            enemy=[i]=2000
            game_over_text()
            break
        enemyx[i]+=enemyx_change[i]
        if enemyx[i]<=0 or enemyx[1]>=SCREEN_HEIGHT-64:
            enemyx_change[i]*=-1
            enemyy[i]=enemyy_change[i]
        if iscollision(enemyx,enemyy,bulletx,bullety):
            bullety=PLAYER_START_Y
            bullet_state="ready"
            score_value+=1
            enemyx[i]=random.randint(0,SCREEN_HEIGHT-64)
            enemyy[i]=random.randint(ENEMY_START_Y_MIN,
        ENEMY_START_Y_MAX)
            enemy(enemyx[i],enemyy[i],i)
        if bullety<=0:
            bullety=PLAYER_START_Y
            bullet_state="ready"
        elif bullet_state=="fire":
            fire_bullet(bulletx,bullety)
            bullety=bullety_change
        player(playerx,playery)
        show_score(textx,texty)
        pygame.display.update()


            
        
        

                    
                    


