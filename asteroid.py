from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
            super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen, "white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt

    def asteroid_split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            #create a vector for the new asteroids by rotating the original 
            #velocity vector by a random angle in both directions
            asteroid1_velocity = self.velocity.rotate(random_angle)
            asteroid2_velocity = self.velocity.rotate(-random_angle)
            #make the new asteroids smaller than the original by reducing their radius
            asteroid_new_radius = self.radius - ASTEROID_MIN_RADIUS
            #create two new asteroids at the same position as the original with 
            #the new radius and velocities
            asteroid1 = Asteroid(self.position.x, self.position.y, asteroid_new_radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, asteroid_new_radius)
            #scale up the velocity of the new asteroids to make them move faster than the original
            asteroid1.velocity = asteroid1_velocity*1.2
            asteroid2.velocity = asteroid2_velocity*1.2
