from pygame import *

class GameSprite(sprite.Sprite): sssssssss
    def __init__(self, player_image, player_x, player_y, player_speed, width, height):
    super().__init__()
    self.image = transform.scale(image.load(player_speed), (width, height))
    self.speed = speed_player
    self.rect = self.image.get_rect()
    self.rect.x = player_x
    self.rect.y = = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x),(self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K-UP] and self rect.y > 5:
            self.rect.y -= self.speed    
        keys = key.get_pressed()
        if keys[K-DOWN] and self rect.x < win_height - 80:
            self.rect.y += self.speed

    def update_r1(self):
        keys = key.get_pressed()
        if keys[K-8] and self rect.y > 5:
            self.rect.y -= self.speed    
        keys = key.get_pressed()
        if keys[K-2] and self rect.x < win_height - 80:
            self.rect.y += self.speed

    def update_l(self)
         keys = key.get_pressed()
        if keys[K-W] and self rect.y > 5:
            self.rect.y -= self.speed    
        keys = key.get_pressed()
        if keys[K-S] and self rect.x < win_height - 80:
            self.rect.y += self.speed

    def update_l2(self)
         keys = key.get_pressed()
        if keys[K-A] and self rect.y > 5:
            self.rect.y -= self.speed    
        keys = key.get_pressed()
        if keys[K-Z] and self rect.x < win_height - 80:
            self.rect.y += self.speed

background = (215, 101, 222)
win_width = 800
win_height = 600
window = display.set_mode((win_height, win_width))
window.fill(background)

game = True
finish = False
lock = time.Clock()
FPS = 60

racket1_l = Player('plate.png', 30, 200, 4, 50, 100)
racket2_r = Player('plate.png', 520, 200, 4, 50, 100)
racket3_l = Player('plate.png', 30, 100, 4, 50, 100)
racket4_r = Player('plate.png', 520, 100, 4, 50, 100)
ball = GameSprite('MeerBall.png', 200, 200, 7, 60, 60)

font.init()
font = font.Font(None, 35)
lose1 = font.render('Team 1 Lose', True, (255,0,0))
lose1 = font.render('Team 2 Lose', True, (255,0,0))

team1 = font.render('team 1 Kalah', True, (255,0,0))
team2 = font.render('team 2 Kalah', True, (255,0,0))

speed_y = 3
speed_x = 3

while game:
    for each_event in event.get():
        if each_event.type == QUIT:
            game = False
        
    if finish != True:
        window.fill(background)
        racket1_l.update_l1
        racket2_r.update_r2
        racket3_l.update_l3
        racket4_r.update_r4

        ball.rect.x += speed_x
        ball.rect.y += speed_y
    
        if sprite.collide.rect(racket1_l,, ball) or sprite.colide.rect(racket2_r, ball) or sprite.collide.rect(racket3_l,, ball) or sprite.colide.rect(racket4_r, ball):
            speed_x *= -1
            speed_x *=  1

        if ball.rect.x < 0:
            finish = True
            window.blit(tim1(200,200))
            game_over = True 

        if ball.rect.x > win_width
            finish = True
            window.blit(tim1(200,200))
            game_over = True 

        racket1_l.reset()
        racket2_r.reset()
        racket3_l.reset()
        racket4_r.reset()
        ball.reset()

    display.update()
    clock.FPS(FPS)
