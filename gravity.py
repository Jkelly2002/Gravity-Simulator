import object
import time as t
import pygame
import random
import variables
import math

pygame.init()

time = 0
FPS = 180
WIDTH, HEIGHT = 1500, 1000

pygame.display.set_caption("Moving Circle")
running = True
clock = pygame.time.Clock()
centerx = 400
centery = 400
middle = [450, 450]
screen = pygame.display.set_mode((WIDTH, HEIGHT))
variables.screen = screen
zoom = 20000
Trails = True

if __name__ == "__main__":

    x = random.randint(9, 800 * 3)
    y = random.randint(0, 800 * 3)
    sun = object.object(
        "sun", 600, 600, 0, 6, 9000000, 900000 / 100, color=(100, 100, 20), center=True
    )
    g_menu = pygame.Surface((100, 50))
    g_menu.fill((50, 50, 50))
    # earth = object.object("earth",100,300,5,20,20, 2)

    bodies = [sun]
    for i in range(1):
        x = random.randint(0, 1600)
        y = random.randint(0, 1600)

        mass = random.randint(1, 40000000)
        mass = 500
        obj = object.object(
            "earth", 600, 3000000, 4000, 0, mass * 10, 5, color=(20, 20, 250)
        )
        bodies.append(obj)
        obj = object.object(
            "Moon", 800, 3000000, 4000, 0, mass, 1, color=(20, 20, 250)
        )
        bodies.append(obj)
        obj = object.object(
            "Mars", -900000, 600, 800, -9000, mass * 11, 5, color=(200, 20, 100)
        )
        bodies.append(obj)
        obj = object.object(
            "venus", 600000, 600, 200, -9000, mass * 1, 1, color=(200, 200, 100)
        )
        bodies.append(obj)
        
        bodies.append(obj)
        for i in range(5):
            x = random.randint(-80000 * 3, 80000 * 3)
            y = random.randint(-80000 * 3, 80000 * 3)
            dx = random.randint(-16000, 16000)
            dy = random.randint(-16000, 16000)
            mass = random.randint(1, 4000000)
            obj = object.object(
                "moon", x, y, dx, dx, mass, mass / 100000, color=(200, 200, 200)
            )
            bodies.append(obj)

    while True:
        font = pygame.font.SysFont("Arial", 36)
        textz = "Zoom (z/x): " + str(int(10000 / zoom) / 10000) + "x"
        textt = "Time (q/w): " + str(int(100 / variables.time) / 100) + "x"
        textz_surface = font.render(textz, True, (255, 255, 255))
        textt_surface = font.render(textt, True, (255, 255, 255))
        textz_rect = textz_surface.get_rect()
        textt_rect = textt_surface.get_rect()
        textz_rect.center = (
            -600 + screen.get_width() // 2,
            -400 + screen.get_height() // 2,
        )
        textt_rect.center = (
            -600 + screen.get_width() // 2,
            -400 + 50 + screen.get_height() // 2,
        )
        screen.blit(textz_surface, textz_rect)
        screen.blit(textt_surface, textt_rect)
        pygame.display.flip()
        rand = random.randint(0, 250)
        randr = random.randint(0, 250)
        randd = random.randint(0, 250)
        screen.fill((0, 0, 0))
        ms_since_last_frame = clock.tick(60)  # Returns milliseconds, also limits FPS
        delta_time_seconds = ms_since_last_frame / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    print("Spacebar pressed!")
                    middle[0] = middle[0] + 15 / zoom
                elif event.key == pygame.K_LEFT:
                    middle[0] = middle[0] - 15 / zoom
                elif event.key == pygame.K_UP:
                    middle[1] = middle[1] - 15 / zoom
                elif event.key == pygame.K_DOWN:
                    middle[1] = middle[1] + 15 / zoom
                elif event.key == pygame.K_z:
                    if not (zoom >= 1):
                        zoom = zoom + 1
                    else:
                        zoom = zoom * 2
                elif event.key == pygame.K_x:
                    if not (zoom >= 1):
                        zoom = zoom - 1
                    else:
                        zoom = zoom / 2
                elif event.key == pygame.K_w:
                    variables.time = variables.time * 2
                elif event.key == pygame.K_q:
                    variables.time = variables.time / 2
                elif event.key == pygame.K_t:
                    if Trails:
                        Trails = False
                    else:
                        Trails = True
                        # print("hi")

        centerx = sun.x
        centery = sun.y

        for i in bodies:
            i.get_vectors(bodies)
            i.vector(delta_time_seconds * 1)
            i.velocity(delta_time_seconds * 1)
            bodies = i.collision(bodies)
            i.render(centerx, centery, zoom, middle)
            if Trails:
                i.drawPath(centerx, centery, zoom, middle)
        # pygame.draw.circle(screen, sun.color, (int(sun.x), int(sun.y)), sun.size)
        # pygame.draw.circle(screen, earth.color, (int(earth.x), int(earth.y)), earth.size)

        pygame.display.flip()
        clock.tick(FPS)
