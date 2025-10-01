"""
Constant pressure demo

1- Input
- Imports
- Window
    - width:
    - height:
    - name: Système de filtration à pression constante
- Colors:
    - black (drawing of the tube)
    - gray (concentrated water)
- Parameters in formula for remaining volume according to time

2- Process
- Function to draw the container
- Function that displays current pressure (constant)
- Function that determines the height of the water rectangle according to time
- Function that determines the energy used according to time
- Function that determines the water filtered according to time

3- Output
- for-loop that outputs the dimensions of the water rectangle according to time
- display the water filtered and energy used every 3 seconds
- erase the rectangle by updating the screen with the background
All that is in the for-loop

"""

# imports
import math
import pygame
import sys

# INPUT

# initialize
pygame.init()

# window
# screen
WIDTH, HEIGHT = 808, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
# name
name = "Système d'osmose inverse à pression variée"
pygame.display.set_caption(name)

# colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
LIGHT_GRAY = (192, 192, 192)
DARK_GRAY = (150, 150, 150)

# font
font = pygame.font.SysFont("arial", 24)

# PROCESS

# render text


def write(pressure, volume_filtered, energy, time):

    def render_text(text, x, y, font_color):
        label = font.render(text, True, font_color)
        screen.blit(label, (x, y))

    # font color
    font_color = WHITE

    # render
    render_text(name, 100, 30, font_color)
    render_text("Analyse:", 50, 100, font_color)
    render_text(f"Pression = {pressure:.2f}Pa", 50, 200, font_color)
    render_text(f"Volume filtré = {volume_filtered:.2f}L", 50, 250, font_color)
    render_text(f"Énergie utilisée = {energy:.2f}J", 50, 300, font_color)
    render_text(f"Durée = {time:.2f}s", 50, 350, font_color)

    analysis_rect = pygame.Rect(40, 80, 280, 320)
    pygame.draw.rect(screen, LIGHT_GRAY, analysis_rect, 4)

    pygame.display.update()

# draw setup

def draw(height, concentration, initial_concentration):

    thickness = 5

    # draw container
    x, y = 450, 100
    rect_width = 200
    rect_height = 400
    container = pygame.Rect(x, y, rect_width, rect_height)
    pygame.draw.rect(screen, WHITE, container, thickness)

    # draw vertical line (piston)
    start_pos_vertical = (x + rect_width/2, 20)
    end_pos_vertical = (x + rect_width/2, y + rect_height - height)
    pygame.draw.line(screen, WHITE, start_pos_vertical, end_pos_vertical, thickness)

    # draw horizontal line (piston)
    start_pos_vertical = (x, y + rect_height - height)
    end_pos_vertical = (x + rect_width, y + rect_height - height)
    pygame.draw.line(screen, WHITE, start_pos_vertical, end_pos_vertical, thickness)

    # draw liquid
    # shade = 1000//int(concentration)
    shade = int(200 * initial_concentration / concentration)
    liquid_color = (shade, shade, shade)
    x_liquid, y_liquid = x + thickness, y + rect_height - height + thickness
    liquid_width = rect_width - 2 * thickness
    liquid_height = height - 2 * thickness
    liquid = pygame.Rect(x_liquid, y_liquid, liquid_width, liquid_height)
    pygame.draw.rect(screen, liquid_color, liquid)

    pygame.display.flip()

# draw liquid falling


def draw_liquid_fall():
    pygame.draw.line(screen, WHITE, (500, 510), (500, 580))
    pygame.draw.line(screen, WHITE, (550, 510), (550, 580))
    pygame.draw.line(screen, WHITE, (600, 510), (600, 580))
    pygame.display.flip()

# main loop

if __name__ == '__main__':

    # initialize
    pygame.init()

    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # constants
            GRAVITY = 9.81
            WATER_DENSITY = 1000

            # parameters
            constant_rate = 0.0266667
            initial_concentration = 30
            transversal_area = 0.125
            initial_height = 1
            initial_volume = transversal_area * initial_height
            osmotic_constant = 45000
            resistance_constant_k = 10000000
            resistance_constant_a = 30000000
            pump_efficiency = 0.7

            # accumulated parameters
            height = initial_height
            concentration = initial_concentration
            time = 0
            time2 = 0
            volume = initial_volume
            volume_filtered = 0
            volume_filtered_liters = 0
            energy = 0

            # loop parameters
            MIN_VOLUME = 0.2 * initial_volume
            INCREMENT = 0.01
            INCREMENT_IN_MILLISECONDS = int(INCREMENT * 1000)
            output_height = 400
            height_magnifier = int(output_height / initial_height)

            # starting pressure
            resistance = resistance_constant_k + resistance_constant_a * math.log(initial_concentration)
            piston_pressure = constant_rate * resistance

            # render starting position
            write(piston_pressure, volume_filtered, energy, time)
            draw(output_height, concentration, initial_concentration)

            if event.type == pygame.MOUSEBUTTONDOWN:

                while volume >= MIN_VOLUME:

                    # reset

                    screen.fill(BLACK)

                    # calculations

                    concentration = initial_concentration * initial_height / height
                    density = concentration + WATER_DENSITY
                    osmotic_pressure = osmotic_constant * concentration
                    resistance = resistance_constant_k + resistance_constant_a * math.log(concentration)
                    piston_pressure = constant_rate * resistance - density * GRAVITY * height + osmotic_pressure
                    pressure = piston_pressure + density * GRAVITY * height
                    rate = ((pressure - osmotic_pressure) / resistance) * transversal_area
                    volume_change = rate * INCREMENT
                    volume -= volume_change
                    volume_filtered += volume_change
                    height = volume / transversal_area
                    energy += piston_pressure * volume_change / pump_efficiency
                    time += INCREMENT
                    time2 += INCREMENT

                    if time2 >= 2:
                        print(time, pressure)
                        time2 = 0

                    if rate <= 0:
                        break

                    # graphing
                    volume_filtered_liters = volume_filtered * 1000
                    output_height = int(height * height_magnifier)
                    write(piston_pressure, volume_filtered_liters, energy, time * 20)
                    draw(output_height, concentration, initial_concentration)
                    #draw_liquid_fall()
                    pygame.time.delay(INCREMENT_IN_MILLISECONDS)
                screen.fill(BLACK)
                write(piston_pressure, volume_filtered_liters, energy, time * 20)
                draw(output_height, concentration, initial_concentration)

                # waiting logic
                waiting = True
                while waiting:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            pygame.quit()
                            sys.exit()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            screen.fill(BLACK)
                            waiting = False