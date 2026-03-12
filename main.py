#IMPORTS 
import pygame
import sys
from logger import log_event
from logger import log_state
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from AsteroidField import AsteroidField
from shot import Shot

#main funtion - programme entry point
def main():
    #print log for testing purposes
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")
    #initilaise the game and create a screen and time
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #initilize a player object and set up groups for updateable and drawable objects and asteroids 
    #adding the classes to the groups so they can be updatedn and drawn seperately
    #this helps with performance and organization of the code
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    AsteroidField()
   

    while True:
        #log for testing purposes
        log_state()

        #event loop - checks for events like quitting the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #update all updatable objects from the updatable group
        updatable.update(dt)
        player.cooldowntimer = player.cooldowntimer - dt
        #check for collisons between groups log and kill objects if they collide and 
        #Log events for testing purposes
        for object in asteroids:
            #check if the player collides with an asteroid each object is an instance of the group asteroids
            if object.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            #check if any shot collides with each asteroid. objects is an instance
            #of the group shots here object is an asteroid and objects in shots are shots
            for objects in shots:
                if objects.collides_with(object) :
                    log_event("asteroid_shot")
                    objects.kill()
                    object.asteroid_split()

        screen.fill("black")
        #loop over all drawable objects from the drawable group and draw them onto the screen
        for object in drawable:
            object.draw(screen)
        #update the display to show the new frame
        pygame.display.flip()

        #set delta time for next frame
        dt = clock.tick(60)/1000
       
#runs the main function if file ran directly
if __name__ == "__main__":
    main()
