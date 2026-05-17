import random

import pygame


class Particle:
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

def randomballs(balls,n,WIDTH,HEIGHT):
    for i in range(n):
        balls.append(Particle(random.randrange(0,WIDTH),random.randrange(0,HEIGHT),random.randrange(10,50)))
def set_lagrange_triangle(balls, width, height):
    balls.clear()
    center = pygame.Vector2(width / 2, height / 2)
    R = 150        # Promień orbity
    mass = 1000    # Masa każdego ciała
    G = 0.5        # Stała grawitacji zgodna z Twoim get_force
    
    # Prędkość orbitalna dla trójkąta równobocznego
    v_mag = (G * mass / (3**0.5 * R))**0.5
    
    # Pozycje wierzchołków
    p1 = center + pygame.Vector2(0, -R)
    p2 = center + pygame.Vector2(-R * (3**0.5) / 2, R / 2)
    p3 = center + pygame.Vector2(R * (3**0.5) / 2, R / 2)
    
    # Tworzenie obiektów Particle
    b1 = Particle(p1.x, p1.y, mass)
    b2 = Particle(p2.x, p2.y, mass)
    b3 = Particle(p3.x, p3.y, mass)
    
    # Prędkości prostopadłe do promienia
    b1.vel = pygame.Vector2(v_mag, 0)
    b2.vel = pygame.Vector2(-v_mag * 0.5, -v_mag * (3**0.5) / 2)
    b3.vel = pygame.Vector2(-v_mag * 0.5, v_mag * (3**0.5) / 2)
    
    balls.extend([b1, b2, b3])
def set_figure_eight(balls, width, height):
    balls.clear()
    center = pygame.Vector2(width / 2, height / 2)
    scale = 200    # Skalowanie odległości na ekranie
    mass = 1000    # Masa ciał
    
    # Stałe dla ósemki (znormalizowane dla G=1, m=1)
    # Musimy je przeskalować do Twoich parametrów
    p1_raw = pygame.Vector2(0.97000436, -0.24308753)
    v3_raw = pygame.Vector2(-0.93240737, -0.86473146)
    
    # Przeliczenie prędkości (uproszczone dla Twojego G=0.5)
    v_scale = (0.5 * mass / scale)**0.5 * 15 # Współczynnik dopasowania skali
    
    b3 = Particle(center.x, center.y, mass)
    b3.vel = v3_raw * v_scale
    
    b1 = Particle(center.x + p1_raw.x * scale, center.y + p1_raw.y * scale, mass)
    b1.vel = -b3.vel / 2
    
    b2 = Particle(center.x - p1_raw.x * scale, center.y - p1_raw.y * scale, mass)
    b2.vel = -b3.vel / 2
    
    balls.extend([b1, b2, b3])