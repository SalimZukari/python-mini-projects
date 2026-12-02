import pygame
import random
import math

pygame.init()

width, height = 600, 800
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Circle Fireworks")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

outer_circle_radius = 280
outer_circle_center = (width // 2, height // 2)

class Particle:
    def __init__(self, x, y, color, vel_x, vel_y, lifetime):
        self.x = x
        self.y = y
        self.color = color
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.lifetime = lifetime
        self.radius = 2
    
    def update(self):
        # Update position and apply slight gravity
        self.vel_y += 0.02
        self.x += self.vel_x
        self.y += self.vel_y
        self.lifetime -= 1

        dx = self.x - outer_circle_center[0]
        dy = self.y - outer_circle_center[1]
        dist = math.hypot(dx, dy)

        if dist + self.radius > outer_circle_radius:
            nx, ny = dx / dist, dy / dist
            dot = self.vel_x * nx + self.vel_y * ny
            self.vel_x -= 2 * dot * nx
            self.vel_y -= 2 * dot * ny

            # Dampen the bounce a bit
            self.vel_x *= 0.8
            self.vel_y *= 0.8

            # Push back inside
            self.x = outer_circle_center[0] + nx * (outer_circle_radius - self.radius)
            self.y = outer_circle_center[1] + ny * (outer_circle_radius - self.radius)
    
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)

class Firework:
    def __init__(self, x, y, launch_color):
        self.x = x
        self.y = y
        self.launch_color = launch_color
        self.exploded = False
        self.particles = []

        # Random direction and speed
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(3, 6)
        self.vel_x = speed * math.cos(angle)
        self.vel_y = speed * math.sin(angle)

        # Random lifetime before auto explosion (in frames)
        self.timer = random.randint(120, 300)  # 2–5 seconds at 60 FPS
    
    def update(self):
        if not self.exploded:
            # Move the firework
            self.x += self.vel_x
            self.y += self.vel_y
            self.timer -= 1

            # Check collision with border
            dx = self.x - outer_circle_center[0]
            dy = self.y - outer_circle_center[1]
            dist = math.hypot(dx, dy)

            if dist + 3 >= outer_circle_radius:
                # Bounce instead of exploding
                nx, ny = dx / dist, dy / dist
                dot = self.vel_x * nx + self.vel_y * ny
                self.vel_x -= 2 * dot * nx
                self.vel_y -= 2 * dot * ny

                # Dampen bounce slightly for realism
                self.vel_x *= 0.9
                self.vel_y *= 0.9

                # Push back inside
                self.x = outer_circle_center[0] + nx * (outer_circle_radius - 3)

            # Now only explode when timer runs out
            if self.timer <= 0:
                self.explode()

        else:
            # Update all particles
            for p in self.particles:
                p.update()
            self.particles = [p for p in self.particles if p.lifetime > 0]
    
    def explode(self):
        self.exploded = True
        num_particles = 300
        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 5)
            vel_x = speed * math.cos(angle)
            vel_y = speed * math.sin(angle)
            color = (random.randint(100,255), random.randint(100,255), random.randint(100,255))
            lifetime = random.randint(80, 150)
            self.particles.append(Particle(self.x, self.y, color, vel_x, vel_y, lifetime))
    
    def draw(self, surface):
        if not self.exploded:
            pygame.draw.circle(surface, self.launch_color, (int(self.x), int(self.y)), 4)
        else:
            for p in self.particles:
                p.draw(surface)

fireworks = []
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Start firework at circle center
            new_firework = Firework(
                outer_circle_center[0],
                outer_circle_center[1],
                (255, 0, 0)
            )
            fireworks.append(new_firework)
    
    for fw in fireworks:
        fw.update()

    # Remove finished fireworks
    fireworks = [fw for fw in fireworks if fw.particles or not fw.exploded]

    screen.fill(BLACK)
    pygame.draw.circle(screen, WHITE, outer_circle_center, outer_circle_radius, 2)

    for fw in fireworks:
        fw.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
