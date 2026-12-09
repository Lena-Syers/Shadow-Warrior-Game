import pygame
from scene import Background
from shadow_warrior import Shadow
from baddies import Spike
from random import randint

TS = 64
SIZE = (TS*12, TS*8)
GROUND_Y = 415   # ground level

pygame.init()
pygame.mixer.init()

# Load and play looping background music
pygame.mixer.music.load(r"Chainsaw Man Opening - KICK BACK_full.mp3")  # mp3 file path
pygame.mixer.music.play(-1)                     # -1 = loop indefinitely

clock = pygame.time.Clock()
screen = pygame.display.set_mode(SIZE)
font = pygame.font.SysFont(None, 42)
big_font = pygame.font.SysFont(None, 72)

# make shadow warrior and background (including spikes)
shadow = Shadow(190, 362)
bg = Background(SIZE, TS, shadow)    # call Background class
spikes = pygame.sprite.Group()

# set initial counts
lives = 2
score = 0
high_score = 0
game_over = False

# make a reset function
def reset_level():
    global score
    score = 0
    shadow.reset()
    bg.scroll = 0
    bg.v_scroll = bg.base_v_scroll  # reset speed back to 4
    bg.update()  # initial offset_y
    spikes.empty()
    # spawn the spikes in front of Shadow
    ground_bottom = shadow.rect.bottom
    for i in range(5):
        start_x = SIZE[0] + (i * 350) + randint(0, 150)
        spikes.add(Spike(start_x, ground_bottom+10, SIZE[0]))  

# first run here we go
reset_level()

running = 1
while running:
    clock.tick(60)   
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = False
        if not game_over:
            shadow.check_keys(e)
        else:
            # Now we get started
            if e.type == pygame.KEYDOWN and e.key == pygame.K_r:
                lives = 2
                game_over = False
                reset_level()
    
    if not game_over:
        # update everything
        shadow.update()
        shadow.update_image()
        bg.update()
        shadow.walk_delta = int(200 * (4 / bg.v_scroll)) # make the running animation get faster
        shadow.sync_rect(bg.offset_y)  # shadows rect works with camera offset before checking for sprite collision
        spikes.update(bg.v_scroll, bg.offset_y, spikes)
        
        # count each spike once Shadow clears it
        for spike in spikes:
            if not spike.passed and spike.rect.right < shadow.rect.left:
                spike.passed = True
                score += 1
                if score > high_score:
                    high_score = score
                    
        # check for collision
        if pygame.sprite.spritecollide(shadow, spikes, False, pygame.sprite.collide_mask):
            lives -= 1
            if lives > 0:
                pygame.time.delay(500)
                # restart on next life
                reset_level()
            else:
                game_over = True # no lives left
                
    # Draw everything
    bg.draw(screen)
    for spike in spikes:
        spike.draw(screen)
    shadow.draw(screen, bg.offset_y)
    
    # draw lives-counter, spikes cleared score, and high score on top-right
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    high_text = font.render(f"Best: {high_score}", True, (255, 215, 0))
    screen.blit(lives_text, (20, 20))
    screen.blit(score_text, score_text.get_rect(topright=(SIZE[0] - 20, 20)))
    screen.blit(high_text, high_text.get_rect(topright=(SIZE[0] - 20, 58)))
    
    # show game-over screen
    if game_over:
        over_text = big_font.render("GAME OVER - Press R", True, (255, 50, 50))
        over_rect = over_text.get_rect(center=(SIZE[0] // 2, SIZE[1] // 2))
        screen.blit(over_text, over_rect)
        
    # flip the screen
    pygame.display.flip()

pygame.quit()