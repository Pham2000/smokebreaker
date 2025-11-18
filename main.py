import pygame, sys, random
from button import Button
from pygame.locals import *

pygame.init()

WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smoke Breaker")

BG = pygame.image.load("assets/711.jpg")
BG = pygame.transform.smoothscale(BG, WIN.get_size())

overlay_image = pygame.image.load("assets/cigar.png").convert_alpha()
overlay_image = pygame.transform.scale(overlay_image, (100,100))
overlay_rect = overlay_image.get_rect()

# Set the position of the overlay image (e.g., center it)
overlay_rect.center = (500, 550)

class Particle():
    def __init__(self, startx, starty, col):
        self.x = startx
        self.y = random.randint(0, starty)
        self.col = col
        self.sx = startx
        self.sy = starty

    def move(self):
        if self.y < 0:
            self.x=self.sx
            self.y=self.sy

        else:
            self.y-=1

        self.x+=random.randint(-2, 2)

def get_font(size): # Returns Press-Start-2P in the desired size
    try:
        return pygame.font.Font("assets/smoke.ttf", size)
    except FileNotFoundError:
        print("Error: font.ttf file not found in 'assets' directory. Using default font.")
        return pygame.font.SysFont(None, size)

def play():
    WIN.blit(BG, (0,0))

    WIN.blit(overlay_image, overlay_rect)

    black = (0,0,0)
    grey = (128,128,128)

    particles = []
    for part in range(300):
        if part % 2 > 0: col = black
        else: col = grey
        particles.append( Particle(500, 500, col) )

    while True:
        PLAY_MOUSE_POS = pygame.mouse.get_pos()

        PLAY_BACK = Button(image=None, pos=(500, 700), 
                            text_input="BACK", font=get_font(75), base_color="White", hovering_color="Green")
        
        SMOKE = Button(image=None, pos=(700, 450), 
                            text_input="SMOKE", font=get_font(75), base_color="White", hovering_color="Green")
        
        for button in [PLAY_BACK, SMOKE]:
            button.changeColor(PLAY_MOUSE_POS)
            button.update(WIN)
            
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BACK.checkForInput(PLAY_MOUSE_POS):
                    main()
                if SMOKE.checkForInput(PLAY_MOUSE_POS):
                    for p in particles:
                        p.move()
                        pygame.draw.circle(WIN, p.col, (p.x, p.y), 2)

        pygame.display.update()
    
    
def main():
    run = True

    while run:
        WIN.blit(BG, (0,0))

        MENU_MOUSE_POS = pygame.mouse.get_pos()

        MENU_TEXT = get_font(100).render("SMOKE BREAK", True, "#b68f40")
        MENU_RECT = MENU_TEXT.get_rect(center=(500, 100))

        PLAY_BUTTON = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(500, 250), 
                            text_input="PLAY", font=get_font(75), base_color="#d7fcd4", hovering_color="White")
        
        WIN.blit(MENU_TEXT, MENU_RECT)

        for button in [PLAY_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(WIN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()

        pygame.display.update()

    pygame.quit()
 
if __name__ == "__main__":
    main()