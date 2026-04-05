import pygame
from logger import log_state,log_event
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot
import sys

def main(): 
    pygame.init()
    screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    Shot.containers=(shots,updatable,drawable)
    Asteroid.containers=(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable)
    Player.containers=(updatable,drawable)
    a=(updatable,drawable)
    asteroid_field=AsteroidField()

    clock=pygame.time.Clock()
    dt=0

    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    a=Player(x,y)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return
        updatable.update(dt)
        screen.fill("black")  
        for draw_obj in drawable:
            draw_obj.draw(screen)
        for asteroid_obj in asteroids:
            if CircleShape.collides_with(asteroid_obj,a)==True:
                log_event("player_hit")
                print("Game over")
                sys.exit()
        for shot_ins in shots:
            for asteroid_ins in asteroids:
                if CircleShape.collides_with(shot_ins,asteroid_ins)==True:
                    shot_ins.kill()
                    asteroid_ins.split()
                    log_event("asteroid_shot")
            
        pygame.display.flip()
        print("after flip")
        dt=(clock.tick(60)/1000)
        print(dt)


if __name__ == "__main__":
    main()
