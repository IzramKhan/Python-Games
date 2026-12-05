import pygame
import time
import random

# initializing font module to use font to render time
pygame.font.init()

# window
WIDTH, HEIGHT = 600, 650
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

# name at top of the window
pygame.display.set_caption('Space Dodge')

# loading background image
# if an image is small we can use .transform(img, (width, height)) to scale it
BG = pygame.transform.scale(pygame.image.load('bg.jpg'), (WIDTH, HEIGHT))

PLAYER_WIDTH = 25
PLAYER_HEIGHT = 45
PLAYER_VELOCITY = 6

STAR_WIDTH = 14
STAR_HEIGHT = 28
STAR_VELOCITY = 3

# creating a font object
FONT = pygame.font.SysFont('times new roman', 30)

def draw(player, elapsed_time, stars):
    
    # draw backaround
    WIN.blit(BG, (0, 0))
    
    # render text on pygame window
    time_text = FONT.render(f'Time: {round(elapsed_time)}s', 1, 'white')
    
    # draw the text
    WIN.blit(time_text, (10, 10))
    
    # draw an object that is controlled by player 
    pygame.draw.polygon(WIN, 'green', [
    (player.centerx, player.top),
    (player.left, player.bottom),
    (player.right, player.bottom)
    ])
    
    # draw projectiles
    for star in stars:
        pygame.draw.ellipse(WIN, 'orange', star)
    
    # update the pygame window
    pygame.display.update()
    
def main():
    
    run = True
    
    # creating an object is controlled by the player on pygame window
    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
  
    # to make sure the object doesn't move really fast
    # and it moves with equal speed on each system
    # we need to set up a clock
    clock = pygame.time.Clock()
    
    # keeping track of time
    start_time = time.time()
    elapsed_time = 0
    
    # projectiles
    star_add_increment = 2000
    star_count = 0
    stars = []
    hit = False
    
    while run:
        # count how many mili seconds has passed since last clock tick
        star_count += clock.tick(60)
        elapsed_time = time.time() - start_time
        
        # when 2000 miliseconds (2 seconds) has passed 
        if star_count > star_add_increment:
            # chose x-value for projectile on screen randomly
            star_x = random.randint(0, WIDTH - STAR_WIDTH)
            star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
            stars.append(star)
            
            # decreasing star_add_increment a bit so stars generates more quickly as time passes
            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0
            
        # if user presses x close the window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
            
        keys = pygame.key.get_pressed()
        # if a user presses left arrow key move left, moving left means reduing x-value
        # if a user presses right arrowy key move right, moving right means increasing x-value
        # do above two operations by keeping y-value constant
        # second condition with 'and' is putting guard 
        # so player cannot get out of the screen
        if keys[pygame.K_LEFT] and player.x - PLAYER_VELOCITY >= 0:
            player.x -= PLAYER_VELOCITY
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VELOCITY + player.width <= WIDTH:
            player.x += PLAYER_VELOCITY
            
        for star in stars[:]:
            star.y += STAR_VELOCITY
            # if star is out of screen remove it, because it is waste of resources
            if star.y > HEIGHT:
                stars.remove(star)
            # only check the collision when both the star and player are on same y level
            # if they are not on the same y-level there is no point in checking collision 
            elif star.y + star.height >= player.y and star.inflate(-8, -8).colliderect(player.inflate(-10, -10)):
                stars.remove(star)
                hit = True
                break
        
        # if collosion has occured display lost msg and close the pygame window
        if hit:
            lost_text = FONT.render('You Lost!', 1, 'white')
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update() 
            pygame.time.delay(3000)
            break

        # calling draw() on ever single frame
        draw(player, elapsed_time, stars)
            
    # close the pygame window
    pygame.quit()
    
if __name__ == '__main__':
    main()
