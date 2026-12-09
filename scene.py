import pygame

class Background():
    def __init__(self, size, ts, player):
        self.size = size      # screen size
        self.ts = ts          # tilesize
        self.player = player  # bring in our shadow warrior
        
        fp_back = r"AI PNGs\myback.jpg"        # define the file paths of the images        
#       fp2 = r"AI PNGs\myback2.jpg"
        og_image_back = pygame.image.load(fp_back)  # load my image
#       og_image2 = pygame.image.load(fp2)
        self.image_back = pygame.transform.scale_by(og_image_back, .45)
#       self.image2 = pygame.transform.scale_by(og_image2, .45)
        self.scroll = 0
        self.base_v_scroll = 4     # starting speed
        self.v_scroll = self.base_v_scroll
        self.max_v_scroll = 10     # max speed cap. any faster would be crazy
        self.accel = 0.0015        # speeds up as the level goes
        self.bg_width = self.image_back.get_width()
        self.offset_y = (self.size[1] // 2) - int(self.player.y) + 90
        
    def update(self):
        '''scroll speed increases as you play and camera offset work with Shadow rect'''
        # scroll speed keeps getting faster until hitting the max at 10
        if self.v_scroll < self.max_v_scroll:
            self.v_scroll += self.accel
        self.scroll -= self.v_scroll       
        if self.scroll <= -self.bg_width:
            self.scroll += self.bg_width
        # get offset
        self.offset_y = ((self.size[1] // 2) - self.player.rect.centery + 90)
        
    def draw(self, screen):
        '''blit our scrolling background'''
        # blit the background shifted by that offset
        screen.blit(self.image_back, (self.scroll, self.offset_y))
        screen.blit(self.image_back, (self.scroll + self.bg_width, self.offset_y))