import pygame
import circleshape
import constants 

# Base class for game objects
class Player(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.x = x
        self.y = y
        self.timer_count = 0
        
    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, 'white', self.triangle(), 2)
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * constants.PLAYER_SPEED * dt

    
    def shoot(self):
       bullet = Shot(self.position[0], self.position[1], constants.SHOT_RADIUS)
       forward = pygame.Vector2(0, 1).rotate(self.rotation)
       velocity = forward * constants.PLAYER_SHOOT_SPEED
       bullet.velocity = velocity 
            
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
        if keys[pygame.K_SPACE]:
            self.timer_count -= dt
            if self.timer_count < 0:
                self.timer_count = constants.LAYER_SHOOT_COOLDOWN
                self.shoot()

# Base class for asteroid objects
class Shot(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, constants.SHOT_RADIUS)
        self.x = x
        self.y = y
        self.radius = constants.SHOT_RADIUS
    
    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt 

        