#Katherine Elvidge(KE) Kiana Alenabi Amlashi(KA) Mohammed Ibrahim Rashaed(MR) Tristan Yong Keng Chay(TC)
import pygame, random, time #importing python packages, pygame, random, time which gives us functions to work with. (TC)
from pygame.locals import * #further imports constant variables from pygame, like QUIT (to close game), KEYDOWN, K_SPACE, K_UP. (TC)

#VARIABLES
SCREEN_WIDTH = 400 #setting screen width to 400 pixels (KE) (KA) (MR) (TC)
SCREEN_HEIGHT = 600 #setting screen height to 400 pixels (KE) (KA) (MR) (TC)
SPEED = 20 #the speed of the bird's jump in pixels per frame  (upwards), only when the user taps (KE) (KA) (MR) (TC)
GRAVITY = 2.5 #the acceleration of falling, every second the speed downwards increases by 2.5 pixels per frame (KE) (KA) (MR) (TC)
GAME_SPEED = 15 #the ground, pipes, map moves from right to left at 15 pixels per frame (KE) (KA) (MR) (TC)

GROUND_WIDTH = 2 * SCREEN_WIDTH #ground is double screen width so that animations flow seamlessly rather than having random gaps. (TC)
GROUND_HEIGHT= 100 #sets the ground to be placed at 100 pixels, since the ground in game needs to be on-screen. (TC)

PIPE_WIDTH = 80 
PIPE_HEIGHT = 500

PIPE_GAP = 150
#sets dimensions for the pipes (TC)
wing = 'assets/audio/wing.wav' 
hit = 'assets/audio/hit.wav' 
#createa and initializes variables wing and hit, will play these audio files in folders assets -> audio (we gotta have these folders too) (TC)
pygame.mixer.init() #initializes Pygame's audio mixer to play audio files. (TC)

#a sprite is a 2D graphical object that represents a moving or interactive element of a game - bird, coins, pipes. (TC)
class Bird(pygame.sprite.Sprite): #loads preexisting sprite graphic from pygame to use as the bird
#the code above defines Bird as a Pygame sprite. Now Bird has sprite behavior: it can be grouped, drawn, updated. (TC)
    def __init__(self): #defines a new method that sets up a new bird (start a new game), this function will give it a starting speed, position. (TC)
        pygame.sprite.Sprite.__init__(self) #initializes Bird so that Pygame gives it attributes of a sprite. (TC)
# self is used to say that updates and any new addition affects the bird. (TC)
        self.images =  [pygame.image.load('assets/sprites/bluebird-upflap.png').convert_alpha(), #the .convert_alpha() converts each image to a format suitable for displaying with transparency rather than a solid black background. (TC)
                        pygame.image.load('assets/sprites/bluebird-midflap.png').convert_alpha(),
                        pygame.image.load('assets/sprites/bluebird-downflap.png').convert_alpha()] #these three images are loaded and attributed to self (Bird) so that it can actually flap in game. (TC)
#loads graphics for the wing flap of the bird
        self.speed = SPEED #sets the bird's vertical speed, from every jump, in pixels per frame (TC)

        self.current_image = 0 #the starting image of Bird is image 0, or up_flap.(TC)
        self.image = pygame.image.load('assets/sprites/bluebird-upflap.png').convert_alpha() #open the image of bird up-flap, convert alpha makes adjusts transparency to fit background (pretty graphics). (TC) 
        self.mask = pygame.mask.from_surface(self.image) #makes a pixel-based collision image, so that it follows the shape of bird rather than a rectangular hitbox. (TC)

        self.rect = self.image.get_rect() #creates a rectangular size around the bird, and the bird's position. (TC)
        self.rect[0] = SCREEN_WIDTH / 6 #places the bird at 1/6 of screen width. (TC)
        self.rect[1] = SCREEN_HEIGHT / 2 #places bird at 1/2 of screen height. (TC)

    def update(self): #_init_ above gives Bird starting attributes, this defines a new action for Bird. (TC)
        self.current_image = (self.current_image + 1) % 3 #every tap the bird will have different animations, this line cycles to the next image (+1), %3 means remain between 0 and 2, so we always cycle between up-, mid-, down-flap images. (TC)
        self.image = self.images[self.current_image] #display the bird's image on screen to whichever stage of flight we're in, defined by indexing in the line above. (TC)
        self.speed += GRAVITY #adds gravity to bird's vertical speed, in the game, down is positive, line 9 defined acc due to g as 2.5 pixels/frame. (TC)

        #UPDATE HEIGHT
        self.rect[1] += self.speed #changes bird's vertical position by its current speed (positive is down so Bird is falling due to gravity). (TC)

    def bump(self): #defines what happens when bird flaps. (TC)
        self.speed = -SPEED #gives bird a negative vertical speed (negative is up) so this is bird's jump when player taps. (TC)

    def begin(self): #begin defines the bird's starting animation. (TC)
        self.current_image = (self.current_image + 1) % 3 #like ln 46, cycles display of bird through 3 images. (TC)
        self.image = self.images[self.current_image] #displays the newly selected image. (TC)
"""In sum, ln 26 defines Bird as a Pygame sprite. 
ln 28 _init_ sets up a new bird, it loads the three flap images (upflap, midflap, downflap), sets the starting speeds (jump) and images, 
and sets up bird's collision shape and position (rectangular hitbox).
ln 45 update(self) cycles through the images we loaded in ln 28, adds gravity to bird's speed, and moves bird vertically.
ln 53 bump(self) gives flap a negative (up) speed when player clicks Space or Up. (ln 28 sets speed, ln 53 assigns jump speed to click) 
ln 56 begin(self) cycles bird's pictures on start screen. But bird not moving, just start screen animation. (TC)
"""

class Pipe(pygame.sprite.Sprite): #Pipe is defined as a Pygame sprite again, we'll define Pipe behavior here. (TC)

    def __init__(self, inverted, xpos, ysize): #a method is defined using these 4 pieces of info. (TC)
        #self means pipe being created. inverted takes True/False for whether pipe is inverted (since we need 2 pipes with opening)
        #xpos is pipe's horizontal position on screen. ysize is pipe's position vertically. (TC)
        pygame.sprite.Sprite.__init__(self) #the pipe is a sprite. (TC)

        self. image = pygame.image.load('assets/sprites/pipe-green.png').convert_alpha() #loads image pipe-green.png stored in assets/sprites. convert_alpha just beautifies with transparency. (TC)
        self.image = pygame.transform.scale(self.image, (PIPE_WIDTH, PIPE_HEIGHT)) #resizes image of pipe variables initialized in ln 6 and 7. (TC)


        self.rect = self.image.get_rect() #creatses rectangle around image, rectangle's x and y values refer to top left edge. 
        self.rect[0] = xpos #the rectangle's horizontal position is set to xpos (3rd argument) (TC)

        if inverted: #this conditional changes how pipe looks if inverted, we will flip it upside-down. (TC)
            self.image = pygame.transform.flip(self.image, False, True) #flip(bird'simage, don't flip left to right, True flip top to bottom). (TC)
            self.rect[1] = - (self.rect[3] - ysize) #self.rect[3] #self.rect[3] is 500 pixels (PIPE_HEIGHT in ln 16), ysize gives position (negative puts pipe above visible screen to make gap). (TC)
        else:
            self.rect[1] = SCREEN_HEIGHT - ysize #else (if pipe is upright), then some of pipe is below visible screen. (TC)


        self.mask = pygame.mask.from_surface(self.image) #creates pixel-based collision box around pipe image. Bird's mask collides with pipe's mask. (TC)


    def update(self): #defines updates to pipe, pipe needs to move. (TC)
        self.rect[0] -= GAME_SPEED #moves pipe left by game_speed pixels each update. 
"""
This class defines Pipe as a Pygame sprite. It can be positioned as a top (inverted) or bottom pipe,
and the pipe moves left during the game, remember the bird's speed is only defined vertically (gravity and jump). 
"""
        

class Ground(pygame.sprite.Sprite): #The ground is created as a sprite, since it needs to interact with bird.
    
    def __init__(self, xpos): #initializing the ground and its starting position (ground will be moving)
        pygame.sprite.Sprite.__init__(self) # again, ground is a sprite
        self.image = pygame.image.load('assets/sprites/base.png').convert_alpha() #load the image base.png in folders: assets -> sprites, convert_alpha makes it transparent and fit in.
        self.image = pygame.transform.scale(self.image, (GROUND_WIDTH, GROUND_HEIGHT)) #scale the photo to fit the sizes (in pixels) 800 by 100, ln 6 & ln 7. The ground is double the width of screen so it scrolls smoothly.
        self.mask = pygame.mask.from_surface(self.image) #generates a mask (hitbox) around the ground so it can interact with bird.

        self.rect = self.image.get_rect() #generates a rectangle around ground
        self.rect[0] = xpos #left edge of ground's rectangle put set to xpos.
        self.rect[1] = SCREEN_HEIGHT - GROUND_HEIGHT #screen height = 600, ground height = 100, ground occupies the bottom rows of pixels 500-599. 
    def update(self): #when ground is updated
        self.rect[0] -= GAME_SPEED #move ground left by 15 pixels, the code will remove ground off-screen and generate another one so that the map scrolls. 
"""
Ground is created and scaled, then it is given a collision box, and set in position. 
When ground is updated it starts moving right to left at 15 pixels, the code will later remove the ground that is off-screen and generate new ones on the right.
"""

def is_off_screen(sprite): #creates function, this checks if a sprite moved completely off the left side of the screen.
    return sprite.rect[0] < -(sprite.rect[2]) #sprite.rect[0] is the sprite’s left-edge x-coordinate.
    #sprite.rect[2] is the rectangle’s width.
    #this function returns a Boolean, this is False only until the left edge is completely past the screen, then this returns True.

def get_random_pipes(xpos): #function that creates pair of pipes at horizontal position xpos.
    size = random.randint(100, 300) #uses randomizer to pick random number between 100-300 (for position), stores int in variable size.
    pipe = Pipe(False, xpos, size) #creates bottom pipe, False means don't invert, xpos for horizontal position, size for vertical position.
    pipe_inverted = Pipe(True, xpos, SCREEN_HEIGHT - size - PIPE_GAP) #creates top pipe at same horizontal position, True means invert. Calculation leaves a gap (for the bird to fly through). 
    return pipe, pipe_inverted #returns both the bottom and top pipe. 


pygame.init() #starts Pygame, graphics, keyboard input, timing.
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #Creates game window with the sizes 400 wide by 600 tall. variable screen is where Pygame will draw everything.
pygame.display.set_caption('Flappy Bird') #creates title text shown at top of game window. 

BACKGROUND = pygame.image.load('assets/sprites/background-day.png') #loads background-day.png image from folder assets -> sprites.
BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT)) #resizes the loaded photo to fit screen size.
BEGIN_IMAGE = pygame.image.load('assets/sprites/message.png').convert_alpha() #loads image message.png with starting message. 

bird_group = pygame.sprite.Group() #creates a Pygame group to hold the bird.
bird = Bird() #creates a bird by calling the Class Bird we made in line 26.
bird_group.add(bird) #adds the bird to the bird group, this let's Pygame update it and draw it through the group. 
#seems redundant to make a group to hold bird, but this allows Pygame to use group-based collision tools for bird with pipes and ground.

ground_group = pygame.sprite.Group() #creates sprite group for ground sections.

for i in range (2): #this will run the code TWICE, i=0 and i=1. 
    ground = Ground(GROUND_WIDTH * i) #two ground objects are created so that the ground scrolls continuously [KE]
    ground_group.add(ground) #The two ground objects are added to the ground group [KA]

pipe_group = pygame.sprite.Group() #makes group of pipes that act as a sprite with several options for obstacles [KE]
for i in range (2):
    pipes = get_random_pipes(SCREEN_WIDTH * i + 800) #generates pipes in a random order as game progesses [KE]
    pipe_group.add(pipes[0])
    pipe_group.add(pipes[1])

clock = pygame.time.Clock()  # Creates a clock to control the frame rate

begin = True  # Keeps the starting screen active

while begin:  # Runs the starting screen loop

    clock.tick(15)  # Limits the game to 15 frames per second

    for event in pygame.event.get():  # Checks for player inputs [KE]
        if event.type == QUIT:  # Checks if the window is closed
            pygame.quit()  # Closes Pygame
        if event.type == KEYDOWN:  # Detects a key press
            if event.key == K_SPACE or event.key == K_UP:  # Checks for space or up arrow
                bird.bump()  # Makes the bird jump
                pygame.mixer.music.load(wing)  # Loads the wing sound
                pygame.mixer.music.play()  # Plays the wing sound
                begin = False  # Ends the starting screen

    screen.blit(BACKGROUND, (0, 0))  # Displays the background
    screen.blit(BEGIN_IMAGE, (120, 150))  # Displays the starting image

    if is_off_screen(ground_group.sprites()[0]):  # Checks if the ground is off screen [KA]
        ground_group.remove(ground_group.sprites()[0])  # Removes the old ground

        new_ground = Ground(GROUND_WIDTH - 20)  # Creates a new ground sprite
        ground_group.add(new_ground)  # Adds the new ground to the group

    bird.begin()  # Updates the bird's starting animation [KA]
    ground_group.update()  # Updates the ground position

    bird_group.draw(screen)  # Draws the bird on the screen
    ground_group.draw(screen)  # Draws the ground on the screen

    pygame.display.update()  # Refreshes the display


while True:  # Runs the main gameplay loop

    clock.tick(15)  # Maintains a frame rate of 15 FPS

    for event in pygame.event.get():  # Checks for player inputs [KA]
        if event.type == QUIT:  # Checks if the player closes the window
            pygame.quit()  # Closes Pygame
        if event.type == KEYDOWN:  # Detects a key press
            if event.key == K_SPACE or event.key == K_UP:  # Checks for jump controls
                bird.bump()  # Moves the bird upwards
                pygame.mixer.music.load(wing)  # Loads the wing sound
                pygame.mixer.music.play()  # Plays the wing sound

    screen.blit(BACKGROUND, (0, 0))  # Draws the background

    if is_off_screen(ground_group.sprites()[0]):  # Checks if the ground is off screen [KE]
        ground_group.remove(ground_group.sprites()[0])  # Removes the old ground

        new_ground = Ground(GROUND_WIDTH - 20)  # Creates another ground sprite
        ground_group.add(new_ground)  # Adds it to maintain continuous scrolling

    if is_off_screen(pipe_group.sprites()[0]):  # Checks if the pipes are off screen [KE]
        pipe_group.remove(pipe_group.sprites()[0])  # Removes the first pipe
        pipe_group.remove(pipe_group.sprites()[0])  # Removes the second pipe

        pipes = get_random_pipes(SCREEN_WIDTH * 2)  # Generates a new random pipe pair

        pipe_group.add(pipes[0])  # Adds the first new pipe [KE]
        pipe_group.add(pipes[1])  # Adds the second new pipe

    bird_group.update()  # Updates the bird's position [KA]
    ground_group.update()  # Updates the ground's position
    pipe_group.update()  # Updates the pipes' positions

    bird_group.draw(screen)  # Displays the bird [KA]
    pipe_group.draw(screen)  # Displays the pipes
    ground_group.draw(screen)  # Displays the ground

    pygame.display.update()  # Refreshes the game display

    if (pygame.sprite.groupcollide(bird_group, ground_group, False, False, pygame.sprite.collide_mask) or  # Checks for ground collision [KE]
            pygame.sprite.groupcollide(bird_group, pipe_group, False, False, pygame.sprite.collide_mask)):  # Checks for pipe collision
        pygame.mixer.music.load(hit)  # Loads the collision sound
        pygame.mixer.music.play()  # Plays the collision sound
        time.sleep(1)  # Waits one second before ending the game
        break  # Exits the main gameplay loop

