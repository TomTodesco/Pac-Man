import pygame
import sys




pygame.init()

#predefined values
HEIGHT = 950
WIDTH = 900
font = pygame.font.SysFont("", 50)
timer = pygame.time.Clock()
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))




class Collisions():
    def __init__(self, *args):   #puts all the parameters into one list
        if len(args) > 3:           #checcks if the list of parameters is bigger than 3
            self.x_coord = args[0]
            self.y_coord = args[1]
            self.centre_x = self.x_coord + 22
            self.centre_y = self.y_coord + 21
            self.level = args[5]
            self.in_box = args[4]
            self.dead = args[3]
            self.direction = args[2]            #if the list of parameters is bigger than 3 it means the ghost check is being called so it will assign all the ghost variables

        else:
            self.player_x = args[1]
            self.player_y = args[2]
            self.centre_x = self.player_x + 23
            self.centre_y = self.player_y + 24
            self.direction_c = args[0]          #if the list off parameter is 3 or less it means the character check is being called and will assign all the character variables


    def check_positions_C(self, level):
        self.turns = [False, False, False, False]
        self.numH = ((HEIGHT - 50) // 33)  # Defines the height of a pixel
        self.numW = (WIDTH // 30)  # Defines the width of a pixel
        self.num3 = 15  # this is a small factor that determines the distance from the player the checks will be made at

        if self.centre_x // 30 < 29:
            if self.direction_c == 0:
                if level[self.centre_y // self.numH][(self.centre_x - self.num3) // self.numW] < 3:
                    self.turns[
                        1] = True                   # if there is no obsticle behind the player when they are facing right allow them to turn left
            if self.direction_c == 1:
                if level[self.centre_y // self.numH][(self.centre_x + self.num3) // self.numW] < 3:
                    self.turns[
                        0] = True                       # if there is no obsticle behind the player when they are facing left allow them to turn right
            if self.direction_c == 2:
                if level[(self.centre_y + self.num3) // self.numH][self.centre_x // self.numW] < 3:
                    self.turns[
                        3] = True                   # if there is no obsticle behind the player when they are facing up allow them to turn down
            if self.direction_c == 3:
                if level[(self.centre_y - self.num3) // self.numH][self.centre_x // self.numW] < 3:
                    self.turns[
                        2] = True  # if there is no obsticle behind the player when they are facing down allow them to turn up
            if self.direction_c == 2 or self.direction_c == 3:
                if 12 <= self.centre_x % self.numW <= 18:  # if the centre of the characters x coordinate divided by the width of a tile, if that remainder is between 12 and 18
                    if level[(self.centre_y + self.num3) // self.numH][self.centre_x // self.numW] < 3:
                        self.turns[3] = True
                    if level[(self.centre_y - self.num3) // self.numH][self.centre_x // self.numW] < 3:
                        self.turns[2] = True
                if 12 <= self.centre_y % self.numH <= 18:  # if the centre of the characters y coordinate divided by the height of a tile, if that remainder is between 12 and 18
                    if level[(self.centre_y) // self.numH][(self.centre_x - self.numW) // self.numW] < 3:
                        self.turns[1] = True
                    if level[(self.centre_y) // self.numH][(self.centre_x + self.numW) // self.numW] < 3:
                        self.turns[0] = True
            if self.direction_c == 0 or self.direction_c == 1:
                if 12 <= self.centre_x % self.numW <= 18:  # if the centre of the characters x coordinate divided by the width of a tile, if that remainder is between 12 and 18
                    if level[(self.centre_y + self.num3) // self.numH][self.centre_x // self.numW] < 3:
                        self.turns[3] = True
                    if level[(self.centre_y - self.num3) // self.numH][self.centre_x // self.numW] < 3:
                        self.turns[2] = True
                if 12 <= self.centre_y % self.numH <= 18:  # if the centre of the characters y coordinate divided by the height of a tile, if that remainder is between 12 and 18
                    if level[self.centre_y // self.numH][(self.centre_x - self.num3) // self.numW] < 3:
                        self.turns[1] = True
                    if level[self.centre_y // self.numH][(self.centre_x + self.num3) // self.numW] < 3:
                        self.turns[0] = True



        else:
            self.turns[
                0] = True  # if none of the requirements defined above are met allow the player to turn right and left
            self.turns[1] = True

        return self.turns

    def check_collisions(self):
        # 0 = right, 1 = left, 2 = up, 3 = down
        self.numH = ((HEIGHT - 50) // 33)       # Defines the height of a pixel
        self.numW = (WIDTH // 30)               # Defines the width of a pixel
        self.num3 = 20              # this is a small factor for the x coordinates that determines the distance left or right from the center that checks will be made at
        self.num4 = 10              # this is a small factor for the y coordinates that determines the distance up or down from the center that checks will be made at

        self.turns = [False,False,False,False]

        if 0 < self.centre_x // 30 < 29:
            if self.level[(self.centre_y - self.num4)// self.numH][self.centre_x // self.numW] == 9:        #this line of code gets the position of theghosts y coordinate - the factor and divides it by the height of the board and gets the x coordinate of the ghost and divides it by the width of the board to find the exact pixel above the ghost then checks it with the board to see what number corresponding to a piece on the board is around the ghost
                                                                                                            #in this case it is checking if the ghost gate is above the ghost
                self.turns[2] = True                                                    # if the ghost gate is above the ghost, the ghost is allowed to move up
            if self.level[self.centre_y // self.numH][(self.centre_x - self.num3)// self.numW] < 3 \
                or (self.level[self.centre_y // self.numH][(self.centre_x - self.num3)// self.numW] == 9 and (self.in_box or self.dead)):
                self.turns[1] = True
            if self.level[self.centre_y // self.numH][(self.centre_x + self.num3)// self.numW] < 3 \
                or (self.level[self.centre_y // self.numH][(self.centre_x + self.num3)// self.numW] == 9 and (self.in_box or self.dead)):
                self.turns[0] = True
            if self.level[(self.centre_y + self.num4) // self.numH][self.centre_x// self.numW] < 3 \
                or (self.level[(self.centre_y + self.num4) // self.numH][self.centre_x// self.numW] == 9 and (self.in_box or self.dead)):
                self.turns[3] = True
            if self.level[(self.centre_y - self.num4) // self.numH][self.centre_x// self.numW] < 3 \
                or (self.level[(self.centre_y - self.num4) // self.numH][self.centre_x// self.numW] == 9 and (self.in_box or self.dead)):
                self.turns[2] = True                # all the code above this comment and under the previous comment checks around the ghosts and if there is a small pellet or a big pellet the ghosts are allowed to pass through them
                                                        # and that it will only allow the ghosts to pass through the ghost gate if they are dead or in the box otherwise they can't pass thorugh it
            if self.direction == 2 or self.direction == 3:
                if 12 <= self.centre_x % self.numW <= 18:                   # checking to see if the x position is close to the centre of a square
                    if self.level[(self.centre_y + self.num4)// self.numH][self.centre_x// self.numW] < 3 \
                        or (self.level[(self.centre_y + self.num4)// self.numH][self.centre_x// self.numW] == 9 and (self.in_box or self.dead)):
                        self.turns[3] = True
                    if self.level[(self.centre_y - self.num4)// self.numH][self.centre_x// self.numW] < 3 \
                        or (self.level[(self.centre_y - self.num4)// self.numH][self.centre_x// self.numW] == 9 and (self.in_box or self.dead)):
                        self.turns[2] = True                #this is the same as previously explained where it allows the ghosts to pass through the pellets and only the ghost gate if certan requirements are met
                                                                #this is added again for when they are moving up or down to account for any scenario when they are moving up or down that wasn't accounted for in the previous code
                if 12 <= self.centre_y % self.numH <= 18:                   # checking to see if the y position is close to the centre of a square
                    if self.level[self.centre_y// self.numH][(self.centre_x - self.numW)// self.numW] < 3 \
                        or (self.level[self.centre_y// self.numH][(self.centre_x - self.numW)// self.numW] == 9 and (self.in_box or self.dead)):
                        self.turns[1] = True
                    if self.level[self.centre_y// self.numH][(self.centre_x + self.numW)// self.numW] < 3 \
                        or (self.level[self.centre_y// self.numH][(self.centre_x + self.numW)// self.numW] == 9 and (self.in_box or self.dead)):
                        self.turns[0] = True                      #this is split up because it checks the x coordinate and the y coordinate seperately
                                                                # this is the same as previously explained where it allows the ghosts to pass through the pellets and only the ghost gate if certan requirements are met
                                                                    # this is added again for when they are moving up or down to account for any scenario when they are moving up or down that wasn't accounted for in the previous code
                if self.direction == 0 or self.direction == 1:
                    if 12 <= self.centre_x % self.numW <= 18:                                                           # checking to see if the x position is close to the centre of a square
                        if self.level[(self.centre_y + self.num4) // self.numH][self.centre_x // self.numW] < 3 \
                                or (self.level[(self.centre_y + self.num4) // self.numH][self.centre_x // self.numW] == 9 and (self.in_box or self.dead)):
                            self.turns[3] = True
                        if self.level[(self.centre_y - self.num4) // self.numH][self.centre_x // self.numW] < 3 \
                                or (self.level[(self.centre_y - self.num4) // self.numH][self.centre_x // self.numW] == 9 and (self.in_box or self.dead)):
                            self.turns[2] = True

                    if 12 <= self.centre_y % self.numH <= 18:                                                               # checking to see if the x position is close to the centre of a square
                        if self.level[self.centre_y // self.numH][(self.centre_x - self.num3) // self.numW] < 3 \
                                or (self.level[self.centre_y // self.numH][(self.centre_x - self.num3) // self.numW] == 9 and (self.in_box or self.dead)):
                            self.turns[1] = True
                        if self.level[self.centre_y // self.numH][(self.centre_x + self.num3) // self.numW] < 3 \
                                or (self.level[self.centre_y // self.numH][(self.centre_x + self.num3) // self.numW] == 9 and (self.in_box or self.dead)):
                            self.turns[0] = True            # this is the same again to account for morre situations that could occur
                                                            #all this checking is just to make sure that each ghost can move through he board smoothly and won't get stuck on anything it shouldn't
        else:
            self.turns[0] = True
            self.turns[1] = True            # if nothing applies then the ghost is allowed to move right and left

        if 350 < self.x_coord < 550 and 370 < self.y_coord < 460:           # this is the dimensions of the box
            self.in_box = True                          # this allows the ghosts to know whether or not they are in the box which will allow them to be able to chose their target correctly 
        else:
            self.in_box = False

        return self.turns, self.in_box





class Pac_man(Collisions):
    def __init__(self,screen,counter,direction,p_x,p_y):
        super().__init__(direction,p_x,p_y)         #this is a child of the collisions class
        self.screen = screen
        self.player_images = []
        for i in range(1,4):
            self.player_images.append(pygame.transform.scale(pygame.image.load(f"{i}.png"),(45,45)))

        self.counter = counter
        self.player_speed = 2
        # R, L, U, D
        self.valid_turns = [False, False, False, False]


    def draw(self):
        # 0-right,1-left,2,up,3-down
        if self.direction_c == 0:                                                                             # these if statements check which direction the character should be facing and faces him that way
            self.screen.blit(self.player_images[self.counter//8], (self.player_x,self.player_y))
        elif self.direction_c == 1:
            self.screen.blit(pygame.transform.flip(self.player_images[self.counter//8],True,False), (self.player_x,self.player_y))
        elif self.direction_c == 2:
            self.screen.blit(pygame.transform.rotate(self.player_images[self.counter//8],90), (self.player_x,self.player_y))
        elif self.direction_c == 3:
            self.screen.blit(pygame.transform.rotate(self.player_images[self.counter//8],270), (self.player_x,self.player_y))             # this small section checks which direction the character is should be facing and pastes the character facing that way on the screen


    def move_player(self,turns,play_x,play_y):
        # r, l, u, d

        if self.direction_c == 0 and turns[0]:
            play_x += self.player_speed                                         # if the player is facing right and are allowed to turn right then change the characters x coordinate by the player_speed factore in the direction right
        elif self.direction_c == 1 and turns[1]:
            play_x -= self.player_speed                                         # if the player is facing left and are allowed to turn left then change the characters x coordinate by the player_speed factore in the direction left
        if self.direction_c == 2 and turns[2]:
            play_y -= self.player_speed                                         # if the player is facing up and are allowed to turn up then change the characters y coordinate by the player_speed factore in the direction up
        elif self.direction_c == 3 and turns[3]:
            play_y += self.player_speed                                         # if the player is facing down and are allowed to turn down then change the characters y coordinate by the player_speed factore in the direction down

        return play_x, play_y

    def lives_draw(self,lives):
        for i in range(lives):
            self.screen.blit(pygame.transform.scale(self.player_images[0], (45,45)), (700 + i * 40, 890))





def get_targets(blinky_x,blinky_y,inky_x,inky_y,pinky_x,pinky_y,clyde_x,clyde_y,player_x,player_y,powerup,blinky_dead,inky_dead,pinky_dead,clyde_dead,eaten_ghosts):
    if player_x < 450:
        runaway_x = 900
    else:
        runaway_x = 0

    if player_y < 450:
        runaway_y = 900
    else:                                          # the code above determines where the ghost will run to if they are running away from the character
        runaway_y = 0                               #for example if the character is on the left the ghost will run to the right and if the character is on the right the ghost will run to the left
    return_target = (380,400)                   # this is a preset variable for the ghosts to run to if nothing else applies

    if powerup:
        if not blinky_dead and not eaten_ghosts[0]:
            blinky_target = (runaway_x,runaway_y)               #if the powerup is active and nothing has happened to the ghost then it will run away
        elif not blinky_dead and eaten_ghosts[0]:               # if the powerup is active and the ghost has been eaten then they will want to return to the box
            if 350 < blinky_x < 550 and 340< blinky_y < 470:            #if the ghost is in the dimensions of the box then the target will be to get out of the box
                blinky_target = (420,100)
            else:
                blinky_target = (player_x,player_y)         #otherwise the ghosts target is to chase the player
        else:
            blinky_target = return_target                       #the rest of the code below is the same as the code above just for the other three ghosts
        if not inky_dead and not eaten_ghosts[1]:
            inky_target = (runaway_x,player_y)
        elif not inky_dead and eaten_ghosts[1]:
            if 350 < inky_x < 550 and 340< inky_y < 470:
                inky_target = (420,100)
            else:
                inky_target = (player_x,player_y)
        else:
            inky_target = return_target
        if not pinky_dead and not eaten_ghosts[2]:
            pinky_target = (player_x, runaway_y)
        elif not pinky_dead and eaten_ghosts[2]:
            if 350 < pinky_x < 550 and 340< pinky_y < 470:
                pinky_target = (420,100)
            else:
                pinky_target = (player_x,player_y)
        else:
            pinky_target = return_target
        if not clyde_dead and not eaten_ghosts[3]:
            clyde_target = (450,450)
        elif not clyde_dead and eaten_ghosts[3]:
            if 350 < clyde_x < 550 and 340< clyde_y < 470:
                clyde_target = (420,100)
            else:
                clyde_target = (player_x,player_y)
        else:
            clyde_target = return_target
    else:
        if not blinky_dead:
            if 350 < blinky_x < 550 and 340< blinky_y < 470:
                blinky_target = (420,100)
            else:
                blinky_target = (player_x,player_y)
        else:
            blinky_target = return_target
        if not inky_dead:
            if 350 < inky_x < 550 and 340 < inky_y < 470:
                inky_target = (420, 100)
            else:
                inky_target = (player_x, player_y)
        else:
            inky_target = return_target
        if not pinky_dead:
            if 350 < pinky_x < 550 and 340 < pinky_y < 470:
                pinky_target = (420, 100)
            else:
                pinky_target = (player_x, player_y)
        else:
            pinky_target = return_target
        if not clyde_dead:
            if 350 < clyde_x < 550 and 340 < clyde_y < 470:
                clyde_target = (420, 100)
            else:
                clyde_target = (player_x, player_y)
        else:
            clyde_target = return_target



    return [blinky_target, inky_target, pinky_target, clyde_target]





class Ghost(Collisions):
    def __init__(self,screen,ghost_x,ghost_y,direction,target,dead,box,id,img,powerup,eaten_ghost,scared_ghost,dead_ghost,level):
        super().__init__(ghost_x,ghost_y,direction,dead,box,level)                      #this is a child of the collisions class
        self.screen = screen
        self.scared_ghost = scared_ghost
        self.dead_ghost = dead_ghost
        self.target = target
        self.img = img
        self.eaten_ghost = eaten_ghost
        self.id = id
        self.powerup = powerup
        self.turns, self.in_box = self.check_collisions()
        self.rect = self.draw()


    def move(self, newx, newy):
        self.turns, self.in_box = self.check_collisions()           #this just calls the check_collisions function and puts the results into the variables self.turns and self.in_box
        self.x_coord = newx
        self.y_coord = newy                                 #this just updates both the coordinate variables



    def draw(self):

        if (not self.powerup and not self.dead) or (self.eaten_ghost[self.id] and self.powerup and not self.dead):
            screen.blit(self.img, (self.x_coord,self.y_coord))
        elif self.powerup and not self.dead and not self.eaten_ghost[self.id]:
            screen.blit(self.scared_ghost, (self.x_coord,self.y_coord))
        else:
            screen.blit(self.dead_ghost, (self.x_coord,self.y_coord))

        ghost_rect = pygame.rect.Rect((self.centre_x - 18,self.centre_y - 18), (36,36))

        return ghost_rect










class Ghost_movement(Ghost):
    def __init__(self,screen,ghost_x,ghost_y,direction,target,dead,speed, box,id,img,powerup,eaten_ghost,scared_ghost,dead_ghost,level):
        super().__init__(screen,ghost_x,ghost_y,direction,target,dead, box,id,img,powerup,eaten_ghost,scared_ghost,dead_ghost,level)                    #this class is a child of the ghost class
        self.speed = speed


    def move_clyde(self):
        # r,l,u,d
        # clyde is going to turn whenever advantageous for persuit

        if self.direction == 0:
            if self.target[0] > self.x_coord and self.turns[0]:
                self.x_coord += self.speed                                              # if clyde is going right and his target is further right than he is he will continue going right
            elif not self.turns[0]:                                                 #if clydes path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if clydes target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if clydes target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                   # if clydes target is to the left of him and can turn left
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed

                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
            elif self.turns[0]:
                if self.target[1] > self.y_coord and self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                if self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                else:
                    self.x_coord += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_coord and self.turns[3]:                         # if clyde is going left and the target is below him and he can turn down
                self.direction = 3
            elif self.target[0] < self.x_coord and self.turns[1]:
                self.x_coord -= self.speed                                              # if clyde is going left and his target is further left than he is he will continue going left
            elif not self.turns[1]:                                                 #if clydes path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if clydes target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if clydes target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] > self.x_coord and self.turns[0]:                   # if clydes target is to the left of him and can turn left
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[1]:
                if self.target[1] > self.y_coord and self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                if self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                else:
                    self.x_coord -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_coord and self.turns[1]:                         # if clyde is going up and the target is to the right of him and he can turn right
                self.direction = 1
                self.x_coord -= self.speed
            elif self.target[1] < self.y_coord and self.turns[2]:
                self.y_coord -= self.speed                                              # if clyde is going up and his target is higher up than he is he will continue going up
            elif not self.turns[2]:                                                 #if clydes path right is blocked
                if self.target[0] > self.x_coord and self.turns[0]:                  # if clydes target is below him and he can turn down
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                  # if clydes target is above him and he can turn up
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] > self.y_coord and self.turns[3]:                   # if clydes target is to the left of him and can turn left
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed                                  #if clyde isn't chasing the player this is his movment pattern
            elif self.turns[2]:
                if self.target[0] > self.x_coord and self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
                if self.target[0] < self.x_coord and self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                else:
                    self.y_coord -= self.speed                              # if nothing applies clyde will continue to move up
        elif self.direction == 3:
            if self.target[1] > self.y_coord and self.turns[3]:
                self.y_coord += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:                         # if clyde is going down and the target is to the right of him and he can turn right
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                         # if clyde is going up and the target is to the right of him and he can turn right
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
                if self.target[0] < self.x_coord and self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                else:
                    self.y_coord += self.speed                              # if nothing applies clyde will continue to move down
        if self.x_coord < -100:
            self.x_coord = 895
        elif self.x_coord > 900:
            self.x_coord = -45
        return self.x_coord, self.y_coord,self.direction

    def move_blinky(self):
        # r,l,u,d
        # blinky is going to turn whenever colliding with walls, otherwise continue straight

        if self.direction == 0:
            if self.target[0] > self.x_coord and self.turns[0]:
                self.x_coord += self.speed                                              # if blinky is going right and his target is further right than he is he will continue going right
            elif not self.turns[0]:                                                 #if blinkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if blinkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if blinkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                   # if blinkys target is to the left of him and can turn left
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
            elif self.turns[0]:
                self.x_coord += self.speed
        elif self.direction == 1:
            if self.target[0] < self.x_coord and self.turns[1]:
                self.x_coord -= self.speed                                              # if blinky is going left and his target is further left than he is he will continue going left
            elif not self.turns[1]:                                                 #if blinkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if blinkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if blinkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] > self.x_coord and self.turns[0]:                   # if blinkys target is to the left of him and can turn left
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[1]:
                self.x_coord -= self.speed
        elif self.direction == 2:
            if self.target[1] < self.y_coord and self.turns[2]:
                self.y_coord -= self.speed                                              # if blinky is going up and his target is higher up than he is he will continue going up
            elif not self.turns[2]:                                                 #if blinkys path right is blocked
                if self.target[0] > self.x_coord and self.turns[0]:                  # if blinkys target is below him and he can turn down
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                  # if blinkys target is above him and he can turn up
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] > self.y_coord and self.turns[3]:                   # if blinkys target is to the left of him and can turn left
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed                                  #if blinky isn't chasing the player this is his movment pattern
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
            elif self.turns[2]:
                self.y_coord -= self.speed                              # if nothing applies blinky will continue to move up
        elif self.direction == 3:
            if self.target[1] > self.y_coord and self.turns[3]:
                self.y_coord += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:                         # if blinky is going down and the target is to the right of him and he can turn right
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                         # if blinky is going up and the target is to the right of him and he can turn right
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
            elif self.turns[3]:
                self.y_coord += self.speed                              # if nothing applies blinky will continue to move down
        if self.x_coord < -100:
            self.x_coord = 895
        elif self.x_coord > 900:
            self.x_coord = -45
        return self.x_coord, self.y_coord,self.direction

    def move_inky(self):
        # r,l,u,d
        # inky turns up or down to pursue, but left and right only on collision

        if self.direction == 0:
            if self.target[0] > self.x_coord and self.turns[0]:
                self.x_coord += self.speed                                              # if inky is going right and his target is further right than he is he will continue going right
            elif not self.turns[0]:                                                 #if inkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if inkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if inkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                   # if inkys target is to the left of him and can turn left
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
            elif self.turns[0]:
                if self.target[1] > self.y_coord and self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                if self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                else:
                    self.x_coord += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_coord and self.turns[3]:                         # if inky is going left and the target is below him and he can turn down
                self.direction = 3
            elif self.target[0] < self.x_coord and self.turns[1]:
                self.x_coord -= self.speed                                              # if inky is going left and his target is further left than he is he will continue going left
            elif not self.turns[1]:                                                 #if inkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if inkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if inkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] > self.x_coord and self.turns[0]:                   # if inkys target is to the left of him and can turn left
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[1]:
                if self.target[1] > self.y_coord and self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                if self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                else:
                    self.x_coord -= self.speed
        elif self.direction == 2:
            if self.target[1] < self.y_coord and self.turns[2]:
                self.y_coord -= self.speed                                              # if inky is going up and his target is higher up than he is he will continue going up
            elif not self.turns[2]:                                                 #if inkys path right is blocked
                if self.target[0] > self.x_coord and self.turns[0]:                  # if inkys target is below him and he can turn down
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                  # if inkys target is above him and he can turn up
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] > self.y_coord and self.turns[3]:                   # if inkys target is to the left of him and can turn left
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed                                  #if inky isn't chasing the player this is his movment pattern
            elif self.turns[2]:
                self.y_coord -= self.speed                              # if nothing applies inky will continue to move up
        elif self.direction == 3:
            if self.target[1] > self.y_coord and self.turns[3]:
                self.y_coord += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:                         # if inky is going down and the target is to the right of him and he can turn right
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                         # if inky is going up and the target is to the right of him and he can turn right
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[3]:
                self.y_coord += self.speed                              # if nothing applies inky will continue to move down
        if self.x_coord < -100:
            self.x_coord = 895
        elif self.x_coord > 900:
            self.x_coord = -45
        return self.x_coord, self.y_coord,self.direction

    def move_pinky(self):
        # r,l,u,d
        # pinky is going to turn left or right whenever advantageous, but only up or down on collision

        if self.direction == 0:
            if self.target[0] > self.x_coord and self.turns[0]:
                self.x_coord += self.speed                                              # if pinky is going right and his target is further right than he is he will continue going right
            elif not self.turns[0]:                                                 #if pinkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if pinkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if pinkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                   # if pinkys target is to the left of him and can turn left
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
            elif self.turns[0]:
                self.x_coord += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_coord and self.turns[3]:                         # if pinky is going left and the target is below him and he can turn down
                self.direction = 3
            elif self.target[0] < self.x_coord and self.turns[1]:
                self.x_coord -= self.speed                                              # if pinky is going left and his target is further left than he is he will continue going left
            elif not self.turns[1]:                                                 #if pinkys path right is blocked
                if self.target[1] > self.y_coord and self.turns[3]:                  # if pinkys target is below him and he can turn down
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:                  # if pinkys target is above him and he can turn up
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.target[0] > self.x_coord and self.turns[0]:                   # if pinkys target is to the left of him and can turn left
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[1]:
                self.x_coord -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_coord and self.turns[1]:                         # if pinky is going up and the target is to the right of him and he can turn right
                self.direction = 1
                self.x_coord -= self.speed
            elif self.target[1] < self.y_coord and self.turns[2]:
                self.y_coord -= self.speed                                              # if pinky is going up and his target is higher up than he is he will continue going up
            elif not self.turns[2]:                                                 #if pinkys path right is blocked
                if self.target[0] > self.x_coord and self.turns[0]:                  # if pinkys target is below him and he can turn down
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                  # if pinkys target is above him and he can turn up
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] > self.y_coord and self.turns[3]:                   # if pinkys target is to the left of him and can turn left
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_coord += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed                                  #if pinky isn't chasing the player this is his movment pattern
            elif self.turns[2]:
                if self.target[0] > self.x_coord and self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
                if self.target[0] < self.x_coord and self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                else:
                    self.y_coord -= self.speed                              # if nothing applies pinky will continue to move up
        elif self.direction == 3:
            if self.target[1] > self.y_coord and self.turns[3]:
                self.y_coord += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:                         # if pinky is going down and the target is to the right of him and he can turn right
                    self.direction = 0
                    self.x_coord += self.speed
                elif self.target[0] < self.x_coord and self.turns[1]:                         # if pinky is going up and the target is to the right of him and he can turn right
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.target[1] < self.y_coord and self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_coord -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_coord and self.turns[0]:
                    self.direction = 0
                    self.x_coord += self.speed
                if self.target[0] < self.x_coord and self.turns[1]:
                    self.direction = 1
                    self.x_coord -= self.speed
                else:
                    self.y_coord += self.speed                              # if nothing applies pinky will continue to move down
        if self.x_coord < -100:
            self.x_coord = 895
        elif self.x_coord > 900:
            self.x_coord = -45
        return self.x_coord, self.y_coord,self.direction











