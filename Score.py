import pygame
import sys


pygame.init()


#predefined values
HEIGHT = 950
WIDTH = 900
font = pygame.font.SysFont("", 50)
timer = pygame.time.Clock()
FPS = 60
score = 0



def draw_score(screen, score, powerup, lives,gameover,gamewon):
    score_text = font.render(f'Score: {score}', True,"white")
    screen.blit(score_text, (10,910))       #this gets the variable score from the parameters when it's called and displays the constant updating score on the screen in the bootom left corner

    if powerup:
        pygame.draw.circle(screen, "blue", (250,930),15)            #when a powerup is active it will display a blue circle in the bottom left on the screen to indicate that the powerup is active









def Check_colisions(score,player_x,player_y,level, power, power_count, eaten_ghosts):
    numH = ((HEIGHT - 50) // 33)        #this calculates the height of each individual pixel
    numW = (WIDTH // 30)                #this calculates the width of each individual pixel
    num3 = 15                       #this is a factor which is added to the center of the player
    centre_x = player_x +23
    centre_y = player_y + 24
    if 0 < player_x < 870:          #if the player is in the bounds bof the board between these values
        if level[centre_y // numH][centre_x // numW] == 1:
            level[centre_y // numH][centre_x // numW] = 0
            score += 10                     #if the player comes into contact with a small pellet it will remove the small pellet and add 10 to the score
        if level[centre_y // numH][centre_x // numW] == 2:
            level[centre_y // numH][centre_x // numW] = 0
            score += 50
            power = True
            power_count = 0
            eaten_ghosts = [False,False,False,False]            #if the player comes into contact with a power pellet it will remove the power pellet, add 50 to the score, set the powerup counter back to 0 and reset the eaten ghosts to say at this point no ghosts have been eaten

    return score, power, power_count, eaten_ghosts,level        #this returns all the variables needed