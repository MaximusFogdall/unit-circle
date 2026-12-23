import math
import sys
import time
import pygame

theta = 45

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()

pygame.display.set_caption("Unit Circle")

gameTime = time.time()
timeOfLastShape = time.time()
screen.fill("#000000")


def scaleUp(number):
    number *= 100
    number += 300

    return number


while True:

    cos = (math.cos(math.radians(theta)))
    sin = (math.sin(math.radians(theta))) * -1
    sec = 1 / cos

    try:
        csc = 1 / sin
    except:
        pass

    originX = 0
    originY = 0

    gameTime = time.time()
    clock.tick(60)

    keys = pygame.key.get_pressed()

    if (timeOfLastShape + 0.01) < gameTime:

        if not keys[pygame.K_SPACE]:
            theta += 1

        if theta > 360:
            theta = theta % 360
        timeOfLastShape = time.time()
        screen.fill("#000000")

    font = pygame.font.SysFont('Arial', 15)

    text_surface = font.render("Theta: " + str(theta), True, (255, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 20)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Cos: " + str(round(cos, 4)), True, (0, 255, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 40)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Sin: " + str(round(-sin, 4)), True, (255, 0, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 60)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Tan: " + str(round(-sin/cos, 4)), True, (0, 0, 255))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 80)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Sec: " + str(round(1/cos, 4)), True, (255, 255, 0))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 100)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Csc: " + str(round(1/-sin, 4)), True, (255, 0, 0))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 120)
    screen.blit(text_surface, text_rect)

    text_surface = font.render("Cot: " + str(round(cos/-sin, 4)), True, (0, 255, 0))
    text_rect = text_surface.get_rect()
    text_rect.center = (60, 140)
    screen.blit(text_surface, text_rect)

    cos = scaleUp(cos)
    sin = scaleUp(sin)
    sec = scaleUp(sec)
    csc = scaleUp(csc)
    originX = scaleUp(originX)
    originY = scaleUp(originY)

    radius = math.sqrt(((originX - cos) * (originX - cos)) + ((originY - sin) * (originY - sin)))

    #pygame.draw.circle(screen, (10, 10, 10), (originX, originY), radius)

    pygame.draw.lines(screen, (10, 10, 10), True, [(300, -300), (300, 600)], width=1)
    pygame.draw.lines(screen, (10, 10, 10), True, [(-300, 300), (600, 300)], width=1)

    pygame.draw.lines(screen, (255, 255, 255), True, [(originX, originY), (cos, sin)], width=1)
    # tan

    pygame.draw.lines(screen, (0, 255, 255), True, [(cos, sin), (originX, sin)], width=1)
    # cos

    pygame.draw.lines(screen, (255, 0, 255), True, [(cos, sin), (cos, originY)], width=1)
    # sin

    pygame.draw.lines(screen, (255, 255, 0), True, [(originX, originY), (sec, originY)], width=1)
    pygame.draw.lines(screen, (0, 0, 255), True, [(sec, originY), (cos, sin)], width=1)
    pygame.draw.lines(screen, (255, 0, 0), True, [(originX, originY), (originX, csc)], width=1)
    pygame.draw.lines(screen, (0, 255, 0), True, [(cos, sin), (originX, csc)], width=1)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    pygame.display.update()
