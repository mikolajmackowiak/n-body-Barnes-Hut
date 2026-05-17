import pygame
import sys
import random
import setups
class Cell:
    def __init__(self,boundary):
        #boundary = pygame.Rect(x, y, width, height)
        self.boundary=boundary
        self.com=pygame.Vector2(0,0)
        self.mass=0.0
        self.leftup = None
        self.rightup = None
        self.rightdown = None
        self.leftdown = None
        self.particle = None 
        self.divided = False
        pass
    def draw_debug(self,screen):
        if self.mass > 0:
            pygame.draw.rect(screen, (0, 100, 0), self.boundary, 1)
            if self.divided:
                self.leftup.draw_debug(screen)
                self.rightup.draw_debug(screen)
                self.leftdown.draw_debug(screen)
                self.rightdown.draw_debug(screen)
    def subdivide(self):
        x, y, w, h = self.boundary.x, self.boundary.y, self.boundary.w, self.boundary.h
        hw, hh = w / 2, h / 2
    # division into 4 equal parts
        self.leftup = Cell(pygame.Rect(x, y, hw, hh))           #
        self.rightup = Cell(pygame.Rect(x + hw, y, hw, hh))     
        self.leftdown = Cell(pygame.Rect(x, y + hh, hw, hh))    
        self.rightdown = Cell(pygame.Rect(x + hw, y + hh, hw, hh)) 
        self.divided = True
    def insert(self,particle):
        if not self.boundary.collidepoint(particle.pos.x,particle.pos.y):
            return False
        if self.particle is None and not self.divided:
            self.particle=particle
            self.recalc_com(particle)
            return True
        #in case both particles are in the same place, changes complexity
        if not self.divided and self.particle is not None:
        # nudge the particle
            if self.particle.pos == particle.pos:
                particle.pos.x += random.uniform(-0.01, 0.01)
                particle.pos.y += random.uniform(-0.01, 0.01)
        if not self.divided:
            self.subdivide()
            old_p=self.particle
            self.particle = None
            self._insert_into_children(old_p)
        self._insert_into_children(particle)
        self.recalc_com(particle)
    def _insert_into_children(self,p):
        if self.leftup.insert(p): return
        if self.rightdown.insert(p): return
        if self.rightup.insert(p): return
        if self.leftdown.insert(p): return
    def recalc_com(self,particle):
        self.com=(self.com*self.mass+particle.pos*particle.mass)/(self.mass+particle.mass)
        self.mass=self.mass+particle.mass
    def get_force(self, particle, alpha, G=0.5):
        # empty cell doesn't have mass
        if self.mass == 0 or (self.particle is particle):
            return pygame.Vector2(0, 0)

        diff = self.com - particle.pos
        dist = diff.length()
        if dist == 0: return pygame.Vector2(0, 0)

        # if s / d < alpha
        # s - cell width, d - distance from the center of mass
        s = self.boundary.width
        
        if (not self.divided) or (s / dist < alpha):
            # treat cell as a single particle
            force_mag = (G * self.mass * particle.mass) / (dist**2 + 0*25) # +25 softening
            return diff.normalize() * force_mag
        else:
            # cell is too close -> go deeper
            return (self.leftup.get_force(particle, alpha) +
                    self.rightup.get_force(particle, alpha) +
                    self.leftdown.get_force(particle, alpha) +
                    self.rightdown.get_force(particle, alpha))
    #collisions with walls
def check_walls(ball, width, height):
    # right/left
    if ball.pos.x < 0:
        ball.pos.x = 0
        ball.vel.x *= -0.8 
    elif ball.pos.x > width:
        ball.pos.x = width
        ball.vel.x *= -0.8

    # up/down
    if ball.pos.y < 0:
        ball.pos.y = 0
        ball.vel.y *= -0.8
    elif ball.pos.y > height:
        ball.pos.y = height
        ball.vel.y *= -0.8

# Inicjalizacja
pygame.init()

# Ustawienia okna
WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT),pygame.FULLSCREEN)
pygame.display.set_caption("Symulacja N-Body")
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

#initialize balls
n=750
balls=[]
setups.randomballs(balls,n,WIDTH,HEIGHT)
#set_lagrange_triangle(balls,WIDTH,HEIGHT)
#set_figure_eight(balls,WIDTH,HEIGHT)
n=len(balls)
alpha=1 #precision parameter
clock = pygame.time.Clock()
while True:
    print(clock.get_fps())
    # events handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    tree=Cell(pygame.Rect(0,0,WIDTH,HEIGHT))
    for ball in balls:
        tree.insert(ball)
    for ball in balls:
        force=tree.get_force(ball,alpha)
        ball.acc=force/ball.mass
    #tail mechanics
    s = pygame.Surface((WIDTH, HEIGHT))
    s.set_alpha(10) # opacity
    s.fill((0,0,0))
    screen.blit(s, (0,0))
    tree.draw_debug(screen)
    
    for ball in balls:
        ball.update()
        check_walls(ball,WIDTH,HEIGHT)

        pygame.draw.circle(screen, WHITE, (int(ball.pos.x), int(ball.pos.y)), int(ball.mass)//10)

    
    pygame.display.flip()
    clock.tick(60)
    
