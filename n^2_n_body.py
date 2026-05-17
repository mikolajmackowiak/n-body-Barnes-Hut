import pygame
import sys
import random
class Body:
    def __init__(self,x,y,mass):
        self.pos=pygame.Vector2(x, y)
        self.vel = pygame.Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
        self.acc=pygame.Vector2(0,0)
        self.mass=mass
        pass
    def update(self):
        self.vel+=self.acc
        self.pos+=self.vel
        self.acc = pygame.Vector2(0, 0)
def compute_gravity(body_a, body_b):
    G = 0.5 # scaled from 6.67430*10**(-11)
    diff = body_b.pos - body_a.pos
    distance = diff.length()
    
    if distance < 5: # softening
        return pygame.Vector2(0, 0)
    
     #F = G * m1 * m2 / r^2 * r_dir
    force_magnitude = (G * body_a.mass * body_b.mass) / (distance ** 2)
    force_vector = diff.normalize() * force_magnitude
    return force_vector
    
# initialize
pygame.init()

# display
WIDTH, HEIGHT = 1600, 1200
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Symulacja N-Body")

# colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# Initialize balls
n=30
balls=[]
for i in range(n):
    balls.append(Body(random.randrange(0,WIDTH),random.randrange(0,HEIGHT),random.randrange(10,50)))



clock = pygame.time.Clock()

# Pętla główna
while True:
    # event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # calc force acting on ith body
    for i in range(n):
        total_force = pygame.Vector2(0, 0)
        for j in range(n):
            if i != j: # skip itself
                total_force += compute_gravity(balls[i], balls[j])
        balls[i].acc=total_force/balls[i].mass
    #update balls
    for b in balls:
        b.update()



    

    # 3. drawing
    screen.fill(BLACK) # screen 
    for i in range(n):
        pygame.draw.circle(screen, WHITE, (int(balls[i].pos[0]), int(balls[i].pos[1])), int(balls[i].mass**0.5))
    
    pygame.display.flip() 
    clock.tick(60)