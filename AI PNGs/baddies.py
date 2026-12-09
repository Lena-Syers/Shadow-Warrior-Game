import pygame
from random import randint

class Spike(pygame.sprite.Sprite):
    def __init__(self, x, ground_bottom_y, screen_width):
        pygame.sprite.Sprite.__init__(self)
        fp_spike = r"AI PNGs\spike_ball.png"
        og_image_spike = pygame.image.load(fp_spike).convert_alpha()  # load my image
        self.image = pygame.transform.scale_by(og_image_spike, .04)
        
        # my image has transparent padding so we need to find where the transparent pixels are
        pixel_bounds = self.image.get_bounding_rect()
        
        # Shrink around the center of the actual pixels (e.g., 50% of pixel width/height)
        shrink_x = int(pixel_bounds.width * 0.5)
        shrink_y = int(pixel_bounds.height * 0.5)
        self.local_hitbox = pixel_bounds.inflate(-shrink_x, -shrink_y)
        self.local_hitbox.center = pixel_bounds.center

        # remake the mask for the smaller pixels image
        self.mask = pygame.Mask(self.local_hitbox.size, fill=True)
        
        # spike position
        self.x = x
        self.base_y = ground_bottom_y
        self.screen_width = screen_width
        self.passed = False  # check if Shadow has cleared a spike
        self.image_rect = self.image.get_rect(midbottom=(self.x, self.base_y))
        self.rect = self.image_rect.copy()
        
    def update(self, v_scroll, offset_y, spikes_group):
        '''make gap widths always jumpable'''
        self.x -= v_scroll
        # having an issue with the spike distances being un-jumpable - here's the fix
        if self.x < -self.image_rect.width:
            furthest_x = self.screen_width
            
            # check every spike to find the biggest x value
            for spike in spikes_group:
                if spike.x > furthest_x:
                    furthest_x = spike.x
                
            # the makeable gap distance needs to change based on current speed
            speed_factor = v_scroll / 4
            min_gap = int(240 * speed_factor)
            max_gap = int(480 * speed_factor)            
            self.x = furthest_x + randint(min_gap, max_gap)
            self.passed = False  # score the wrapped again
            
            # add distance so the jump is makeable
            self.x = furthest_x + randint(240, 480)
            
        # Position the full visual image
        self.image_rect.midbottom = (int(self.x), int(self.base_y + offset_y))

        # put self.rect at the actual center of pixels
        self.rect.size = self.local_hitbox.size
        self.rect.topleft = (
            self.image_rect.left + self.local_hitbox.left,
            self.image_rect.top + self.local_hitbox.top,
            )
        
    def draw(self, screen):
        screen.blit(self.image, self.image_rect)

