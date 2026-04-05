import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS,LINE_WIDTH,PLAYER_TURN_SPEED,PLAYER_SPEED,PLAYER_SHOOT_SPEED,SHOT_RADIUS,PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot


class Player(CircleShape):
    

    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation=0
        self.player_timer_cooldown=0
            

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    

    def draw(self,screen):
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)
    
    def rotate(self,dt):
        self.rotation = self.rotation+(PLAYER_TURN_SPEED*dt)
    
    def move(self,dt):
        unit_vector=pygame.Vector2(0,1)
        rotated_vector=unit_vector.rotate(self.rotation)
        rotated_move_vector=rotated_vector*PLAYER_SPEED*dt
        self.position= self.position + rotated_move_vector

    def shoot(self):
        bullet=Shot(self.position.x,self.position.y,SHOT_RADIUS)
        start_pos=pygame.Vector2(0,1)
        rotated_pos=start_pos.rotate(self.rotation)
        rotated_pos_scaled=rotated_pos*PLAYER_SHOOT_SPEED
        bullet.velocity = rotated_pos_scaled
    

        



    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        self.player_timer_cooldown -= dt
        if keys[pygame.K_SPACE] and self.player_timer_cooldown<=0:
            self.shoot()
            self.player_timer_cooldown=PLAYER_SHOOT_COOLDOWN_SECONDS


