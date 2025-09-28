import pygame
import sys
import random
import os
import math
class Data:
    def __init__(self,game):
        self.game=game
        self.init_constants()
        self.load_images()
        self.prepare_frame()
        self.generate_floor()
        self.game_sounds()
        self.game_text()
        self.game_buttons()
    def init_constants(self):
        self.res=(1280,720)
        self.f_width=32
        self.f_height=32
        self.n_idle=8
        self.n_walk=4
        self.n_walkup=2
        self.n_walkdown=2
        self.walk_delay=10
        self.idle_delay=10
        self.grass=(0,200,0)
        self.red=(255,0,0)
        self.fade_factor=0
        self.fade_check=0
        self.fade_f=0
        self.fade_duration=1/(90*60*10) #4 minutes day 4 minutes night
        self.played=0
        self.idle_index=0
        self.played_rev=0
        self.fire_off_index=0
        self.fire_frame=0
    def frame_loader(self,n,image,f_width=32,f_height=32):
        frames=[]
        for i in range(n):
            rect = pygame.Rect(i * f_width, 0, f_width, f_height)
            frames.append(image.subsurface(rect))
        return frames
    def load_images(self):
        #campfire
        self.inventory=pygame.image.load(self.resources("assets","Misc","inv.png"))
        self.fire_on = pygame.image.load(self.resources("assets", "Env", "Fire_on.png")).convert_alpha()
        self.fire_off = pygame.image.load(self.resources("assets", "Env", "Fire_off.png")).convert_alpha()
        self.fire_start = pygame.image.load(self.resources("assets", "Env", "Fire_start.png")).convert_alpha()
        #walking
        self.walk_right = pygame.image.load(self.resources("assets", "Player", "walk_right.png"))
        self.walk_left = pygame.image.load(self.resources("assets", "Player", "left_walk.png"))
        self.idle = pygame.image.load(self.resources("assets", "Player", "IdleMain.png"))
        self.walkdown = pygame.image.load(self.resources("assets", "Player", "walk.png"))
        self.walkup = pygame.image.load(self.resources("assets", "Player", "top_walk.png"))
        self.walk_right_torch = pygame.image.load(self.resources("assets", "Player", "walk_right_torch_only.png"))
        self.walk_left_torch=pygame.image.load(self.resources("assets", "Player", "left_walk_torch.png"))
        self.walk_right_sword=pygame.image.load(self.resources("assets", "Player", "walk_right_sword.png"))
        self.walk_right_sword_torch=pygame.image.load(self.resources("assets", "Player", "walk_right_swordTorch.png"))
        self.walk_left_sword=pygame.image.load(self.resources("assets", "Player", "left_walk_sword.png"))
        self.walk_left_sword_torch=pygame.image.load(self.resources("assets", "Player", "left_walk_swordTorch.png"))
        self.idle_sword=pygame.image.load(self.resources("assets", "Player", "idle_sword.png"))
        self.idle_torch=pygame.image.load(self.resources("assets", "Player", "idle_torch.png"))
        self.idle_sword_torch=pygame.image.load(self.resources("assets", "Player", "idle_torchsword.png"))
        self.top_walk_sword=pygame.image.load(self.resources("assets", "Player", "top_walk_sword.png"))
        self.top_walk_torch=pygame.image.load(self.resources("assets", "Player", "top_walk_torch.png"))
        self.top_walk_sword_torch=pygame.image.load(self.resources("assets", "Player", "top_walk_torchSword.png"))
        self.walk_sword=pygame.image.load(self.resources("assets", "Player", "walk_Sword.png"))
        self.walk_torch=pygame.image.load(self.resources("assets", "Player", "walk_torch.png"))
        self.walk_sword_torch=pygame.image.load(self.resources("assets", "Player", "walk_torchSword.png"))
        self.sword_swing=pygame.image.load(self.resources("assets", "Player", "swing.png"))
        self.sword_swing_left=pygame.image.load(self.resources("assets", "Player", "swing_left.png"))
        self.sword_out=pygame.image.load(self.resources("assets", "Player", "swordout.png"))
        self.sword_out_torch=pygame.image.load(self.resources("assets", "Player", "sword_out_torch.png"))
        self.torch_out=pygame.image.load(self.resources("assets", "Player", "torch_out.png"))
        self.torch_swing=pygame.image.load(self.resources("assets", "Player", "torch_swing.png"))
        self.torch_swing_left=pygame.image.load(self.resources("assets", "Player", "torch_swing_left.png"))

        #trees
        self.fallen_apple = pygame.image.load(self.resources("assets", "Env", "apple_ground.png")).convert_alpha()
        self.flip_apple = pygame.image.load(self.resources("assets", "Env", "apple_ground_flip.png")).convert_alpha()
        self.apple_tree = pygame.image.load(self.resources("assets", "Env", "Apple_tree.png")).convert_alpha()
        self.tree = pygame.image.load(self.resources("assets", "Env", "Tree.png")).convert_alpha()
        self.shadow=pygame.image.load(self.resources("assets", "Env", "Shadow.png"))
        self.tree_s=pygame.image.load(self.resources("assets", "Env", "Tree.png")).convert_alpha()
        self.tree_s.fill((50,70,50,150),special_flags=pygame.BLEND_RGBA_MULT)
        self.shadow.fill((50,70,50,150),special_flags=pygame.BLEND_RGBA_MULT)
        #misc
        self.HP=pygame.image.load(self.resources("assets","Misc","HP.png"))
        self.audio_play=pygame.image.load(self.resources("assets","Misc","Play.png"))
        self.audio_mute = pygame.image.load(self.resources("assets", "Misc", "Mute.png"))
        #enemy
        self.enemyFrame=pygame.image.load(self.resources("assets","Enemy","Enemy.png"))
        self.enemyAFrame = pygame.image.load(self.resources("assets", "Enemy", "Eattack.png"))
        self.plantEnemy_left=pygame.image.load(self.resources("assets","Enemy","ELEFT.png"))
        self.plantEnemy_right = pygame.image.load(self.resources("assets", "Enemy", "ERIGHT.png"))
        self.plantEnemy_left_attack = pygame.image.load(self.resources("assets", "Enemy", "L_ATK.png"))
        self.plantEnemy_right_attack = pygame.image.load(self.resources("assets", "Enemy", "R_ATK.png"))

        self.tile_ground=pygame.image.load(self.resources("assets", "Env", "new_ground.png")).convert()
        self.sword = pygame.image.load(self.resources("assets", "Env", "Sword_animated.png")).convert_alpha()
        self.cursor = pygame.image.load(self.resources("assets", "Env", "cursor.png")).convert_alpha()
        self.menu= pygame.image.load(self.resources("assets","Menu","Menu.png"))
    def prepare_frame(self):
        #fire animations
        self.fire_on_frames=self.frame_loader(4,self.fire_on)
        self.fire_play=self.frame_loader(5,self.fire_start)
        #walking
        self.left_walk=self.frame_loader(self.n_walk,self.walk_left)
        self.right_walk=self.frame_loader(self.n_walk,self.walk_right)
        self.walkdown_frames=self.frame_loader(self.n_walkdown,self.walkdown)
        self.walkup_frames=self.frame_loader(self.n_walkup,self.walkup)
        self.idle_frame=self.frame_loader(self.n_idle,self.idle)
        self.idle_frame_torch=self.frame_loader(self.n_idle,self.idle_torch)
        self.idle_frame_sword=self.frame_loader(self.n_idle,self.idle_sword)
        self.idle_frame_torch_sword=self.frame_loader(self.n_idle,self.idle_sword_torch)
        self.walk_torch_frame=self.frame_loader(2,self.walk_torch)
        self.walk_sword_frame=self.frame_loader(2,self.walk_sword)
        self.walk_sword_torch_frame=self.frame_loader(2,self.walk_sword_torch)
        self.walk_right_torch_frame=self.frame_loader(self.n_walk,self.walk_right_torch)
        self.walk_left_torch_frame=self.frame_loader(self.n_walk,self.walk_left_torch)
        self.walk_right_sword_frame=self.frame_loader(self.n_walk,self.walk_right_sword)
        self.walk_left_sword_frame=self.frame_loader(self.n_walk,self.walk_left_sword)
        self.walk_right_sword_torch_frame=self.frame_loader(self.n_walk,self.walk_right_sword_torch)
        self.walk_left_sword_torch_frame=self.frame_loader(self.n_walk,self.walk_left_sword_torch)
        self.walk_top_sword_frame=self.frame_loader(2,self.top_walk_sword)
        self.walk_top_torch_frame = self.frame_loader(2, self.top_walk_torch)
        self.walk_top_sword_torch_frame = self.frame_loader(2, self.top_walk_sword_torch)
        #enemy animations
        self.enemyattacks = self.frame_loader(2,self.enemyAFrame)
        self.enemyframe = self.frame_loader(6,self.enemyFrame)
        self.ELEFT=self.frame_loader(4,self.plantEnemy_left)
        self.ERIGHT = self.frame_loader(4, self.plantEnemy_right)
        self.L_ATK = self.frame_loader(2, self.plantEnemy_left_attack)
        self.R_ATK   = self.frame_loader(2, self.plantEnemy_right_attack)
        # sword animation
        self.sword_frame=self.frame_loader(3,self.sword)
        self.sword_swing_frame=self.frame_loader(3,self.sword_swing)
        self.sword_swing_left_frame=self.frame_loader(3,self.sword_swing_left)
        self.torch_swing_frame=self.frame_loader(3,self.torch_swing)
        self.torch_swing_left_frame=self.frame_loader(3,self.torch_swing_left)
        self.inv=self.frame_loader(4,self.inventory,1280,720)
        #tiles generation
        self.tiles=self.frame_loader(13,self.tile_ground)
    def resources(self,*paths):
        if hasattr(sys, '_MEIPASS'):
            base_path=sys._MEIPASS
        else:
            base_path=os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base_path,*paths)
    def fade(self,overlay):
        self.fade_check += 1
        if self.fade_f == 1:
            if self.fade_factor < 1:
                self.fade_factor += self.fade_duration
                self.fade_factor = min(self.fade_factor, 1)
            else:
                self.fade_f = 0
                self.played = 0
                self.fire_off_index = 0
        else:
            if self.fade_factor > 0:
                self.fade_factor -= self.fade_duration
                self.fade_factor = max(self.fade_factor, 0)
            else:
                self.fade_f = 1
                self.played_rev = 0
                self.fire_off_index = 0
                self.fire_frame = 0
        alpha = int(self.fade_factor * 200)
        overlay.fill((0, 0, 0, alpha))
        return self.fade_factor,overlay
    def generate_floor(self):
        width,height=self.res
        tile_map=[]
        width=width//self.f_width
        height=height//self.f_height
        for i in range(height):
            temp=[]
            for j in range(width):
                tile=random.choice(self.tiles)
                temp.append(tile)
            tile_map.append(temp)
        self.tile_map=tile_map
    def game_text(self):
        self.bigfont=pygame.font.SysFont("sans-serif",150)
        self.smallfont=pygame.font.SysFont("sans-serif",50)
    def game_buttons(self):
        pass
    def generate_trees(self,screen):
        width, height = screen.get_size()
        tree_size = 138
        i = 0
        tree=self.tree
        apple_tree=self.apple_tree
        for x in range(-50, width, tree_size - 50):
            i += 1
            if i % 3 != 0 and i % 5 != 2:
                screen.blit(tree, (x + 40, -20))
                screen.blit(tree, (x, -10))
            else:
                screen.blit(apple_tree, (x + 40, -20))
                screen.blit(apple_tree, (x, -10))
        i = 1
        for x in range(-50, height, tree_size - 60):
            i += 1
            if i % 3 != 0 and i % 5 != 2:
                screen.blit(tree, (-50, x))
            else:
                screen.blit(apple_tree, (-50, x))
        i = 1
        for x in range(-50, height, tree_size - 60):
            i += 1
            if i % 3 != 0 and i % 5 != 2:
                screen.blit(tree, (width - tree_size + 50, x))
            else:
                screen.blit(apple_tree, (width - tree_size + 50, x))
        i = 2
        for x in range(-50, width, tree_size - 50):
            i += 1
            if i % 3 != 0 and i % 5 != 2:
                screen.blit(tree, (x + 40, height - tree_size + 10))
                screen.blit(tree, (x, height - tree_size + 30))
            elif i % 5 == 2:
                screen.blit(apple_tree, (x + 40, height - tree_size + 10))
                screen.blit(tree, (x, height - tree_size + 30))
            else:
                screen.blit(tree, (x + 40, height - tree_size + 10))
                screen.blit(apple_tree, (x, height - tree_size + 30))
    def blit_shadow_trees(self,screen):
        width, height = screen.get_size()
        tree_size = 138
        for x in range(-50, width, tree_size - 50):
            screen.blit(self.shadow, (x + 20, 40))
            screen.blit(self.shadow, (x + 30, 30))
        for x in range(-50, height, tree_size - 60):
            screen.blit(self.tree_s, (-30, x + 30))
            screen.blit(self.tree_s, (-30, x + 10))
        for x in range(-50, width, tree_size - 50):
            screen.blit(self.tree_s, (x + 50, height - tree_size + 10))
            screen.blit(self.tree_s, (x + 10, height - tree_size + 50))
    def game_sounds(self):
        pass
class Game:
    def __init__(self):
        #pygame.init()
        #pygame.mixer.init()

        self.screen = pygame.display.set_mode((1280,720))
        self.data=Data(self)
        self.overlay=pygame.Surface(self.screen.get_size()).convert_alpha()
        self.transparent_screen=pygame.Surface(self.screen.get_size()).convert_alpha()
        pygame.display.set_caption("My RPG")
        self.character=Character(self.screen,self.data)
        self.clock=pygame.time.Clock()
        pygame.mouse.set_visible(False)
        self.cursor=self.data.cursor
        self.fade=0
        self.pauseFix=0
        self.enemy=[]
        self.max_enemy=6
        self.game_state="menu"
        self.play_area=self.character.play_area
        self.night_multiplier=1
        self.night_event_triggered=False
        self.night_event_timer=0
        self.night_event_duration=120
        self.radius=0
        self.running=True
        self.flicker=0
        self.countFlicker=0
        self.flickDuration=60
        self.music_list=['ambient.mp3','ambient_2.mp3','ambient_3.mp3','hit.mp3','night_ambient.mp3','sword-slash.mp3']
        self.music=""
        self.audio=self.data.audio_play
        self.play_music("ambient_2.mp3")
        self.hp_timer=0
        self.current_music=self.music
        self.hp_item_exists = False
        self.hp_item=pygame.rect.Rect(1200,600,50,50)
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
    def handle_events(self):
        global muted
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                self.running=False
            elif event.type==pygame.KEYDOWN:
                if event.key==pygame.K_p:
                    if self.game_state=="running":
                        self.game_state="paused"
                    elif self.game_state=="paused":
                        self.game_state="running"
                        self.pauseFix=0
                if event.key==pygame.K_e and self.game_state=="running":
                    self.character.player_mode()
                elif event.key==pygame.K_f and self.game_state=="running":
                    self.character.player_torch()
            if self.game_state=="menu":
                if event.type==pygame.MOUSEBUTTONDOWN:
                    if event.button==1:

                        if self.play_button.collidepoint(mouse_pos):
                            self.game_state="running"
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            if event.type==pygame.MOUSEBUTTONDOWN:
                if event.button==1:
                    if self.audio_play_button.collidepoint(mouse_pos):
                        muted = not muted
                        if muted:
                            self.audio = self.data.audio_mute
                        else:
                            self.audio = self.data.audio_play
    def update(self):
        night_threshold=0.7
        self.hp_timer += 1
        if self.fade>night_threshold:
            if not self.night_event_triggered:
                x=random.random()
                if x<=0.10:
                    self.night_event_triggered=True
                    self.night_multiplier=3
                    self.play_music("ambient_3.mp3")
                else:
                    self.night_event_triggered=True
                    self.play_music("ambient.mp3")
        else:
            if self.night_event_triggered:
                self.night_event_triggered=False
                self.night_multiplier=1
                self.play_music("ambient_2.mp3")
        self.hp_inc()

    def draw(self):
        global reset
        global muted
        if self.game_state=="running":

            self.fade, self.overlay = self.data.fade(self.overlay)
            for y,row in enumerate(self.data.tile_map):
                for x,tile in enumerate(row):
                    self.screen.blit(tile,(x*self.data.f_width,y*self.data.f_height))
            #spawn enemies to fight
            while len(self.enemy)<self.max_enemy*self.night_multiplier:
                spawn_x=random.randint(0,len(self.data.tile_map)*self.data.f_width)
                spawn_y=random.randint(0,len(self.data.tile_map)*self.data.f_height)
                enemy=Enmy(spawn_x,spawn_y,self.screen,self.data.f_width,self.play_area,self.character,[self.data.ELEFT,self.data.L_ATK,self.data.ERIGHT,self.data.R_ATK])
                if self.night_event_triggered:
                    enemy.hp=50
                self.enemy.append(enemy)
            for enemy in self.enemy:
                enemy.move(self.fade)
                enemy.draw()
                if self.character.player.colliderect(enemy.rect) and self.character.swinging and (self.character.mode=="sword" or self.character.mode=="both"):
                    enemy.hp-=1
                    if enemy.hp<=0:
                        self.enemy.remove(enemy)
            self.data.blit_shadow_trees(self.screen)
            self.data.generate_trees(self.screen)
            self.character.blit_player()
            if self.character.mode in ["torch", "both"] and self.fade>0.3:
                px,py=self.character.player.center
                if self.radius<90:
                    self.radius+=20
                randflicker_range=5
                if self.countFlicker >= self.flickDuration:
                    self.countFlicker=0
                    self.flicker=random.randint(-randflicker_range,randflicker_range)
                self.countFlicker+=1
                rad=self.radius + self.flicker
                pygame.draw.circle(self.overlay, (0, 0, 0, 0), (px, py), rad)
                pygame.draw.circle(self.overlay, (150, 150, 0, 30), (px, py), rad/1.5)
                pygame.draw.circle(self.overlay,(200,200,0,50),(px,py),rad/3)
            #self.fade,self.overlay=self.data.fade(self.overlay)
            else:
                self.radius=0
            self.screen.blit(self.overlay,(0,0))
            if self.character.hp<=0:
                self.game_state="game_over"
            else:
                self.draw_hp(20,650,200,20,self.character.hp,500)
            '''self.audio_play_button = pygame.rect.Rect(1280 - 150, 620, 100, 50)
            x, y = self.audio_play_button.x, self.audio_play_button.y
            self.screen.blit(self.audio, (x, y))
            if self.music=="" and not muted:
                self.play_music(self.current_music)'''
            self.draw_hp_item()
            if self.hp_item.colliderect(self.character.player):
                self.hp_item_exists=False
                self.character.hp = self.character.hp+10 if self.character.hp+50<=500 else 500
                self.hp_item_timer=0
            
        #game on menu screen
        elif self.game_state=="menu":
            zoom=2
            self.screen.fill((255,255,255))
            self.screen.blit(self.data.menu,(0,0))
            text_title=self.data.bigfont.render("My RPG Game",True,(0,0,0))
            text_border=pygame.font.SysFont("sans-serif",147)
            text=text_border.render("My RPG Game",True,(255,255,255))
            play_next=self.data.smallfont.render("Play",True,(0,0,0))
            self.screen.blit(text_title,(1280//3+50,720//4))
            self.screen.blit(text, (1280 // 3 + 50, 720 // 4))
            self.play_button = pygame.rect.Rect(1280 // 2.5 - 15, 720 // 2 +2 , 100, 50)
            mouse_pos=pygame.mouse.get_pos()
            mouse_pressed=pygame.mouse.get_pressed()
            if self.play_button.collidepoint(mouse_pos):
                pygame.draw.rect(self.screen, (200,200,200), self.play_button)
                pygame.draw.rect(self.screen, (255, 255, 255), self.play_button,2)
            else:
                pygame.draw.rect(self.screen,(255,255,255),self.play_button)
            self.screen.blit(play_next, (1280 // 2.5, 720 // 2 + 10))
            self.audio_play_button = pygame.rect.Rect(1280 -150 , 50 , 100, 50)
            x,y=self.audio_play_button.x,self.audio_play_button.y
            self.screen.blit(self.audio,(x,y))
            self.play_music("ambient_2.mp3")

        #paused game
        elif self.game_state=="paused":
            font=pygame.font.SysFont("sans-serif",100)
            text_title=font.render("Paused",True,(255,255,255))
            play_cont=self.data.smallfont.render("Press P to resume",True,(255,255,255))
            self.screen.blit(text_title,(1280//2.5,720//2.5))
            self.screen.blit(play_cont,(1280//3+58,720//2+50))
            if self.pauseFix!=1:
                self.transparent_screen.fill((0,0,0,150))
                self.pauseFix=1
                self.screen.blit(self.transparent_screen,(0,0))
            pygame.display.update()
            return
        elif self.game_state=="game_over":
            self.screen.fill((200,200,200))
            font=pygame.font.SysFont("sans-serif",100)
            text_title=font.render("Game Over",True,(255,0,0))
            text_Shadow = font.render("Game Over", True, (100,0,0))
            self.screen.blit(text_Shadow, (5 + 1280 // 2 - text_title.get_width() // 2, 150))
            self.screen.blit(text_title,(1280//2 - text_title.get_width()//2,150))
            small_font=pygame.font.SysFont("sans-serif",40)
            self.continue_button=pygame.Rect(1280//2-200,350,130,50)
            self.quit_button=pygame.Rect(1280//2+100,350,150,50)
            continue_button_shade = pygame.Rect(1280 // 2 - 205, 345, 140, 60)
            quit_button_shade = pygame.Rect(1280 // 2 + 95, 345, 160, 60)
            pygame.draw.rect(self.screen, (0,0,0), continue_button_shade)
            pygame.draw.rect(self.screen, (0, 0, 0), quit_button_shade)
            pygame.draw.rect(self.screen, (20,140,20), self.continue_button)
            pygame.draw.rect(self.screen, (140,20,20), self.quit_button)
            continue_text=small_font.render("Menu",True,(255,255,255))
            quit_text=small_font.render("Quit",True,(255,255,255))
            self.screen.blit(continue_text,(self.continue_button.x+30,self.continue_button.y+10))
            self.screen.blit(quit_text,(self.quit_button.x+40,self.quit_button.y+10))
            mouse_pos=pygame.mouse.get_pos()
            mouse_press=pygame.mouse.get_pressed()

            if self.continue_button.collidepoint(mouse_pos) and mouse_press[0]:
                reset=True
                self.running=False
            elif self.quit_button.collidepoint(mouse_pos) and mouse_press[0]:
                reset=False
                self.running=False
        self.draw_mouse()
        pygame.display.update()
        self.clock.tick(90)
    def draw_mouse(self):
        mouse = pygame.mouse.get_pressed()
        if mouse[0] and not self.character.swinging:
            self.character.swinging = True
            self.character.swing_index = 0
            self.character.swing_timer = 0
        if self.character.swinging:
            self.character.swing_timer += 1
            if self.character.swing_timer >= self.character.swing_delay:
                self.character.swing_timer = 0
                self.character.swing_index += 1
                if self.character.swing_index >= len(self.character.sword_frame):
                    self.character.swinging = False
                    self.character.swing_index = 0
        mouse_pos = pygame.mouse.get_pos()
        if self.character.swinging:
            sword_pos = (mouse_pos[0] - self.character.sword_frame[self.character.swing_index].get_width() // 2,mouse_pos[1] - self.character.sword_frame[self.character.swing_index].get_height() // 2)
            self.screen.blit(self.character.sword_frame[self.character.swing_index], sword_pos)
            if self.character.swing_index == 1:
                sword_rect = self.character.sword_frame[self.character.swing_index].get_rect(topleft=sword_pos)
        else:
            m_x, m_y = pygame.mouse.get_pos()
            cursor_pos = (m_x - self.cursor.get_width() // 2, m_y - self.cursor.get_height() // 2)
            self.screen.blit(self.cursor, cursor_pos)
    def play_music(self,music):
        global muted
        self.current_music = music
        if muted:
            self.music=""
            pygame.mixer.music.stop()
            return
        if self.music==music:
            return
        self.music=music
        #pygame.mixer.music.fadeout(2000)
        #pygame.time.delay(1600)
        pygame.mixer.music.load(self.data.resources("assets","BG_MUSIC",music))
        pygame.mixer.music.play(-1)
    def draw_hp(self,x,y,width,height,current_hp,max_hp):
        pygame.draw.rect(self.screen,(100,100,100),(x,y,width,height))
        ratio=current_hp/max_hp
        red=int((1-ratio)*255)
        green=int(ratio*255)
        color=(red,green,0)
        pygame.draw.rect(self.screen,color,(x,y,int(width*ratio),height))
        pygame.draw.rect(self.screen,(255,255,255),(x,y,width,height),2)
    def hp_inc(self):
        if self.hp_timer>300 and not self.hp_item_exists:
            self.hp_timer=0
            randx=random.randint(200,1000)
            randy=random.randint(200,500)
            self.hp_item = pygame.rect.Rect(randx, randy, 50, 50)
            self.hp_item_exists=True
    def draw_hp_item(self):
        if self.hp_item_exists:
            #pygame.draw.rect(self.screen,(120,100,20),self.hp_item)
            self.screen.blit(self.data.HP,(self.hp_item.x,self.hp_item.y))
class Enmy:
    def __init__(self,x,y,surface,tile_size,play_area,character,Frame_Select):
        self.x=x
        self.y=y
        self.surface=surface
        self.tile_size=tile_size
        self.play_area=play_area
        self.character=character
        #speed and stuff
        self.LEFT=Frame_Select[0]
        self.L_ATK=Frame_Select[1]
        self.RIGHT = Frame_Select[2]
        self.R_ATK=Frame_Select[3]
        self.frame=self.LEFT
        self.f_index=0
        self.f_delay=0
        self.speed=1
        self.timer=0
        self.hit=pygame.mixer.Sound(self.character.data.resources("assets","BG_MUSIC","hit.mp3"))
        self.direction=random.choice(["up","down","left","right"])
        self.image=pygame.Surface((self.tile_size,self.tile_size))
        self.image.fill((255,0,0))
        self.hp=30
        self.rect=self.image.get_rect(topleft=(self.x,self.y))
    def move(self,fade):
        self.timer+=1
        dx,dy=self.character.player.x, self.character.player.y
        dist=math.hypot(self.x-dx,self.y-dy)
        if (dist<=100 or (fade>0.7 and (self.character.mode not in ["torch","both"]))) and dist>=20:
            aspeed=self.speed*1.5
            if self.x>dx:
                self.x-=aspeed
                self.direction='left'
            elif self.x<dx:
                self.x+=aspeed
                self.direction='right'
            if self.y>dy:
                self.y-=aspeed
            elif self.y<dy:
                self.y+=aspeed
        elif dist>20:
            if self.timer>=60:
                self.direction=random.choice(['up','down','left','right'])
                self.timer=0
            if self.direction=="up" and self.y-self.speed>self.play_area.top+self.tile_size:
                self.y-=self.speed
            elif self.direction=="down" and self.y+self.speed < self.play_area.bottom - self.tile_size:
                self.y+=self.speed
            elif self.direction=="left" and self.x-self.speed>self.play_area.left:
                self.x-=self.speed
            elif self.direction=="right" and self.x+self.speed<self.play_area.right - self.tile_size:
                self.x+=self.speed
            else:
                self.direction=random.choice(['up','down','left','right'])
        self.rect.topleft=(self.x,self.y)
    def draw(self):
        #self.surface.blit(self.image,(self.x,self.y))
        if self.rect.colliderect(self.character.player):
            if self.frame==self.RIGHT:
                if self.f_index>=len(self.R_ATK):
                    self.f_index=0
                self.surface.blit(self.R_ATK[self.f_index],(self.x,self.y))
                if self.f_delay>10:
                    self.f_delay=0
                    self.f_index = (self.f_index+1)%len(self.R_ATK)
            elif self.frame==self.LEFT:
                if self.f_index>=len(self.L_ATK):
                    self.f_index=0
                self.surface.blit(self.L_ATK[self.f_index],(self.x,self.y))
                if self.f_delay>10:
                    self.f_delay=0
                    self.f_index = (self.f_index+1)%len(self.L_ATK)
            self.f_delay+=1
            if self.hit.get_num_channels()==0:
                self.hit.play()
            self.character.hp-=1
        else:
            if self.direction=="right":
                self.frame=self.RIGHT
            elif self.direction=="left":
                self.frame=self.LEFT
            self.surface.blit(self.frame[self.f_index],(self.x,self.y))
            self.f_delay+=1
            if self.f_delay>=10:
                self.f_delay=0
                self.f_index = (self.f_index+1)%len(self.frame)
class Character:
    def __init__(self,screen,data):
        self.data = data
        self.game = self.data.game
        self.screen = self.game.screen
        self.swinging = False
        self.swing_index = 0
        self.swing_timer = 0
        self.swing_delay = 4
        self.swing=self.data.sword_swing_frame
        self.swing_left=self.data.sword_swing_left_frame
        self.sword_frame = data.sword_frame
        self.torch_swing=data.torch_swing_frame
        self.torch_left_swing=data.torch_swing_left_frame
        self.mode="normal"
        self.hp = 500
        self.hit = pygame.mixer.Sound(self.data.resources("assets", "BG_MUSIC", "sword-slash.mp3"))
        # Use data from Data class
        self.idle_frame = data.idle_frame
        self.idle_timer=0
        self.idle_delay=100
        self.walkup_frames = data.walkup_frames
        self.walkdown_frames = data.walkdown_frames
        self.left_walk = data.left_walk
        self.right_walk = data.right_walk
        self.walk_delay = data.walk_delay
        self.run_speed=2
        self.walk_index = 0
        self.walk_timer = 0
        self.char_index=0
        self.player = pygame.Rect(400, 300, 32, 32)  # Assuming player size is 32x32
        self.w, self.h = screen.get_size()
        #frame dict
        self.idle_frame_dict={"normal":self.data.idle_frame,"torch":self.data.idle_frame_torch,"sword":self.data.idle_frame_sword,"both":self.data.idle_frame_torch_sword}
        self.walk_up_frame_dict={"normal":self.data.walkup_frames,"torch":self.data.walk_top_torch_frame,"sword":self.data.walk_top_sword_frame,"both":self.data.walk_top_sword_torch_frame}
        self.walk_down_frame_dict = {"normal": self.data.walkdown_frames, "torch": self.data.walk_torch_frame,
                                "sword": self.data.walk_sword_frame, "both": self.data.walk_sword_torch_frame}
        self.walk_left_frame_dict = {"normal": self.data.left_walk, "torch": self.data.walk_left_torch_frame,
                                "sword": self.data.walk_left_sword_frame, "both": self.data.walk_left_sword_torch_frame}
        self.walk_right_frame_dict = {"normal": self.data.right_walk, "torch": self.data.walk_right_torch_frame,
                                "sword": self.data.walk_right_sword_frame, "both": self.data.walk_right_sword_torch_frame}
        #mode set
        self.idle=self.idle_frame_dict[self.mode]
        self.walkup = self.walk_up_frame_dict[self.mode]
        self.walkdown = self.walk_down_frame_dict[self.mode]
        self.walk_left = self.walk_left_frame_dict[self.mode]
        self.walk_right = self.walk_right_frame_dict[self.mode]
        self.modes=["normal","torch","sword","both"]
        self.mode_index=0
        self.mode_run=False
        self.x,self.y=self.data.res
        self.play_area = pygame.Rect(88, 128, self.x - 2 * 88 + 30, self.y - 2 * 128 + 10)
    def blit_player(self):
        keys = pygame.key.get_pressed()
        if self.swinging and self.mode=="sword":
            mouse_pos = pygame.mouse.get_pos()
            if mouse_pos[0] < self.player.x:
                self.screen.blit(self.swing_left[self.swing_index], (self.player.x, self.player.y))
            else:
                self.screen.blit(self.swing[self.swing_index], (self.player.x, self.player.y))
            self.char_index = 2
            if self.hit.get_num_channels()==0:
                self.hit.play()
        elif self.swinging and self.mode=="both":
            mouse_pos = pygame.mouse.get_pos()
            if mouse_pos[0] < self.player.x:
                self.screen.blit(self.torch_left_swing[self.swing_index], (self.player.x, self.player.y))
            else:
                self.screen.blit(self.torch_swing[self.swing_index], (self.player.x, self.player.y))
            self.char_index = 2
            if self.hit.get_num_channels() == 0:
                self.hit.play()
        else:
            if not (keys[pygame.K_w] or keys[pygame.K_s] or keys[pygame.K_a] or keys[pygame.K_d]):
                self.current_frame = self.idle
                self.walk_index = 0
                self.walk_timer = 0
                self.idle_timer+=1
                if self.idle_timer >= self.idle_delay:
                    self.idle_timer = 0
                    self.data.idle_index = (self.data.idle_index + 1) % len(self.idle_frame)
                    self.char_index = self.data.idle_index
            else:
                dx, dy = 0, 0
                d_speed = 0.7
                self.walk_timer += 1
                if keys[pygame.K_w] and self.player.top > 1:
                    self.current_frame = self.walkup
                    if self.walk_index >= len(self.walkup_frames):
                        self.walk_index = (self.walk_index + 1) % len(self.walkup_frames)
                    if self.walk_timer >= self.walk_delay:
                        self.walk_timer = 0
                        self.walk_index = (self.walk_index + 1) % len(self.walkup_frames)
                    self.char_index = self.walk_index
                    dy -= 4
                    self.walking = True
                elif keys[pygame.K_s] and self.player.bottom < self.h - 1:
                    self.current_frame = self.walkdown
                    if self.walk_index >= len(self.walkdown_frames):
                        self.walk_index = (self.walk_index + 1) % len(self.walkdown_frames)
                    if self.walk_timer >= self.walk_delay:
                        self.walk_timer = 0
                        self.walk_index = (self.walk_index + 1) % len(self.walkdown_frames)
                    self.char_index = self.walk_index
                    dy += 4
                    self.walking = True
                if keys[pygame.K_a] and self.player.left > 1 and not keys[pygame.K_d]:
                    self.current_frame = self.walk_left
                    if self.walk_timer >= self.walk_delay:
                        self.walk_timer = 0
                        self.walk_index = (self.walk_index + 1) % len(self.left_walk)
                    dx -= 4
                    self.char_index = self.walk_index
                    self.walking = True
                if keys[pygame.K_d] and self.player.right < self.w - 2 and not keys[pygame.K_a]:
                    self.current_frame = self.walk_right
                    if self.walk_timer >= self.walk_delay:
                        self.walk_timer = 0
                        self.walk_index = (self.walk_index + 1) % len(self.right_walk)
                    dx += 4
                    self.char_index = self.walk_index
                    self.walking = True
                if dx != 0 and dy != 0:
                    dx = dx * d_speed
                    dy = dy * d_speed
                if keys[pygame.K_LSHIFT]:
                    if dx > 0:
                        self.player.x += dx+self.run_speed
                    elif dx < 0:
                        self.player.x +=dx-self.run_speed
                    if dy > 0:
                        self.player.y += dy+self.run_speed
                    elif dy < 0:
                        self.player.y +=dy-self.run_speed
                else:
                    self.player.x += dx
                    self.player.y += dy
            self.screen.blit(self.current_frame[self.char_index], (self.player.x, self.player.y))

        self.player.clamp_ip(self.play_area)
    def player_mode(self):
        if self.mode=="normal":
            self.mode="sword"
        elif self.mode=="torch":
            self.mode="both"
        elif self.mode=="sword":
            self.mode = "normal"
        else:
            self.mode = "torch"
        self.update_mode()
    def player_torch(self):
        if self.mode=="normal":
            self.mode="torch"
        elif self.mode=="torch":
            self.mode="normal"
        elif self.mode=="sword":
            self.mode = "both"
        else:
            self.mode = "sword"
        self.update_mode()
    def update_mode(self):
        self.idle = self.idle_frame_dict[self.mode]
        self.walkup = self.walk_up_frame_dict[self.mode]
        self.walkdown = self.walk_down_frame_dict[self.mode]
        self.walk_left = self.walk_left_frame_dict[self.mode]
        self.walk_right = self.walk_right_frame_dict[self.mode]
    def attack(self):
        pass
reset=True
muted=False
def gaming():
    global reset
    pygame.init()
    pygame.mixer.init()
    while True:
        if reset:
            reset = False
            game=Game()
            game.run()
        else:
            break
    pygame.quit()
    sys.exit()
if __name__=="__main__":
    gaming()


