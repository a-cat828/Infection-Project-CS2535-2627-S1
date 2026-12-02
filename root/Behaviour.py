from pygame.examples.headless_no_windows_needed import screen

import intups as I
import random
import Pygame_things as P
import time
import pygame
def run():
    global start_time
    start_time = time.strftime("%S")
    pygame.init()
    pygame.font.init()
    P.play()
    day()
def make_pop_dictionary():
    global population
    population = [
    ]
    for i in range(I.people):
        population.append({"person":int(I.people), "x position": 0, "y position": 0, "x speed": 0, "y speed": 0,"status":"", "immune":False},)

def make_immune():
    for i in range(int(int(I.pop_of_immunity)/100 * int(I.people))):
        population[i]["immune"] = True

# do not use, use Infection_checks() insted
def successfully_infected():
    if I.infectiousness >= random.randint(1,100) and population[combination[0]]["immune"] == True:
        population[combination[0]]["status"] = ""
    elif I.infectiousness >= random.randint(1,100) and population[combination[1]]["immune"] == True:
        population[combination[1]]["status"] = ""


def Infection_checks():
    global population, combination
    combinations = []

    for i in range(len(population)):
        for j in range(i + 1, len(population)):
            combinations.append([i, j])

    for combination in combinations:
        if population[combinations[i][0]]["status"] == "dead" or population[combinations[i][1]]["status"] == "dead"  or population[combinations[i][0]]["status"] == "recovered" or population[combinations[i][1]]["status"] == "recovered" :
            pass
        elif (population[combinations[i][0]]["status"] == "infected" or population[combinations[i][1]]["status"] == "infected") and ((abs(population[combinations[i][0]]["x posititon"] - population[combinations[i][1]]["x posititon"]) >= I.transmissibility) or (abs(population[combinations[i][0]]["y posititon"] - population[combinations[i][1]]["y posititon"]) >= I.transmissibility)):
            population[combinations[i][0]]["status"] = "infected"
            population[combinations[i][1]]["status"] = "infected"
            successfully_infected()
def death():
    for i in range(len(population)):
        if population[i]["status"] == "infected" and I.lethality <=random.randint(1,100):
            population[i]["status"] = "dead"

def recovery():
    for i in range(len(population)):
        if population[i]["status"] == "infected" and I.recoverability <=random.randint(1,100):
            population[i]["status"] = "recovered"

def day():
    day_num = 0

    day_start()
    if int(time.strftime("%S")) - int(start_time) == 5:
            day_end()
            day_num = day_num + 1
            screen.blit(pygame.font.SysFont(None, 36).render(f"day number = {day_num}", True, (225, 225, 225)),
                        (200, 200))


def day_end():
    Infection_checks()
    death()
    recovery()
def day_start():
    make_pop_dictionary()
    make_immune()
    randomly_selected_positions()
    make_pop_pygame()
    randomly_move()
    make_pop_pygame()
    Infection_checks()
    check_pop()
    the_text()
def make_pop_pygame():
    for i in range(len(population)):
        if population[i]["status"] == "":
            centre = (population[i]["x position"], population[i]["y position"])
            radius = 1
            fill_colour = (0, 150, 0)
            stroke_colour = (0, 150, 0)
            stroke_width = 1

            # Fill first, then draw the outline over the fill.
            pygame.draw.circle(pygame.display.set_mode((800, 600)), fill_colour, centre, radius, width=0)
            pygame.draw.circle(pygame.display.set_mode((800, 600)), stroke_colour, centre, radius, width=stroke_width)
        elif population[i]["status"] == "infected":
            centre = (population[i]["x position"], population[i]["Y position"])
            radius = 1
            fill_colour = (150, 0, 0)
            stroke_colour = (0, 0, 0)
            stroke_width = 1

            # Fill first, then draw the outline over the fill.
            pygame.draw.circle(pygame.display.set_mode((800, 600)), fill_colour, centre, radius, width=0)
            pygame.draw.circle(pygame.display.set_mode((800, 600)), stroke_colour, centre, radius, width=stroke_width)
        elif population[i]["status"] == "dead":
            centre = (population[i]["x position"], population[i]["Y position"])
            radius = 1
            fill_colour = (0, 0, 0)
            stroke_colour = (0, 0, 0)
            stroke_width = 1

            # Fill first, then draw the outline over the fill.
            pygame.draw.circle(pygame.display.set_mode((800, 600)), fill_colour, centre, radius, width=0)
            pygame.draw.circle(pygame.display.set_mode((800, 600)), stroke_colour, centre, radius, width=stroke_width)
        elif population[i]["status"] == "recovered":
            centre = (population[i]["x position"], population[i]["Y position"])
            radius = 1
            fill_colour = (255, 236, 64)
            stroke_colour = (225, 236, 64)
            stroke_width = 1

            # Fill first, then draw the outline over the fill.
            pygame.draw.circle(pygame.display.set_mode((800, 600)), fill_colour, centre, radius, width=0)
            pygame.draw.circle(pygame.display.set_mode((800, 600)), stroke_colour, centre, radius, width=stroke_width)
def randomly_selected_positions():
    for i in range(len(population)):
        population[i]["x posititon"] =random.randint(0,800)
        population[i]["y posititon"] = random.randint(0, 600)

def randomly_move():
    for i in range(len(population)):
        if population[i]["status"] == "dead":
            pass
        else:
            population[i]["x posititon"] = population[i]["x posititon"] + random.randint(-5,5)
            population[i]["y posititon"] =population[i]["y posititon"] + random.randint(-5, 5)
def check_pop():
    global num_infected, num_recovered, num_normal, num_dead
    num_infected =0
    num_dead = 0
    num_normal = 0
    num_recovered = 0
    for i in range(len(population)):
        if population[i]["status"] == "infected":
            num_infected = num_infected + 1
        elif population[i]["status"] == "dead":
            num_dead = num_dead + 1
        elif population[i]["status"] == "recovered":
            num_recovered = num_recovered + 1
        elif population[i]["status"] == "":
            num_normal = num_normal + 1
def the_text():
    screen.blit(pygame.font.SysFont(None, 36).render(f"infected = {num_infected}", True, (225,225,225)), (200,200))

    screen.blit(pygame.font.SysFont(None, 36).render(f"dead = {num_dead}", True, (225, 225, 225)), (200, 190))

    screen.blit(pygame.font.SysFont(None, 36).render(f"recovered = {num_recovered}", True, (225, 225, 225)), (200, 180))

    screen.blit(pygame.font.SysFont(None, 36).render(f"status = {num_normal}", True, (225, 225, 225)), (200, 170))
