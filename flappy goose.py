import pygame, random, time, sys
from pygame.locals import * 

#VARIABLES
SCREEN_WIDTH = 900 
SCREEN_HEIGHT = 600 
SPEED = 13 
GRAVITY = 2.5 
GAME_SPEED = 15 

PIPE_WIDTH = 80 
PIPE_HEIGHT = 500

# A string list of top-to-bottom columns of pipes (indices 0 to 4)
COLUMN_SPRITES = [
    'assets/sprites/yellow-column.png',  # 0: Top
    'assets/sprites/orange-column.png',  # 1
    'assets/sprites/green-column.png',   # 2 These strings can be indexed
    'assets/sprites/blue-column.png',    # 3
    'assets/sprites/purple-column.png',  # 4: Bottom 
]
# Total number of colored sections in one full column, the variable NUM_SECTIONS equals 5.
NUM_SECTIONS = len(COLUMN_SPRITES) #

#removing PIPE_GAP since no more gap. 
wing = 'assets/audio/wing.wav' 
hit = 'assets/audio/hit.ogg' 

pygame.mixer.init() 
wing_sound = pygame.mixer.Sound(wing)
hit_sound = pygame.mixer.Sound(hit)

class Bird(pygame.sprite.Sprite): 

    def __init__(self): # this makes the bird self spawn, we want to keep this
        pygame.sprite.Sprite.__init__(self) 

        sheet = pygame.image.load('assets/sprites/texture.png').convert_alpha() #this loads the spritesheet file
        
        goose_coords_colours = {
               "purple": (0, 0, 229, 307), #(x, y, width, height)
               "blue": (0, 307, 223, 307), 
               "yellow": (0, 614, 223, 307),
               "green": (0, 921, 221, 307),
               "orange": (0, 1228, 221, 307)
       }
        # set a target size to make them fit the flappy bird pipes
        target_size = (35, 48)

        #now we have everything set up to define our geese, so we make a dictionary to slice and resize the sprites
        #
        self.sprites = {
            colour: pygame.transform.scale(sheet.subsurface(coords), target_size) #This first part takes coords, crops out the excess and shrinks it down to the target size
            for colour, coords in goose_coords_colours.items()
} #this part is a loop that grabs each item (colour) and repeats the value transformation for each sprite
   
        self.speed = SPEED

        #pick a random colour upon starting up the game by turning each item from the self.sprites into a list, then picks one name randomly
        self.colour = random.choice(list(self.sprites.keys())) 
        self.image = self.sprites[self.colour] #then this part takes that random choice to load up the corresponding image
        self.mask = pygame.mask.from_surface(self.image) 

        self.rect = self.image.get_rect() #This calls on my sprite to spawn a hitbox at the start of the game
        self.rect[0] = SCREEN_WIDTH / 6 #this places my sprite at the left of the screen, giving time to see the pipes ahead
        self.rect[1] = SCREEN_HEIGHT / 2 #This places my sprite in the middle of the screen vertically, assuring that its in a playable position.

    def change_colour(self):
        other_colours = [c for c in self.sprites.keys() if c != self.colour] #These two lines pick a new colour that isn't the previous one
        self.colour = random.choice(other_colours)
        
        self.image = self.sprites[self.colour]
        self.mask = pygame.mask.from_surface(self.image) #this swaps the images and refreshes the hitbox
    
    def update(self): #from here we deleted the cycling through wing flapping animation as our goose doesnt do that, and we just kept gravity and the upwards movement the same
        self.speed += GRAVITY

        #UPDATE HEIGHT
        self.rect[1] += self.speed 

        # Prevent flying above the top of the screen
        if self.rect[1] < 0:
            self.rect[1] = 0
            self.speed = 0  # jump speed is 0 at ceiling so bird can jump but never jump over
    
    def bump(self): #This section makes our goose jump up when the spacebar is pressed, we want to keep this function exactly as is 
        self.speed = -SPEED 

    def begin(self): 
        pass #I put pass here because I dont need this function anymore but also don't want the game to crash if i forget to change the line where it is called upon 


class Pipe(pygame.sprite.Sprite): 

    def __init__(self, xpos, ypos, section_height, chosen_color): #init accepts 5 names, xpos ypos used to position pipe columns. 
        pygame.sprite.Sprite.__init__(self) #code treats pipe (self) as a Sprite. 
        
        #chosen_color is color of column, which is assigned to self using the method color_index, basically assigning color for collision comparison. 
        self.color_index = chosen_color

        # Step 1: Get the file path string from the list using the color number
        image_path = COLUMN_SPRITES[chosen_color]

        # Step 2: Load the image from the assets folder, use convert_alpha() to make transparent parts transparent and blend in. 
        raw_image = pygame.image.load(image_path).convert_alpha()
        
        # Step 3: Resize the image to match the pipe width and this section's height. 
        self.image = pygame.transform.scale(raw_image, (PIPE_WIDTH, section_height))

        # Step 4: Set up the position of rect and place it at (xpos, ypos)
        self.rect = self.image.get_rect()
        self.rect[0] = xpos
        self.rect[1] = ypos
        self.passed = False #this will be used in the colour change of the bird as it passes the pipe

        # Step 5: Create the collision mask from the resized image
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        # Move this column piece to the left at GAME_SPEED
        self.rect[0] -= GAME_SPEED


def is_off_screen(sprite): 
    return sprite.rect[0] < -(sprite.rect[2]) 

def get_random_pipes(xpos):
    sections = []
    section_height = SCREEN_HEIGHT // NUM_SECTIONS  # 600 // 5 = 120px per color
    color_order = list(range(NUM_SECTIONS))
    random.shuffle(color_order)  # Randomize the vertical order of the 5 colors

    for i, color_idx in enumerate(color_order):
        ypos = i * section_height
        sections.append(Pipe(xpos, ypos, section_height, color_idx))
    
    return sections
    

pygame.init() 
score = 0
pygame.font.init()
font = pygame.font.SysFont(None, 48)  # Uses the default system font at size 48
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 
pygame.display.set_caption('Flappy Bird')  

BACKGROUND = pygame.image.load('Screenshot_2026-12-03_sheet.png') 
BACKGROUND = pygame.transform.scale(BACKGROUND, (SCREEN_WIDTH, SCREEN_HEIGHT)) 
BEGIN_IMAGE = pygame.image.load('tap to flap png.png').convert_alpha() 

bird_group = pygame.sprite.Group() 
bird = Bird() 
bird_group.add(bird) 

pipe_group = pygame.sprite.Group()
for i in range (2):
    pipe = get_random_pipes(SCREEN_WIDTH * i + 800)
    pipe_group.add(pipe)


clock = pygame.time.Clock()

begin = True

while begin:

    clock.tick(15)

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_SPACE or event.key == K_UP:
                bird.bump()
                wing_sound.play()
                begin = False

    screen.blit(BACKGROUND, (0, 0))
    screen.blit(BEGIN_IMAGE, (120, 150))

    if is_off_screen(pipe_group.sprites()[0]):
    # Remove all 5 sections of the front column
        for _ in range(NUM_SECTIONS):
            pipe_group.remove(pipe_group.sprites()[0])
        for pipe in get_random_pipes(SCREEN_WIDTH * 2):
            pipe_group.add(pipe)

    bird.begin()
    bird_group.draw(screen)

    pygame.display.update()


while True:

    clock.tick(15)

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_SPACE or event.key == K_UP:
                bird.bump()
                wing_sound.play()

    screen.blit(BACKGROUND, (0, 0))

    if is_off_screen(pipe_group.sprites()[0]):
        for _ in range(NUM_SECTIONS):
            pipe_group.remove(pipe_group.sprites()[0])
        for pipe in get_random_pipes(SCREEN_WIDTH * 2):
            pipe_group.add(pipe)
    
    for pipe in pipe_group:
        if not pipe.passed and pipe.rect.right < bird.rect.left: #this checks if the pipe.passed function in the pipe class still reads false
            for p in pipe_group:
                if p.rect.x == pipe.rect.x: #this loop makes sure that the passed switch is only flipped once, as the bird passes all pipe parts at the same time (since their x position is equal)
                    p.passed = True #this states that if we pass the x position of the pipe that we have passed the pipe
            bird.change_colour() #this calls for the bird to change colour since we've passed the pipe
            score += 1 # updates score

    bird_group.update()
    pipe_group.update()

    bird_group.draw(screen)
    pipe_group.draw(screen)

    # create score as text
    score_surface = font.render(str(score), True, (255, 255, 255))
    # Draw score counter centered near the top (y = 50)
    screen.blit(score_surface, (SCREEN_WIDTH // 2 - score_surface.get_width() // 2, 50))
    
    pygame.display.update()

    # Map string colors to your column index numbers (0 to 4)
    color_map = {"yellow": 0, "orange": 1, "green": 2, "blue": 3, "purple": 4}
    bird_color_index = color_map.get(bird.colour, -1)
    
    # Check floor collision or non-matching pipe collision
    pipes_hit = pygame.sprite.spritecollide(bird, pipe_group, False, pygame.sprite.collide_mask)
    collision_detected = bird.rect.bottom >= SCREEN_HEIGHT
    
    for pipe_hit in pipes_hit:
        # Trigger game over if ANY touched pipe section doesn't match the bird's color
        if pipe_hit.color_index != bird_color_index:
            collision_detected = True
            break
    
    if collision_detected:
        hit_sound.play()
        time.sleep(1)
        break
