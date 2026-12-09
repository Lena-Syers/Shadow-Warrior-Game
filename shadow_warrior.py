import pygame

class Shadow(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        # player position
        self.x = x
        self.y = y
        self.ground_y = y
        # saved initial position for reset
        self.start_x = x
        self.start_y = y
        # file paths
        self.fp_front = r"AI PNGs\lvl1_front.png"
        self.fp_s1 = r"AI PNGs\lvl1_s1.png"
        self.fp_s2 = r"AI PNGs\lvl1_s2.png"
        self.fp_s3 = r"AI PNGs\lvl1_s3.png"
        self.fp_j_s1 = r"AI PNGs\jumps\lvl1_jump_s1.png"
        self.fp_j_s2 = r"AI PNGs\jumps\lvl1_jump_s2.png"
        self.fp_j_s3 = r"AI PNGs\jumps\lvl1_jump_s3.png"
        # load the images
        self.og_front = pygame.image.load(self.fp_front).convert_alpha()
        self.og_s1 = pygame.image.load(self.fp_s1).convert_alpha()
        self.og_s2 = pygame.image.load(self.fp_s2).convert_alpha()
        self.og_s3 = pygame.image.load(self.fp_s3).convert_alpha()
        self.og_j_s1 = pygame.image.load(self.fp_j_s1).convert_alpha()
        self.og_j_s2 = pygame.image.load(self.fp_j_s2).convert_alpha()
        self.og_j_s3 = pygame.image.load(self.fp_j_s3).convert_alpha()
        # scale the images
        self.front = pygame.transform.scale_by(self.og_front, .14)
        self.step1 = pygame.transform.scale_by(self.og_s1, .14)
        self.step2 = pygame.transform.scale_by(self.og_s2, .14)
        self.step3 = pygame.transform.scale_by(self.og_s3, .14)
        self.rect = self.front.get_rect(center=(self.x, self.y)) # rect
        self.j_s1 = pygame.transform.scale_by(self.og_j_s1, .14)
        self.j_s2 = pygame.transform.scale_by(self.og_j_s2, .14)
        self.j_s3 = pygame.transform.scale_by(self.og_j_s3, .14)
        self.images = [self.step1, self.step2, self.step3] # walking frames list
        self.j_images = [self.j_s1, self.j_s2, self.j_s3]  # jumping frames list
        
        # had to cut out the masks for every instance of the walking and jumping
        self.front_mask = pygame.mask.from_surface(self.front)
        self.walk_masks = [pygame.mask.from_surface(img) for img in self.images]
        self.jump_masks = [pygame.mask.from_surface(img) for img in self.j_images]
        
        self.image_idx = 0
        self.j_image_idx = 0
        
        # walking parameters
        self.walk_delta = 200 # ms
        self.walk_time = 0
        #jumping parameters
        self.jump_delta = 150
        self.jump_time = 0
        self.is_jumping = False  # this will be our made up jump function
        self.vx = 0
        self.vy = 0
        self.ds = .1
        self.gravity = .2     # originally should be .3 (gravity constant)
        
        self.image = self.front  # this is frame 1
        self.rect = self.front.get_rect(center=(self.x, self.y))
        
        
    def update(self):
        ''' animation on jump and physics'''
        if self.is_jumping:
            self.vy += self.gravity
            self.y += self.vy
            
            t_now = pygame.time.get_ticks() 
            if t_now - self.jump_time > self.jump_delta:    
                self.jump_time = t_now
                self.image = self.j_images[self.j_image_idx]
                self.mask = self.jump_masks[self.j_image_idx]
                self.j_image_idx +=1
                self.j_image_idx = self.j_image_idx % len(self.j_images)
                if self.j_image_idx > len(self.j_images):
                    self.j_image_idx = len(self.j_images) - 1
             
            if self.y >= self.ground_y:
                self.y = self.ground_y
                self.vy = 0
                self.j_image_idx = 0
                self.is_jumping = False
                
                self.image_idx = 0
                self.image = self.images[self.image_idx]
                self.mask = self.walk_masks[self.image_idx]
                self.walk_time = pygame.time.get_ticks()
        
        else:
            self.x += self.vx
        
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))
        print(f"Shadow Warrior: {self.x}, {self.y}")
         
    def update_image(self):
        if not self.is_jumping:
            t_now = pygame.time.get_ticks()
            if t_now - self.walk_time > self.walk_delta:
                self.walk_time = t_now
                self.image_idx +=1
                self.image_idx = self.image_idx % len(self.images)
                self.image = self.images[self.image_idx]
                self.mask = self.walk_masks[self.image_idx]
    
    def sync_rect(self, offset_y):
        '''check rect based off camera offset'''
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y + offset_y)))
    
    def check_keys(self, e):
        '''jump function'''
        if e.type == pygame.KEYDOWN:
#           if e.key == pygame.K_RIGHT:
#               print("RIGHT ARROW")
#               self.vx += self.ds
#           if e.key == pygame.K_LEFT:
#               print("LEFT ARROW")
#               self.vx = 0
            # jump key
            if e.key == pygame.K_UP:
                if not self.is_jumping:
                    print("JUMP!")
                    self.is_jumping = True
                    self.vy = -5
                    self.jump_time = pygame.time.get_ticks()
                    self.j_image_idx = 0
                    if self.j_images:
                        self.image = self.j_images[0]
                        self.mask = self.jump_masks[0] # getting the masks for the rect later
                        
    def reset(self):
        '''new life function'''
        self.x = self.start_x
        self.y = self.start_y
        self.vx = 0
        self.vy = 0
        self.is_jumping = False
        self.image_idx = 0
        self.j_image_idx = 0
        self.image = self.front
        self.rect = self.image.get_rect(center=(self.x, self.y))
        
       
    def draw(self, screen, offset_y=0):
        '''put our boy on the screen'''
        self.sync_rect(offset_y)
        screen.blit(self.image, self.rect)
        