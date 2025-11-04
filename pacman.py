import pygame
import sys
import sqlite3
from Boards import Boards
import math
import Characters
import copy
import Score

pygame.init()  # initialises pygame

# predefined values#
HEIGHT = 950
WIDTH = 900
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
font = pygame.font.SysFont("", 50)
timer = pygame.time.Clock()
level = Boards
level1 = copy.deepcopy(Boards)
PI = math.pi



# Database
conn = sqlite3.connect("Account.db")            #this creates a database called Account
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS Account (
username VARCHAR(20) PRIMARY KEY,
password VARCHAR(20),
 prev_score VARCHAR(20),
 top_score VARCHAR(20)
 )""")                      #this creates a table called Account which the values username, password, prev_score, top_score with username being the primary key

# leaderboard table

c.execute("""CREATE TABLE IF NOT EXISTS LeaderBoard (
username VARCHAR(20),
score VARCHAR(20),
FOREIGN KEY (username) REFERENCES Account(username)
 )""")
                                    # this creates a table called leaderboard with the values username and score with the username from the Account table being a foreign key






class Button():         #this is my button class for when I want to create a button
    def __init__(self, image, x_pos, y_pos, text):  # gets the image type, the x and y coordinates and the text
        self.image = image
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.image_pos = self.image.get_rect(center=(self.x_pos, self.y_pos))  # places the image in the right position
        self.text_enter = text
        self.text = font.render(self.text_enter, True, "white")
        self.text_pos = self.text.get_rect(center=(self.x_pos, self.y_pos))  # places the text in the same position over the image

    def button_place(self):
        screen.blit(self.image, self.image_pos)  # places the image on the screen in the position inputed
        screen.blit(self.text, self.text_pos)  # places the text on the screen in the position inputed

    def input_login(self, position):
        if position[0] in range(self.image_pos.left, self.image_pos.right) and position[1] in range(self.image_pos.top,
                                                                                                    self.image_pos.bottom):  # checks if the position coordinates are in the range of the button from the most left position of the button to the most right and the most top and most bottom position
            return True

    def input_register(self, position2):
        if position2[0] in range(self.image_pos.left, self.image_pos.right) and position2[1] in range(
                self.image_pos.top, self.image_pos.bottom):
            return True

    def input_quit(self, position3):
        if position3[0] in range(self.image_pos.left, self.image_pos.right) and position3[1] in range(
                self.image_pos.top, self.image_pos.bottom):
            return True





class Image():  # gets an image and places it onto the screen
    def __init__(self, image, x_pos, y_pos):        #getss the image and the x and y coordinates
        self.image = image
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.image_pos = self.image.get_rect(center=(self.x_pos, self.y_pos))

    def image_place(self):
        screen.blit(self.image, self.image_pos)


class Entry_box():
    def __init__(self, image, x_pos, y_pos):  # takes the parameters for the image and coordinates
        self.image = image
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.image_pos = self.image.get_rect(center=(self.x_pos, self.y_pos))

    def entrybox_place(self):  # places the image onto the screen
        screen.blit(self.image, self.image_pos)

    def entrybox_pos_user(self,
                          position):  # takes the position of the user and checks it with the position of the image if it is in the range of the image it outputs true
        if position[0] in range(self.image_pos.left, self.image_pos.right) and position[1] in range(self.image_pos.top,
                                                                                                    self.image_pos.bottom):
            return True

    def entrybox_pos_pass(self, position2):  #this is the same as the entrybox_pos_user function just for the password entry box instead
        if position2[0] in range(self.image_pos.left, self.image_pos.right) and position2[1] in range(
                self.image_pos.top, self.image_pos.bottom):
            return True


def error_message(width, height):       # this is a function that when called will display the written eror message below on screen
    error_message = font.render("Username or Password is incorrect", True, "red")
    screen.blit(error_message, (width, height))


def start_screen():  # this is the first screen when loading the game

    screen.fill("black")

    while True:
        timer.tick(FPS)

        button_str = "tom pygame button2.png"
        button_surface = pygame.image.load(button_str)
        button_surface = pygame.transform.scale(button_surface, (300, 75))      #this stores the location of the button image into a variable and scales it down to size
        button_login = Button(button_surface, 450, 300, "Login")
        button_login.button_place()         #this calls the button class and inputs the button_surface variable into it

        button_register = Button(button_surface, 450, 400, "Register")
        button_register.button_place()

        button_quit = Button(button_surface, 450, 600, "Quit")
        button_quit.button_place()

        button_leaderboard = Button(button_surface,450,500,"LeaderBoard")
        button_leaderboard.button_place()                   # all of this is the same as the button_login just for different buttons

        image_str = "tom pygame logo.png"
        image_surface = pygame.image.load(image_str)
        image_surface = pygame.transform.scale(image_surface, (500, 250))       #this stores the location of the image  and scales it down t size

        image_logo = Image(image_surface, 450, 100)     #this calls the image class and inputs the image_surface variable

        image_logo.image_place()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()          #this is the event handling so if the user clicks the x at the top right of the screen it will close the program
            pygame.display.flip()  # This refreshes the screen updating it
            if event.type == pygame.MOUSEBUTTONDOWN:  # checks whether the mouse button has been clicked
                if button_login.input_login(
                        pygame.mouse.get_pos()):  # it the login button is clicked it calls the login function
                    login()
                if button_register.input_register(
                        pygame.mouse.get_pos()):  # if the register button is clicked it calls the register function
                    register(0)

                if button_quit.input_quit(pygame.mouse.get_pos()):  # if the quit button is clicked it quits the game
                    pygame.quit()
                    sys.exit()
                if button_leaderboard.input_login(pygame.mouse.get_pos()):
                    leaderboard()

            pygame.display.update()


def login():  # this is the login screen
    screen.fill("black")

    username_surface = font.render("Username", True, ("blue"))  # defines and places the username word on screen
    screen.blit(username_surface, (350, 150))
    password_surface = font.render("Password", True, "blue")  # defines and places the password word on screen
    screen.blit(password_surface, (350, 350))

    entrybox_str = "tom pygame entrybox3.png"  # sets th image location to a variable
    entrybox_surface_user = pygame.image.load(entrybox_str)
    entrybox_surface_user = pygame.transform.scale(entrybox_surface_user,
                                                   (300, 75))  # loads and scales the image to size
    entrybox_surface_pass = pygame.image.load(entrybox_str)
    entrybox_surface_pass = pygame.transform.scale(entrybox_surface_pass, (300, 75))

    username_entrybox = Entry_box(entrybox_surface_user, 440, 250)
    username_entrybox.entrybox_place()
    password_entrybox = Entry_box(entrybox_surface_pass, 440, 450)  # calls the entrybox class and creates an entrybox
    password_entrybox.entrybox_place()
    user_text = ""
    user_text2 = ""             # these two set a default variable for the user texts

    active1 = False
    active2 = False         #this sets two active variables to false
    user_text_surface = font.render(user_text, True, "white")
    user_text2_surface = font.render(user_text2, True, "white")         #this formats the user texts so it takes care of what the writing will look like when the user types it

    button_str = "tom pygame button2.png"
    button_surface = pygame.image.load(button_str)
    button_surface = pygame.transform.scale(button_surface, (150, 75))

    button_login = Button(button_surface, 530, 550, "Login")
    button_login.button_place()
    button_back = Button(button_surface, 360, 550, "Back")
    button_back.button_place()

    while True:
        timer.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            pygame.display.flip()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if username_entrybox.entrybox_pos_user(
                        pygame.mouse.get_pos()):  # if the username entry box is clicked active1 becomes true
                    active1 = True              # each active determines which entrybox is active so that the user can't accidentally type in both at the same time
                else:
                    active1 = False
                if password_entrybox.entrybox_pos_pass(
                        pygame.mouse.get_pos()):  # if the password entrybox is clicked active2 becomes true
                    active2 = True
                else:
                    active2 = False

                if button_back.input_login(
                        pygame.mouse.get_pos()):  # if the back button is clicked it calls the start screen function
                    start_screen()

            if event.type == pygame.KEYDOWN:
                if active1:  # if active1 is true then you can type in the username entrybox
                    if event.key == pygame.K_BACKSPACE:  # if the backspace key is pressed then it will go back one space and remove a character
                        user_text = user_text[:-1]
                        user_text_surface.fill("black")
                        screen.blit(user_text_surface, (310, 237))

                    else:
                        user_text += event.unicode  # this types and places whatever character you type on screen in the entrybox
                        if len(user_text) > 8:          #this means that the username can't be more than 8 characters long
                            active1 = False
                            user_text = user_text[:-1]
                            user_text_surface.fill("black")
                            screen.blit(user_text_surface, (310, 237))

                elif active2:  # if active2 is true then you can type in the password entrybox
                    if event.key == pygame.K_BACKSPACE:
                        user_text2 = user_text2[:-1]
                        user_text2_surface.fill("black")
                        screen.blit(user_text2_surface, (310, 437))
                    else:
                        user_text2 += event.unicode
                        if len(user_text2) > 8:         #this just means the password can't be ore than 8 characters long
                            user_text2 = user_text2[:-1]
                            user_text2_surface.fill("black")
                            screen.blit(user_text2_surface, (310, 437))
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_login.input_login(pygame.mouse.get_pos()):

                    check1 = c.execute("""SELECT username
                                   FROM Account
                                   """)
                    check1 = c.fetchall()           #this accesses the Account table and gets all the usernames from it
                    flag = False

                    for i in check1:
                        if user_text in i:
                            flag = True
                            break
                        else:
                            pass                # this check if the username the user entered is in the table if it is flag will become true

                    if flag == True:
                        c.execute("""SELECT password
                                    FROM Account
                                    WHERE username = (?)""", (user_text,))
                        check2 = c.fetchone()                   #if the username is correct then it will the select the password associated with that username

                        if user_text2 in check2:
                            flag2 = True
                        else:
                            flag2 = False       #this checks if the password the user entered matches the password associated with the username if it is flag2 will become true

                        if flag2 == True:
                            level = copy.deepcopy(Boards)           #this creates a copy of the board so that the original isn't being changed
                            game(user_text,level,0)         #if both the username and password match then it will call the game function and input the required parameters
                        else:
                            error_message(250, 650)         #if the username or password doesn't match then it will call the error message function and display the correct error message

                    else:
                        error_message(250, 650)

        user_text_surface = font.render(user_text, True, "white")  # this finalises and places any text on screen
        screen.blit(user_text_surface, (310, 237))
        user_text2_surface = font.render(user_text2, True, "white")
        screen.blit(user_text2_surface, (310, 437))

        pygame.display.update()


def register(check):  # this is the register page (this is the same as the login page)
    screen.fill("black")

    if check == 1:
        user_message = font.render("Username Required", True, "red")
        screen.blit(user_message, (250, 650))
    elif check == 2:
        pass_message = font.render("Password Required", True, "red")
        screen.blit(pass_message, (250, 650))
    elif check == 3:
        check_message = font.render("User already exists", True, "red")
        screen.blit(check_message, (250, 650))
    else:
        pass  # This is a check system that will see if when the user is entering a username and password that isn't taken already and that they have entered the correct conditions
        # it will output an appropriate message

    username_surface = font.render("Username", True, "blue")  # Creates a label called "Username"
    screen.blit(username_surface, (350, 150))  # Displays the username label on the screen
    password_surface = font.render("Password", True, "blue")  # Creates a label called "Password"
    screen.blit(password_surface, (350, 350))  # Displays the password label on the screen

    entrybox_str = "tom pygame entrybox3.png"  # Takes the image from "tom pygame entrybox3.png" and places it in the variable "entrybox_str"
    entrybox_surface_user = pygame.image.load(entrybox_str)  # Loads the image
    entrybox_surface_user = pygame.transform.scale(entrybox_surface_user,
                                                   (300, 75))  # Changes the images size and makes it to scale
    entrybox_surface_pass = pygame.image.load(entrybox_str)
    entrybox_surface_pass = pygame.transform.scale(entrybox_surface_pass, (300, 75))

    username_entrybox = Entry_box(entrybox_surface_user, 440,250)  # Calls the entry_box class the uses the parameters to define what the image is and the position of the image using x and y coordinates
    username_entrybox.entrybox_place()
    password_entrybox = Entry_box(entrybox_surface_pass, 440, 450)
    password_entrybox.entrybox_place()
    user_text = ""
    user_text2 = ""     #this sets a default value to the user texts

    active1 = False  # active is used to check which entry box is in use they are both set to false which means none are in use
    active2 = False
    user_text_surface = font.render(user_text, True,
                                    "white")  # This displays the text the user will type into the entry boxes
    user_text2_surface = font.render(user_text2, True, "white")

    button_str = "tom pygame button2.png"  # This takes image from "tom pygame button2.png" and places it in the variable "button_str"
    button_surface = pygame.image.load(button_str)
    button_surface = pygame.transform.scale(button_surface, (150, 75))

    button_login = Button(button_surface, 530, 550, "Register")  # Calls the button class
    button_login.button_place()
    button_back = Button(button_surface, 360, 550, "Back")
    button_back.button_place()

    while True:
        timer.tick(FPS)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:  # This means if the X in the top right hand side is clicked it will end the program
                pygame.quit()
                sys.exit()
            pygame.display.flip()
            if event.type == pygame.MOUSEBUTTONDOWN:  # If the mouse button is pressed
                if username_entrybox.entrybox_pos_user(
                        pygame.mouse.get_pos()):  # and the position of the mouse is in the dimensions of the entrybox
                    active1 = True  # active1 is set to True so that means the first entry box is in use
                else:
                    active1 = False
                if password_entrybox.entrybox_pos_pass(pygame.mouse.get_pos()):
                    active2 = True  # active2 is set to True so that means that the second entry box is in use
                else:
                    active2 = False

            if event.type == pygame.KEYDOWN:  # If a key is pressed on the keyboard
                if active1:  # if the first entry box is in use
                    if event.key == pygame.K_BACKSPACE:  # if the button pressed is the backspace
                        user_text = user_text[:-1]  # move back on space and fill it black
                        user_text_surface.fill("black")
                        screen.blit(user_text_surface, (310, 237))  # display the user text inside the entry box

                    else:
                        user_text += event.unicode  # each key the user presses is saved into user_text constantly
                        if len(user_text) > 8:  # if the length of the username is longer than 8 characters
                            active1 = False  # deactivate the entry box so the user can't keep typing
                            user_text = user_text[
                                        :-1]  # this fixes a bug where the user could keep entering a character even after the entrybox was deactivated
                            user_text_surface.fill(
                                "black")  # it just deletes the next character they enter to make sure the length doesn't exceed 8 characters
                            screen.blit(user_text_surface, (310, 237))

                elif active2:
                    if event.key == pygame.K_BACKSPACE:
                        user_text2 = user_text2[:-1]
                        user_text2_surface.fill("black")
                        screen.blit(user_text2_surface, (310, 437))
                    else:
                        user_text2 += event.unicode
                        if len(user_text2) > 8:
                            user_text2 = user_text2[:-1]
                            user_text2_surface.fill("black")
                            screen.blit(user_text2_surface, (310, 437))
            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_login.input_login(pygame.mouse.get_pos()):

                    if user_text == "":  # if the user doesn't enter a username a message will be displayed prompting them to do so
                        register(1)

                    else:
                        if user_text2 == "":  # if the user doesn't enter a password a message will be displayed prompting them to do so
                            register(2)

                        else:
                            check = c.execute("""SELECT username                    
                                                FROM Account
                                                 """)  # this selects all usernames from the database and puts them into the variable check
                            check = c.fetchall()
                            flag = True

                            for i in check:  # loops through all the usernames stored in chck and if the username that was entered matches any username already stored in the account it sets flag to False
                                if user_text in i:
                                    flag = False
                                    break
                                else:
                                    pass

                            if flag == True:
                                c.execute("""INSERT INTO Account VALUES (?, ?,0,"0") """, (user_text,user_text2))  # if there is no username that matches an already existing username then it will insert the values into the database
                                conn.commit()
                                start_screen()  # Callse the start_screen function
                            else:
                                register(
                                    3)  # if the username entered matches an already existing username then it will produce this message instead

                if button_back.input_login(pygame.mouse.get_pos()):
                    start_screen()

        user_text_surface = font.render(user_text, True, "white")
        screen.blit(user_text_surface, (310, 237))
        user_text2_surface = font.render(user_text2, True, "white")
        screen.blit(user_text2_surface, (310, 437))

        pygame.display.update()

def leaderboard():
    screen.fill("black")

    button_str = "tom pygame button2.png"
    button_surface = pygame.image.load(button_str)
    button_surface = pygame.transform.scale(button_surface, (150, 75))          #this stroes the loaction of the button image in a variable and scales it down to size

    button_back = Button(button_surface, 150, 700, "Back")
    button_back.button_place()                  #this call the button class and inputs the button_surface variable into the parameter

    c.execute("""
    SELECT *
    FROM LeaderBoard""")

    data = c.fetchall()             #this fetches all the data from the leaderboard table and stores it into the variable data

    leaderboard_text = font.render("LeaderBoard", True,"red")
    screen.blit(leaderboard_text,(150,100))         #this creates a text called LeaderBoard and displays it on the screen

    rank_text = font.render("Rank",True,"red")
    screen.blit(rank_text,(150,150))                #this creates a text called Rank and displays it on the screen

    rank1_txt = font.render("1", True,"red")
    rank2_txt = font.render("2", True,"red")
    rank3_txt = font.render("3", True,"red")
    rank4_txt = font.render("4", True,"red")
    rank5_txt = font.render("5", True,"red")            #this creates 5 texts with the numbers 1 to 5 and displays them on the screen

    screen.blit(rank1_txt,(200,200))
    screen.blit(rank2_txt, (200, 250))
    screen.blit(rank3_txt, (200, 300))
    screen.blit(rank4_txt, (200, 350))
    screen.blit(rank5_txt, (200, 400))




    while True:
        timer.tick(FPS)         #this is to make sure the fps of the game doesn't exceed a certain limit

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            pygame.display.flip()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_back.input_login(pygame.mouse.get_pos()):
                    start_screen()                                  # when the back button is pressed it will take the user back to the start screen
        y = 200  # this is the initial y coordinate where the first row will be displayed
        for row in data:
            try:
                text = "Username: "+ str(row[0]) +", Score: " + str(row[1])
            except ValueError:
                text = "ID: " + str(row[0]) + ", Username: " + str(row[1])+ ", Score: " + str(row[2])
            render_text = font.render(text, True, "red")
            screen.blit(render_text, (250, y))                      #this loops through each row in the data and tries to display the text in the first format but if an error is raised then it will display it in the second fromat
            y += 50                                             # I add 50 to y each loop to make sure that the text isn't displayed on top of each other



def draw_board(colour, flicker, player_x, player_y,level):
    level1 = level
    numH = ((HEIGHT - 50) // 33)  # Defines the height of a pixel
    numW = (WIDTH // 30)  # Defines the width of a pixel
    for i in range(len(level1)):  # loops through the level board
        for j in range(len(level1[i])):  # loops through each line of the board
            if level1[i][j] == 1:
                pygame.draw.circle(screen, "white", (j * numW + (0.5 * numW), i * numH + (0.5 * numH)),
                                   4)  # Draws the small pellets in the in the area defined by j,i,numW and numH
            if level1[i][j] == 2 and not flicker:
                pygame.draw.circle(screen, "white", (j * numW + (0.5 * numW), i * numH + (0.5 * numH)),
                                   10)  # Draws the power pellets
            if level1[i][j] == 3:
                pygame.draw.line(screen, colour, (j * numW + (0.5 * numW), i * numH),
                                 (j * numW + (0.5 * numW), i * numH + numH),
                                 3)  # Draws a straight vertical line in the position defined
            if level1[i][j] == 4:
                pygame.draw.line(screen, colour, (j * numW, i * numH + (0.5 * numH)), (
                j * numW + numW, i * numH + (0.5 * numH)))  # draws a straight horizontal line in the position defined
            if level1[i][j] == 5:
                pygame.draw.arc(screen, colour, [(j * numW - (0.5 * numW)), (i * numH + (0.5 * numH)), numW, numH], 0,PI / 2,3)  # It first draws a rectangle in the first positions defined then uses Pi to draw an arc for the top right corner in the rectangle using radians to calculate it
            if level1[i][j] == 6:
                pygame.draw.arc(screen, colour, [(j * numW + (0.5 * numW)), (i * numH + (0.5 * numH)), numW, numH],
                                PI / 2, PI, 3)          # It first draws a rectangle in the first positions defined then uses Pi to draw an arc for the top left corner in the rectangle using radians to calculate it
            if level1[i][j] == 7:
                pygame.draw.arc(screen, colour, [(j * numW + (0.5 * numW)), (i * numH - (0.5 * numH)), numW, numH], PI,
                                (3 * PI) / 2, 3)        # It first draws a rectangle in the first positions defined then uses Pi to draw an arc for the bottom left corner in the rectangle using radians to calculate it
            if level1[i][j] == 8:
                pygame.draw.arc(screen, colour, [(j * numW - (0.5 * numW)), (i * numH - (0.5 * numH)), numW, numH],
                                (3 * PI) / 2, 2 * PI, 3)            # It first draws a rectangle in the first positions defined then uses Pi to draw an arc for the bottom right corner in the rectangle using radians to calculate it
            if level1[i][j] == 9:
                pygame.draw.line(screen, "white", (j * numW, i * numH + (0.5 * numH)),
                                 (j * numW + numW, i * numH + (0.5 * numH)))            #this draws a straight horizontal line in the center of the board and colours it white which acts as the ghost gate









def game(Username,level1,score1):
    screen.fill("black")
    counter = 0
    level = level1


    username = Username
    player_x = 440
    player_y = 640
    direction = 0
    direction_command = 0
    # Ghosts
    red_ghost = pygame.transform.scale(pygame.image.load(f"red.png"), (45, 45))
    blue_ghost = pygame.transform.scale(pygame.image.load(f"blue.png"), (45, 45))
    pink_ghost = pygame.transform.scale(pygame.image.load(f"pink.png"), (45, 45))
    orange_ghost = pygame.transform.scale(pygame.image.load(f"orange.png"), (45, 45))
    scared_ghost = pygame.transform.scale(pygame.image.load(f"powerup.png"), (45, 45))
    dead_ghost = pygame.transform.scale(pygame.image.load(f"dead.png"), (45, 45))

    red_ghost_x = 56
    red_ghost_y = 60
    red_ghost_direction = 0
    blue_ghost_x = 440
    blue_ghost_y = 388
    blue_ghost_direction = 2
    pink_ghost_x = 440
    pink_ghost_y = 438
    pink_ghost_direction = 2
    orange_ghost_x = 440
    orange_ghost_y = 438
    orange_ghost_direction = 2          #these are the starting values of the ghosts, this determines where they spawn at the start of the game and what their speed will be

    flicker = False
    score = score1
    powerup = False
    power_counter = 0
    eaten_ghosts = [False, False, False, False]
    ghost_target = [(player_x, player_y), (player_x, player_y), (player_x, player_y), (player_x, player_y)]
    red_ghost_dead = False
    blue_ghost_dead = False
    pink_ghost_dead = False
    orange_ghost_dead = False
    red_ghost_box = False
    blue_ghost_box = False
    pink_ghost_box = False
    orange_ghost_box = False
    moving = False
    ghost_speeds = [2,2,2,2]
    startup_counter = 0
    lives = 3
    gameover = False
    game_won = False                #these variables are more starting variables determining what will happen when the game starts



    while True:
        timer.tick(FPS)

        if counter < 20:
            counter += 1
            if counter > 5:
                flicker = False             #this causes the power pellets to flicker each time the counter is less then 5 creating a certain time for each power pellet to disappear and reapear
        else:
            counter = 0
            flicker = True
        if powerup and power_counter < 600:
            power_counter += 1
        elif powerup and power_counter >= 600:
            power_counter = 0
            powerup = False
            eaten_ghosts = [False, False, False, False]
        if startup_counter < 40 and (not gameover or not game_won):
            moving = False
            startup_counter += 1
        elif gameover or game_won:
            moving = False
        else:
            moving = True                       #this is the start up counter that is used to make sure that there is a bit of a delay before the game starts to make it easier for the user

        screen.fill("black")
        draw_board("blue", flicker,player_x,player_y,level)         #this calls the draw function and inputs the players position, the level and whether the power pellets are flickering
        if powerup:
            ghost_speeds = [1,1,1,1]
        else:
            ghost_speeds = [2,2,2,2]
        if eaten_ghosts[0]:
            ghost_speeds[0] = 2
        if eaten_ghosts[1]:
            ghost_speeds[1] = 2
        if eaten_ghosts[2]:
            ghost_speeds[2] = 2
        if eaten_ghosts[3]:
            ghost_speeds[3] = 2
        if red_ghost_dead:
            ghost_speeds[0] = 4
        if blue_ghost_dead:
            ghost_speeds[1] = 4
        if pink_ghost_dead:
            ghost_speeds[2] = 4
        if orange_ghost_dead:
            ghost_speeds[3] = 4             #these variables just determine each of the ghosts speed that change throughout the game

        game_won = True
        for i in range(len(level)):
            if 1 in level[i] or 2 in level[i]:
                game_won = False                        #this sets game-won to true then loops through the board to check is there are any pellets left if there are it immediately changes game_won back to false but if there are no more pellets left then it will leave game_won as true and the game will end


        player_circle = pygame.draw.circle(screen, "black", (player_x + 23, player_y + 24), 21, 2)                      # hit box of player
        character = Characters.Pac_man(screen, counter, direction, player_x, player_y)
        character.draw()
        valid_turns = character.check_positions_C(level)

        blinky = Characters.Ghost_movement(screen, red_ghost_x, red_ghost_y, red_ghost_direction, ghost_target[0],
                                  red_ghost_dead, ghost_speeds[0], red_ghost_box, 0, red_ghost, powerup, eaten_ghosts,scared_ghost,dead_ghost,level)

        inky = Characters.Ghost_movement(screen, blue_ghost_x, blue_ghost_y, blue_ghost_direction, ghost_target[1],
                                blue_ghost_dead, ghost_speeds[1], blue_ghost_box, 1, blue_ghost, powerup, eaten_ghosts,scared_ghost, dead_ghost,level)

        pinky = Characters.Ghost_movement(screen, pink_ghost_x, pink_ghost_y, pink_ghost_direction, ghost_target[2],
                                 pink_ghost_dead, ghost_speeds[2], pink_ghost_box, 2, pink_ghost, powerup, eaten_ghosts,scared_ghost,dead_ghost,level)

        clyde = Characters.Ghost_movement(screen, orange_ghost_x, orange_ghost_y, orange_ghost_direction, ghost_target[3],
                                 orange_ghost_dead, ghost_speeds[3], orange_ghost_box, 3, orange_ghost, powerup,
                                 eaten_ghosts,scared_ghost,dead_ghost,level)                # all four variables are determining all the functions of each ghost by calling the ghost_movement class



        if moving:              #if the game is in play
            player_x, player_y = character.move_player(valid_turns, player_x, player_y)
            if not blinky.dead and not blinky.in_box:
                red_ghost_x, red_ghost_y, red_ghost_direction = blinky.move_blinky()
            else:
                red_ghost_x, red_ghost_y, red_ghost_direction = blinky.move_clyde()
            if not inky.dead and not inky.in_box:
                blue_ghost_x, blue_ghost_y, blue_ghost_direction = inky.move_inky()
            else:
                blue_ghost_x, blue_ghost_y, blue_ghost_direction = inky.move_clyde()
            if not pinky.dead and not pinky.in_box:
                pink_ghost_x, pink_ghost_y, pink_ghost_direction = pinky.move_pinky()
            else:
                pink_ghost_x, pink_ghost_y, pink_ghost_direction = pinky.move_clyde()
            orange_ghost_x, orange_ghost_y, orange_ghost_direction = clyde.move_clyde()             #these functions cause the ghsts to move throughout the board


        score, powerup, power_counter, eaten_ghosts, level = Score.Check_colisions(score, player_x, player_y, level, powerup,
                                                                            power_counter, eaten_ghosts)
        Score.draw_score(screen, score, powerup, lives,gameover,game_won)       #this draws the score onto the screen
        character.lives_draw(lives)     #this draws the characters lives on the screen
        ghost_target = Characters.get_targets(red_ghost_x,red_ghost_y,blue_ghost_x,blue_ghost_y,pink_ghost_x,pink_ghost_y,orange_ghost_x,orange_ghost_y,player_x,player_y,powerup,red_ghost_dead,blue_ghost_dead,pink_ghost_dead,orange_ghost_dead, eaten_ghosts)
                #this gets the ghost functions

        if not powerup:
            if (player_circle.colliderect(blinky.rect) and not blinky.dead) \
                    or (player_circle.colliderect(inky.rect) and not inky.dead) \
                    or (player_circle.colliderect(pinky.rect) and not pinky.dead) \
                    or (player_circle.colliderect(clyde.rect) and not clyde.dead):          #if the powerup isn't active and the character comes into contact with any of the ghosts and the user still has lives then it will reset every variable below and minus a life
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x = 440
                    player_y = 640
                    direction = 0
                    direction_command = 0
                    red_ghost_x = 56
                    red_ghost_y = 60
                    red_ghost_direction = 0
                    blue_ghost_x = 440
                    blue_ghost_y = 388
                    blue_ghost_direction = 2
                    pink_ghost_x = 440
                    pink_ghost_y = 438
                    pink_ghost_direction = 2
                    orange_ghost_x = 440
                    orange_ghost_y = 438
                    orange_ghost_direction = 2
                    eaten_ghosts = [False, False, False, False]
                    red_ghost_dead = False
                    blue_ghost_dead = False
                    pink_ghost_dead = False
                    orange_ghost_dead = False
                else:                                   #if the user has no lives left then the game will end
                    gameover = True
                    moving = False
                    startup_counter = 0
        if powerup and player_circle.colliderect(blinky.rect) and eaten_ghosts[0] and not blinky.dead:          #if the powerup is active and the character touches a ghost that has already been eaten and is no longer dead the it will act like touching a normal ghost
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x = 440
                    player_y = 640
                    direction = 0
                    direction_command = 0
                    red_ghost_x = 56
                    red_ghost_y = 60
                    red_ghost_direction = 0
                    blue_ghost_x = 440
                    blue_ghost_y = 388
                    blue_ghost_direction = 2
                    pink_ghost_x = 440
                    pink_ghost_y = 438
                    pink_ghost_direction = 2
                    orange_ghost_x = 440
                    orange_ghost_y = 438
                    orange_ghost_direction = 2
                    eaten_ghosts = [False, False, False, False]
                    red_ghost_dead = False
                    blue_ghost_dead = False
                    pink_ghost_dead = False
                    orange_ghost_dead = False
                else:
                    gameover = True
                    moving = False
                    startup_counter = 0
        if powerup and player_circle.colliderect(inky.rect) and eaten_ghosts[1] and not inky.dead:
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x = 440
                    player_y = 640
                    direction = 0
                    direction_command = 0
                    red_ghost_x = 56
                    red_ghost_y = 60
                    red_ghost_direction = 0
                    blue_ghost_x = 440
                    blue_ghost_y = 388
                    blue_ghost_direction = 2
                    pink_ghost_x = 440
                    pink_ghost_y = 438
                    pink_ghost_direction = 2
                    orange_ghost_x = 440
                    orange_ghost_y = 438
                    orange_ghost_direction = 2
                    eaten_ghosts = [False, False, False, False]
                    red_ghost_dead = False
                    blue_ghost_dead = False
                    pink_ghost_dead = False
                    orange_ghost_dead = False
                else:
                    gameover = True
                    moving = False
                    startup_counter = 0
        if powerup and player_circle.colliderect(pinky.rect) and eaten_ghosts[2] and not pinky.dead:
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x = 440
                    player_y = 640
                    direction = 0
                    direction_command = 0
                    red_ghost_x = 56
                    red_ghost_y = 60
                    red_ghost_direction = 0
                    blue_ghost_x = 440
                    blue_ghost_y = 388
                    blue_ghost_direction = 2
                    pink_ghost_x = 440
                    pink_ghost_y = 438
                    pink_ghost_direction = 2
                    orange_ghost_x = 440
                    orange_ghost_y = 438
                    orange_ghost_direction = 2
                    eaten_ghosts = [False, False, False, False]
                    red_ghost_dead = False
                    blue_ghost_dead = False
                    pink_ghost_dead = False
                    orange_ghost_dead = False
                else:
                    gameover = True
                    moving = False
                    startup_counter = 0
        if powerup and player_circle.colliderect(clyde.rect) and eaten_ghosts[3] and not clyde.dead:
                if lives > 0:
                    lives -= 1
                    startup_counter = 0
                    powerup = False
                    power_counter = 0
                    player_x = 440
                    player_y = 640
                    direction = 0
                    direction_command = 0
                    red_ghost_x = 56
                    red_ghost_y = 60
                    red_ghost_direction = 0
                    blue_ghost_x = 440
                    blue_ghost_y = 388
                    blue_ghost_direction = 2
                    pink_ghost_x = 440
                    pink_ghost_y = 438
                    pink_ghost_direction = 2
                    orange_ghost_x = 440
                    orange_ghost_y = 438
                    orange_ghost_direction = 2
                    eaten_ghosts = [False, False, False, False]
                    red_ghost_dead = False
                    blue_ghost_dead = False
                    pink_ghost_dead = False
                    orange_ghost_dead = False
                else:
                    gameover = True
                    moving = False
                    startup_counter = 0

    # all the other if statements above are the same as the first one just for each other ghost
        if powerup and player_circle.colliderect(blinky.rect) and not blinky.dead and not eaten_ghosts[0]:
            red_ghost_dead = True
            eaten_ghosts[0] = True
            score += (2 ** eaten_ghosts.count(True)) * 100
        if powerup and player_circle.colliderect(inky.rect) and not inky.dead and not eaten_ghosts[1]:
            blue_ghost_dead = True
            eaten_ghosts[1] = True
            score += (2 ** eaten_ghosts.count(True)) * 100
        if powerup and player_circle.colliderect(pinky.rect) and not pinky.dead and not eaten_ghosts[2]:
            pink_ghost_dead = True
            eaten_ghosts[2] = True
            score += (2 ** eaten_ghosts.count(True)) * 100
        if powerup and player_circle.colliderect(clyde.rect) and not clyde.dead and not eaten_ghosts[3]:
            orange_ghost_dead = True
            eaten_ghosts[3] = True
            score += (2 ** eaten_ghosts.count(True)) * 100              #when a ghost is eaten it will calculate te score the player should recieve and give it to them





        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            pygame.display.flip()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    direction_command = 0
                if event.key == pygame.K_LEFT:
                    direction_command = 1
                if event.key == pygame.K_UP:
                    direction_command = 2
                if event.key == pygame.K_DOWN:
                    direction_command = 3
                if event.key == pygame.K_BACKSPACE and gameover:
                    update_q = """
                                UPDATE Account
                                SET prev_score = ?
                                WHERE username = ?
                                """

                    prv_score = str(score)
                    condition = username
                    c.execute(update_q, (prv_score, condition))

                    c.execute("""
                                SELECT username, top_score
                                FROM Account
                                ORDER BY CAST(top_score AS INTEGER) DESC
                                LIMIT 5
                                """)                                    #looks through the Account table and gets the top 5 scoring users and saves them to top_score in descending order
                    top_score = c.fetchall()

                    c.execute("""DELETE FROM LeaderBoard""")            #deletes the previous contents of the LeaderBoard table to make room for the new contents

                    for i, (username, top_score) in enumerate(top_score, start=1):
                        c.execute("""INSERT INTO LeaderBoard (username,score) VALUES (?,?) """,
                                  (username, str(top_score)))                           #loops through top_score and inserts each username and score in descending order into the LeaderBoard table

                    conn.commit()

                    conn.commit()

                    start_screen()
                if event.key == pygame.K_SPACE and gameover:
                    update_q = """
                                UPDATE Account
                                SET prev_score = ?
                                WHERE username = ?
                                """

                    prv_score = str(score)
                    condition = username
                    c.execute(update_q, (prv_score, condition))

                    c.execute("""
                                SELECT username, top_score
                                FROM Account
                                ORDER BY CAST(top_score AS INTEGER) DESC
                                LIMIT 5
                                """)                                    #looks through the Account table and gets the top 5 scoring users and saves them to top_score in descending order
                    top_score = c.fetchall()

                    c.execute("""DELETE FROM LeaderBoard""")            #deletes the previous contents of the LeaderBoard table to make room for the new contents

                    for i, (username, top_score) in enumerate(top_score, start=1):
                        c.execute("""INSERT INTO LeaderBoard (username,score) VALUES (?,?) """,
                                  (username, str(top_score)))                       #loops through top_score and inserts each username and score in descending order into the LeaderBoard table

                    conn.commit()

                    conn.commit()
                    level = copy.deepcopy(Boards)
                    game(username,level,0)
                if event.key == pygame.K_SPACE and game_won:
                    update_q = """
                                UPDATE Account
                                SET prev_score = ?
                                WHERE username = ?
                                """

                    prv_score = str(score)
                    condition = username
                    c.execute(update_q, (prv_score, condition))
                    conn.commit()
                    level = copy.deepcopy(Boards)
                    newscore = score

                    game(username, level, newscore)
                if event.key == pygame.K_BACKSPACE and game_won:
                    update_q = """
                                                    UPDATE Account
                                                    SET prev_score = ?
                                                    WHERE username = ?
                                                    """

                    prv_score = str(score)
                    condition = username
                    c.execute(update_q, (prv_score, condition))

                    c.execute("""
                                SELECT username, top_score
                                FROM Account
                                ORDER BY CAST(top_score AS INTEGER) DESC
                                LIMIT 5
                                """)                        #looks through the Account table and gets the top 5 scoring users and saves them to top_score in descending order
                    top_score = c.fetchall()

                    c.execute("""DELETE FROM LeaderBoard""")                        #deletes the previous contents of the LeaderBoard table to make room for the new contents

                    for i, (username, top_score) in enumerate(top_score, start=1):
                        c.execute("""INSERT INTO LeaderBoard (username,score) VALUES (?,?) """,
                                  (username, str(top_score)))           #loops through top_score and inserts each username and score in descending order into the LeaderBoard table

                    conn.commit()

                    conn.commit()


                    start_screen()



            if event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT and direction_command == 0:
                    direction_command = direction
                if event.key == pygame.K_LEFT and direction_command == 1:
                    direction_command = direction
                if event.key == pygame.K_UP and direction_command == 2:
                    direction_command = direction
                if event.key == pygame.K_DOWN and direction_command == 3:
                    direction_command = direction

        if direction_command == 0 and valid_turns[0]:
            direction = 0
        if direction_command == 1 and valid_turns[1]:
            direction = 1
        if direction_command == 2 and valid_turns[2]:
            direction = 2
        if direction_command == 3 and valid_turns[3]:
            direction = 3           #these if statements check if the player can turn in a certain direction depending on what the player inputs

        if player_x > 900:
            player_x = -47
        elif player_x < -50:
            player_x = 897          #this just checks if the player has gone through the passageway and if it has then it should put the player at the other end at the other end

        if blinky.in_box and blinky.dead:
            red_ghost_dead = False
        if inky.in_box and inky.dead:
            blue_ghost_dead = False
        if pinky.in_box and pinky.dead:
            pink_ghost_dead = False
        if clyde.in_box and clyde.dead:
            orange_ghost_dead = False       #this checks if the ghost is dead and in the box, if this is true then it will reset the dead ghosts so they won't be dead anymore

        if gameover:
            username3 = username
            moving  = False
            sav_score = score
            flag = False
            first = False
            previous_score_s = c.execute("""SELECT prev_score
                        FROM Account
                        WHERE username = (?)""", (username,))
            previous_score_s = c.fetchone()                     #this selects the previous score from the Account table associated with that username

            previous_score = previous_score_s[0]

            c.execute("""SELECT top_score
                                    FROM Account
                                    WHERE username = (?)""", (username,))
            best_score_s = c.fetchone()
            best_score = best_score_s[0]                    #this selects the top score from the Account table associated with that username

            score_input = "Your Score:" + str(sav_score)
            previous_score_input = "Previous Score:" + str(previous_score)
            best_score_input = "Best Score:" + str(best_score)                  #this creates the text version of all the scores
            pygame.draw.rect(screen, "white", [50, 200, 840, 350], 0, 10)
            pygame.draw.rect(screen, "dark grey", [70, 220, 800, 310], 0, 10)               #this creates the grey screen that pops up when the game is over
            game_text = font.render("Game Over! Space bar to restart or back space to return to menu", True,"red")          #this creates the message that is displayed that prompts the user
            game_text = pygame.transform.scale(game_text, (700, 50))
            screen.blit(game_text, (100, 300))
            previous_score_text = font.render(previous_score_input, True, "red")
            best_score_text = font.render(best_score_input,True,"red")
            score_text = font.render(score_input,True,"red")
            previous_score_text = pygame.transform.scale(previous_score_text,(400,50))
            best_score_text = pygame.transform.scale(best_score_text,(400,50))
            score_text = pygame.transform.scale(score_text,(400,50))
            screen.blit(score_text,(150,350))
            screen.blit(previous_score_text,(150,400))
            screen.blit(best_score_text,(150,450))              #this blits all the created text onto the screen so that th euser can see it







            c.execute("""SELECT top_score
                                    FROM Account
                                    WHERE username = (?)""", (username,))
            check2 = c.fetchone()           #this fetches the top score from the Account table associated with the user


            if score > int(check2[0]):
                flag = True         #this checks if the score the player just got is larger than the top score on the players account

            if flag:
                update_q2 = """
                            UPDATE Account
                            SET top_score = ?
                            WHERE username = ?
                             """

                bst_score = str(score)
                condition2 = username3
                c.execute(update_q2, (bst_score, condition2))
                conn.commit()               #if the score they player just got is higher then their top score then their top score will be updated to the score they just got

            else:
                pass



        if game_won:
            moving = False
            sav_score = score
            flag = False
            first = False
            previous_score_s = c.execute("""SELECT prev_score
                                    FROM Account
                                    WHERE username = (?)""", (username,))
            previous_score_s = c.fetchone()             #this selects the previous score from the Account table associated with that username

            previous_score = previous_score_s[0]

            c.execute("""SELECT top_score
                                                FROM Account
                                                WHERE username = (?)""", (username,))
            best_score_s = c.fetchone()
            best_score = best_score_s[0]            #this selects the top score from the Account table associated with that username

            score_input = "Your Score:" + str(sav_score)
            previous_score_input = "Previous Score:" + str(previous_score)
            best_score_input = "Best Score:" + str(best_score)              #this creates the text version of all the scores
            pygame.draw.rect(screen, "white", [50, 200, 840, 350], 0, 10)
            pygame.draw.rect(screen, "dark grey", [70, 220, 800, 310], 0, 10)           #this creates the grey screen that pops up when the game is over
            game_text = font.render("Victory! Space bar to continue or back space to return to menu", True, "green")             #this creates the message that is displayed that prompts the user
            game_text = pygame.transform.scale(game_text, (700, 50))
            screen.blit(game_text, (100, 300))
            previous_score_text = font.render(previous_score_input, True, "green")
            best_score_text = font.render(best_score_input, True, "green")
            score_text = font.render(score_input, True, "green")
            previous_score_text = pygame.transform.scale(previous_score_text, (400, 50))
            best_score_text = pygame.transform.scale(best_score_text, (400, 50))
            score_text = pygame.transform.scale(score_text, (400, 50))
            screen.blit(score_text, (150, 350))
            screen.blit(previous_score_text, (150, 400))
            screen.blit(best_score_text, (150, 450))            #this blits all the created text onto the screen so that th euser can see it

            c.execute("""SELECT top_score
                        FROM Account
                        WHERE username = (?)""", (username,))
            check2 = c.fetchone()               #this fetches the top score from the Account table associated with the user

            if score > int(check2[0]):
                flag = True                 #this checks if the score the player just got is larger than the top score on the players account

            if flag:
                update_q2 = """
                            UPDATE Account
                            SET top_score = ?
                            WHERE username = ?
                             """

                bst_score = str(score)
                condition2 = username
                c.execute(update_q2, (bst_score, condition2))
                conn.commit()                #if the score they player just got is higher then their top score then their top score will be updated to the score they just got

            else:
                pass



        pygame.display.update()  # updates the display


start_screen()  # this calls the start screen function
