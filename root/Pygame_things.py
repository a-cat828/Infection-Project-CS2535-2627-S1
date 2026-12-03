import pygame
import Behaviour as B
import time
def play():
    print("playing")
    pygame.init()
    pygame.font.init()
    start_time = time.strftime("%S")
    def run_sim():
        print("runing")




    pygame.init()
    pygame.font.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("My Project")
    clock = pygame.time.Clock()
    running = True

    while running:
        # Handle the window's events each frame.
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # Clear the old frame, then draw the new one.
        screen.fill((30, 30, 40))
        run_sim()
        pygame.display.flip()
        clock.tick(60)  # Limit the loop to 60 frames per second.


    pygame.quit()
