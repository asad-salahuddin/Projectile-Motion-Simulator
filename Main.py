import math
import pygame
import sys
from Language_dictionary import set_language, translate
pygame.init()

#-----Time Management-----#

clock = pygame.time.Clock()
dt = clock.tick(60) / 1000

#------Screen Setup------#

WIDTH, HEIGHT = 1333.333, 800
og_Width, og_Height = 1000, 600
scale_x = WIDTH / og_Width
scale_y = HEIGHT / og_Height
screen = pygame.display.set_mode((WIDTH, HEIGHT))

#-------Title Setup------#

pygame.display.set_caption("Projectile Motion Simulator")

#-------Icon Setup-------#

icon = pygame.image.load("cannon.png")
pygame.display.set_icon(icon)
cannon_original = pygame.transform.scale(icon, (100*scale_x, 100*scale_y))

#-------Background Setups-------#

background = pygame.transform.scale(pygame.image.load("Starry_Bg.jpeg"), (1000*scale_x, 600*scale_y))
pause_background = pygame.Surface((1000*scale_x, 600*scale_y), pygame.SRCALPHA)
pause_background.fill((0, 0, 0, 140))                # Semi-transparent black overlay
pause_frame = None

#-------SFX Setup-------#

sfx_volume = 1
select_sfx = pygame.mixer.Sound("select_sfx.mp3")
select_sfx.set_volume(sfx_volume)

cannon_sfx = pygame.mixer.Sound("cannon_firing.mp3")
cannon_sfx.set_volume(sfx_volume)

#-------FONT SETUP-------#

caption_font = pygame.font.SysFont("Arial", 24)
title_font = pygame.font.SysFont("Trebuchetms", 70)
heading_font = pygame.font.SysFont("Arial", 40)
description_font = pygame.font.SysFont("calibri", 30, italic=True)

#-------------- GENERAL VARIABLES----------------#

projectile = "Phone"
Update_Scale = 50
stage = ""
stage = translate(stage)
mouse_was_pressed = False
esc_block = False
hyp_gravity = 9.81
theta = 60

#------------------PLANETS--------------------#

#---------Load Planet Images--------#

mercury = pygame.transform.scale(pygame.image.load("mercury_icon.png"), (95*scale_x, 95*scale_y))
venus = pygame.transform.scale(pygame.image.load("venus_icon.png"), (95*scale_x, 95*scale_y))
earth = pygame.transform.scale(pygame.image.load("earth_icon.png"), (135*scale_x, 135*scale_y))
mars = pygame.transform.scale(pygame.image.load("mars_icon.png"), (95*scale_x, 95*scale_y))
jupiter = pygame.transform.scale(pygame.image.load("jupiter_icon.png"), (100*scale_x, 100*scale_y))
saturn = pygame.transform.scale(pygame.image.load("saturn_icon.png"), (100*scale_x, 100*scale_y))
uranus = pygame.transform.scale(pygame.image.load("uranus_icon.png"), (110*scale_x, 110*scale_y))
neptune = pygame.transform.scale(pygame.image.load("neptune_icon.png"), (95*scale_x, 95*scale_y))
pluto = pygame.transform.scale(pygame.image.load("pluto_icon.png"), (95*scale_x, 95*scale_y))
hypothetical = pygame.transform.scale(pygame.image.load("planet_icon.png"), (125*scale_x, 125*scale_y))

#---------Planet Dictionary--------#

planets = {
    "Mercury": {"gravity": 3.70,"image":pygame.transform.scale(pygame.image.load("Mercury.jpg"), (1000*scale_x, 600*scale_y))},
    "Venus": {"gravity": 8.87,"image":pygame.transform.scale(pygame.image.load("Venus.jpg"), (1000*scale_x, 600*scale_y))},
    "Earth": {"gravity": 9.81,"image":pygame.transform.scale(pygame.image.load("Earth.jpg"), (1000*scale_x, 600*scale_y)) },
    "Mars": {"gravity": 3.71,"image": pygame.transform.scale(pygame.image.load("Mars.jpg"), (1000*scale_x, 600*scale_y)) },
    "Jupiter": {"gravity": 24.8,"image": pygame.transform.scale(pygame.image.load("Jupiter.jpeg"), (1000*scale_x, 600*scale_y)) },
    "Saturn": {"gravity": 10.4,"image": pygame.transform.scale(pygame.image.load("Saturn.jpg"), (1000*scale_x, 600*scale_y)) },
    "Uranus": {"gravity": 8.69,"image": pygame.transform.scale(pygame.image.load("Uranus.jpeg"), (1000*scale_x, 600*scale_y)) },
    "Neptune": {"gravity": 11.2,"image": pygame.transform.scale(pygame.image.load("Neptune.jpeg"), (1000*scale_x, 600*scale_y)) },
    "Pluto": {"gravity": 0.62,"image": pygame.transform.scale(pygame.image.load("Pluto.jpg"), (1000*scale_x, 600*scale_y)) },
    "Hypothetical": {"gravity": hyp_gravity,"image": pygame.transform.scale(pygame.image.load("Hypothetical.jpeg"), (1000*scale_x, 600*scale_y)) }
}

gravity = planets["Earth"]["gravity"] #Set default gravity to Earth's gravity

#-------------------PROJECTILES------------------#

#---------Projectile variables---------#

active = False
start_x = 0
start_y = 0

#--------Load Projectile Images--------#

cannon_img = pygame.transform.scale(pygame.image.load("cannon.png"), (100*scale_x, 100*scale_y))
cannon_sim = pygame.transform.scale(pygame.image.load("cannon_sim.png"), (100*scale_x, 100*scale_y))
cannon_stand = pygame.transform.scale(pygame.image.load("cannon_stand.png"), (100*scale_x, 100*scale_y))
phone_img = pygame.image.load("phone.png")
rock_img = pygame.image.load("rock.png")
piano_img = pygame.transform.scale(pygame.image.load("piano.png"), (100*scale_x, 100*scale_y))

bullseye_img = pygame.transform.scale(pygame.image.load("bullseye.png"), (100*scale_x, 50*scale_y))    #Bulleseye image

#------------Projectile Dictionary-----------#

projectiles = {
    "Phone": {"mass": 0.3,"cross_sectional_area": 0.1,"drag_coefficient": 1.1, "image":(phone_img)},
    "Rock": {"mass": 10.0, "cross_sectional_area": 0.7, "drag_coefficient": 0.9, "image":(rock_img)},
    "Piano": {"mass": 50.0, "cross_sectional_area": 1.5, "drag_coefficient": 1.3, "image":(piano_img)}
}

#-------------Load Button Images----------------#

play = pygame.transform.scale(pygame.image.load("Button_play.png"), (150*scale_x, 150*scale_y))
play_pause = pygame.transform.scale(pygame.image.load("Button_play.png"), (75*scale_x, 75*scale_y))
reset = pygame.transform.scale(pygame.image.load("reset.png"), (65*scale_x, 65*scale_y))
button = pygame.transform.scale(pygame.image.load("Button.png"), (125*scale_x, 125*scale_y))
settings_icon = pygame.transform.scale(pygame.image.load("settings.png"), (50*scale_x, 50*scale_y))
projectile_icon = pygame.transform.scale(pygame.image.load("cannon.png"), (50*scale_x, 50*scale_y))
back = pygame.transform.scale(pygame.image.load("back.png"), (50*scale_x, 50*scale_y))
pause = pygame.transform.scale(pygame.image.load("pause.png"), (40*scale_x, 40*scale_y))
small_button = pygame.transform.scale(pygame.image.load("Button.png"), (75*scale_x, 75*scale_y))
toggle_on = pygame.transform.scale(pygame.image.load("on_toggle.png"), (75*scale_x, 75*scale_y))
toggle_off = pygame.transform.scale(pygame.image.load("off_toggle.png"), (75*scale_x, 75*scale_y))
menu_icon = pygame.transform.scale(pygame.image.load("menu.png"), (50*scale_x, 50*scale_y))

Language = "english"



#--------------------PROJECTILE CLASS-------------------------#
fire_count = 0

class Projectile():
    def __init__(self, x, y, velocity, angle, image):
        self.cx = x
        self.cy = y
        self.image = image   
        self.velocity = velocity
        self.angle = math.radians(angle)
        self.time = 0
        self.trail = []
        self.ux = self.velocity * math.cos(self.angle) #Calculate initial horizontal velocity
        self.uy =  self.velocity * math.sin(self.angle)#Calculate initial vertical velocity
    
    def update(self, dt):
        global active, start_x, start_y, gravity, fire_count
        if click_event and velocity_slider.dragging == False and angle_slider.dragging == False and gravity_slider.dragging == False and not active and fire_count == 0 and not button3.checkPressed(pygame.mouse.get_pos()):
            fire_count += 1
            cannon_sfx.play()
            active = True
            self.time = 0 #Reset time to 0 when projectile is launched
            start_x = self.cx #set starting x position to current x position
            start_y = self.cy #set starting y position to current y position
             
        if active: 
                self.time += dt
                self.cx = start_x + (self.ux * self.time * Update_Scale) #Caluclate horizontal position
                self.cy = start_y - ((self.uy * self.time - 0.5 * gravity * self.time**2)* Update_Scale) #Calculate vertical position
                self.trail.append((self.cx, self.cy))

                if self.cy > 500*scale_y:
                    self.time = (2 * self.uy) / gravity
                    active = False

        if (reset_button.checkPressed(pygame.mouse.get_pos()) and click_event) or keys[pygame.K_r]:
            fire_count = 0
            active = False
            self.cx = 100*scale_x
            self.cy = 500*scale_y
            self.trail = []
            self.time = 0
        

    def draw(self, screen):
        if len(self.trail) > 1: #trail
            pygame.draw.lines(screen, (255, 0, 0), False, self.trail,5)
            rect = self.image.get_rect(center=(self.cx, self.cy))
            screen.blit(self.image, rect)


    def set_velocity(self, velocity):
        self.velocity = velocity
        self.ux = self.velocity * math.cos(self.angle)
        self.uy = self.velocity * math.sin(self.angle)
    
    def set_angle(self, angle):
        self.angle = math.radians(angle)
        self.ux = self.velocity * math.cos(self.angle)
        self.uy = self.velocity * math.sin(self.angle)

#-------------Instantiate Projectiles------------#

phone = Projectile(100*scale_x, 500*scale_y, 5, theta, projectiles["Phone"]["image"])
rock = Projectile(100*scale_x, 500*scale_y, 5, theta, projectiles["Rock"]["image"])
piano = Projectile(100*scale_x, 500*scale_y, 5, theta, projectiles["Piano"]["image"])

#-----------------------BUTTON CLASS--------------------------#

class Button():
    def __init__(self, image, x_pos, y_pos, text_input):
        self.image = image
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.base_y = y_pos
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        self.text_input = text_input
        self.hovered = False

    def update(self):          #Draw button and text 
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        self.hovered = self.rect.collidepoint(pygame.mouse.get_pos())
        if self.hovered:
            colour = (255, 255, 0)
        else:
            colour = (255, 255, 255)
        translated_text = translate(self.text_input)
        self.text = caption_font.render(translated_text, True, colour)
        self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos + 75*scale_y))
        screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)
        if click_event and self.hovered:
            select_sfx.play()

    def hover(self):          #Apply hover effect
        if self.hovered:
            scale_factor = 1.1
        else:
            scale_factor = 1.0
        new_width = int(self.image.get_width() * scale_factor)
        new_height = int(self.image.get_height() * scale_factor)
        scaled_image = pygame.transform.scale(self.image, (new_width, new_height))
        new_rect = scaled_image.get_rect(center=(self.x_pos, self.y_pos))
        screen.blit(scaled_image, new_rect)
        
        
        
    def checkPressed(self, mouse_pos):         #Check if button is pressed
        return self.rect.collidepoint(mouse_pos)
    
#---------------Instantiate Buttons--------------#

#-------------General Buttons---------------#

play_button = Button(play, 500*scale_x, 325*scale_y, "")
settings_button = Button(button, 200*scale_x, 337.5*scale_y, "")
projectile_button = Button(button, 800*scale_x, 337.5*scale_y, "")
pause_projectile_button = Button(button, 300*scale_x, 285*scale_y, "")
menu_button = Button(button, 700*scale_x, 285*scale_y, "")
button3 = Button(small_button, 50*scale_x, 50*scale_y, "")
play_pause_button = Button(play_pause, 50*scale_x, 50*scale_y, "")
bullseye_button = Button(bullseye_img, 500*scale_x, 520*scale_y, "")
reset_button = Button(small_button,950*scale_x, 50*scale_y, "")

#--------------Stage Buttons----------------#

mercury_button = Button(mercury, 275*scale_x, 100*scale_y, "mercury")
venus_button = Button(venus, 425*scale_x, 100*scale_y, "venus")
earth_button = Button(earth, 575*scale_x, 100*scale_y, "earth")
mars_button = Button(mars, 725*scale_x, 100*scale_y, "mars")
jupiter_button = Button(jupiter, 275*scale_x, 300*scale_y, "jupiter")
saturn_button = Button(saturn, 425*scale_x, 300*scale_y, "saturn")
uranus_button = Button(uranus, 575*scale_x, 300*scale_y, "uranus")
neptune_button = Button(neptune, 725*scale_x, 300*scale_y, "neptune")
pluto_button = Button(pluto, 425*scale_x, 500*scale_y, "pluto")
hypothetical_button = Button(hypothetical, 575*scale_x, 500*scale_y, "hypothetical")

#---------------Settings Toggles-----------#

english_on_toggle = Button(toggle_on, 340*scale_x, 275*scale_y, "")
english_off_toggle = Button(toggle_off, 340*scale_x, 275*scale_y, "")
french_on_toggle = Button(toggle_on, 340*scale_x, 365*scale_y, "")
french_off_toggle = Button(toggle_off, 340*scale_x, 365*scale_y, "")
spanish_on_toggle = Button(toggle_on, 340*scale_x, 455*scale_y, "")
spanish_off_toggle = Button(toggle_off, 340*scale_x, 455*scale_y, "")

#-----------Projectile Toggles-------------#

phone_on_toggle = Button(toggle_on, 200*scale_x, 190*scale_y, "")
phone_off_toggle = Button(toggle_off, 200*scale_x, 190*scale_y, "")
rock_on_toggle = Button(toggle_on, 200*scale_x, 325*scale_y, "")
rock_off_toggle = Button(toggle_off, 200*scale_x, 325*scale_y, "")
piano_on_toggle = Button(toggle_on, 200*scale_x, 455*scale_y, "")
piano_off_toggle = Button(toggle_off, 200*scale_x, 455*scale_y, "")

#---------------------GAME STATE CLASS--------------------#

class GameState():
    def __init__(self):
        self.state = "main_menu"
        self.previous_state = None

    def set_state(self, new_state):         #Set the current game state and store the previous state
        self.previous_state = self.state
        self.state = new_state

    def go_back(self):                      #Revert to the previous game state
        self.state = self.previous_state

    def get_state(self):                    #Return the current game state
        return self.state
    
    def previous_state(self):                 #Return the previous game state
        return self.previous_state
    
#-------Instantiate GameState-----#

game_state = GameState()

#--------------------SLIDER CLASS-------------------------#

class Slider():
    def __init__(self,x,y,width,height,min_val,max_val,init_val):
        self.rect = pygame.Rect(int(x),int(y),int(width),int(height))
        self.handle_radius = 15
        self.min = min_val
        self.max = max_val
        self.value = init_val
        self.dragging = False
        self.handle_x = x + (init_val - min_val) / (max_val - min_val) * width

    def drag(self,events):                    #Handle dragging logic for slider
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                dx = event.pos[0] - self.handle_x
                dy = event.pos[1] - self.rect.centery
                self.dragging = (dx * dx + dy * dy) <= (self.handle_radius * self.handle_radius)

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.dragging = False

            elif event.type == pygame.MOUSEMOTION and self.dragging:
                self.handle_x = max(self.rect.left, min(event.pos[0], self.rect.right))
                self.value = self.min + ((self.handle_x - self.rect.left) / self.rect.width) * (self.max - self.min)

        if not pygame.mouse.get_pressed()[0]:
            self.dragging = False

    def sync_volume(self,slider):
        self.value = slider.value
        self.handle_x = self.rect.left + self.value * self.rect.width

    def draw(self,screen):                        #Draw the slider bar and handle
        pygame.draw.rect(screen, (200,200,200), self.rect)
        pygame.draw.circle(screen, (100,100,100), (int(self.handle_x), self.rect.centery), self.handle_radius)
    
#-------Instantiate Sliders-------#

sfx_slider = Slider(round(600*scale_x), 360*scale_y, 200*scale_x, 2*scale_y, 0.0, 1.0, sfx_volume)

pause_sfx_slider = Slider(400*scale_x, 493*scale_y, 200*scale_x, 2*scale_y, 0.0, 1.0, sfx_volume)

angle_slider = Slider(27*scale_x, 255*scale_y, 200*scale_x, 2*scale_y, 5, 90.0, 60.0)
gravity_slider = Slider(27*scale_x, 335*scale_y, 200*scale_x, 2*scale_y, 0.1, 50.0, gravity)

#---------------Functions---------------#

def velocity_scale(v_slider, g):#-------------------------VELOCITY SCALING FUNCTION#
    return v_slider * math.sqrt(g / 9.81)

def capped_velocity_for_screen(v_slider, g):#-----------------VELOCITY CAP FUNCTION#
    scaled_v = velocity_scale(v_slider, g)
    safe_range_px = 800 * scale_x
    max_v = math.sqrt((safe_range_px / Update_Scale) * max(g, 0.1))
    return min(scaled_v, max_v)

velocity_slider = Slider(27*scale_x, 175*scale_y, 200*scale_x, 2*scale_y, 0.1, capped_velocity_for_screen(100.0, 9.81), 5.0)

def get_gravity():#-----------------------------------------GRAVITY GETTER FUNCTION#
    if stage == "Hypothetical":
        return gravity_slider.value #Return gravity value from slider if stage is hypothetical
    if stage in planets:
        return planets[stage]["gravity"] #Return gravity value from dictionary
    return planets["Earth"]["gravity"] 

def checkmainmenu(event, mouse_pos):#-------------------------------------------------------------MAIN MENU CHECKER FUNCTION#
    if game_state.get_state() == "main_menu":
        screen.blit(background, (0,0))
        #--------------------Button motion effect-------------------------#
        t = pygame.time.get_ticks() / 500
        play_button.y_pos = play_button.base_y + math.sin(t + math.pi/2) * 34.5 * scale_y
        settings_button.y_pos = settings_button.base_y + math.sin(t) * 34.5 * scale_y
        projectile_button.y_pos = projectile_button.base_y + math.sin(t) * 34.5 * scale_y

        play_button.update()
        play_button.hover()
        settings_button.update()
        settings_button.hover()
        projectile_button.update()
        projectile_button.hover()
        
        settings_icon_rect = settings_icon.get_rect(center=settings_button.rect.center)
        projectile_icon_rect = projectile_icon.get_rect(center=projectile_button.rect.center)
        screen.blit(settings_icon, settings_icon_rect)
        screen.blit(projectile_icon, projectile_icon_rect)



        if click_event:
            if play_button.checkPressed(mouse_pos):
                game_state.set_state("stage_menu")
            if settings_button.checkPressed(mouse_pos):
                game_state.set_state("settings_menu")
            if projectile_button.checkPressed(mouse_pos):
                game_state.set_state("projectile_menu")

def checkprojectilemenu(event, mouse_pos):#-------------------------------------------------PROJECTILE MENU CHECKER FUNCTION#

    global projectile

    if game_state.get_state() == "projectile_menu":
        screen.blit(background, (0,0))
        button3.update()
        button3.hover()
        screen.blit(back, (25*scale_x, 25*scale_y))
        screen.blit(projectile_menu_title, (310*scale_x, 50*scale_y))
        screen.blit(phone_text, (255*scale_x, 165*scale_y))
        screen.blit(projectiles["Phone"]["image"], (397*scale_x, 160*scale_y))
        screen.blit(rock_text, (255*scale_x, 300*scale_y))
        screen.blit(projectiles["Rock"]["image"], (397*scale_x, 295*scale_y))
        screen.blit(piano_text, (255*scale_x, 435*scale_y))
        screen.blit(projectiles["Piano"]["image"], (387*scale_x, 425*scale_y))
        screen.blit(phone_description, (500*scale_x, 165*scale_y))
        screen.blit(rock_description, (500*scale_x, 300*scale_y))
        screen.blit(piano_description, (500*scale_x, 435*scale_y))
    #--------------------Projectile Toggle-------------------------#
        if projectile == "Phone":
            phone_on_toggle.update()
        elif projectile != "Phone":
            phone_off_toggle.update()
        if projectile == "Rock":
            rock_on_toggle.update()
        elif projectile != "Rock":
            rock_off_toggle.update()
        if projectile == "Piano":
            piano_on_toggle.update()
        elif projectile != "Piano":
            piano_off_toggle.update()
        
        if click_event:
            if phone_on_toggle.checkPressed(mouse_pos): #Select Phone
                projectile = "Phone"
            elif rock_on_toggle.checkPressed(mouse_pos): #Select Rock
                projectile = "Rock"
            elif piano_on_toggle.checkPressed(mouse_pos): #Select Piano
                projectile = "Piano"
    #---------------------------Go Back-------------------------------#
        if esc_pressed:
            game_state.go_back()
        if click_event:
            if button3.checkPressed(mouse_pos):
                game_state.go_back()

def checksettingsmenu(events, mouse_pos):#-----------------------------------------------------SETTINGS MENU CHECKER FUNCTION#

    global Language

    if game_state.get_state() == "settings_menu":
        screen.blit(background, (0,0)) # Settings Menu Background
        button3.update() #Back Button
        button3.hover() #Back Button Hover effect
        screen.blit(back, (25*scale_x, 25*scale_y)) #Back Button Image
        screen.blit(settings_title, (383*scale_x, 50*scale_y)) #Settings Menu Title
        screen.blit(sfx_text, sfx_text.get_rect(center=(sfx_slider.rect.centerx, 310*scale_y)))
        screen.blit(sound_txt, sound_txt.get_rect(midtop=(sfx_slider.rect.centerx, 165*scale_y)))
        screen.blit(language_text, (170*scale_x, 165*scale_y)) #Language Text
        screen.blit(english_text, (130*scale_x, 250*scale_y)) #English Text 
        screen.blit(french_text, (130*scale_x, 340*scale_y)) #French Text 
        screen.blit(spanish_text, (130*scale_x, 430*scale_y)) #Spanish Text
        
    #---------------Sliders----------------#
        sfx_slider.draw(screen) #SFX Volume Slider
        sfx_slider.drag(events) #SFX Volume Slider Event Handler
        select_sfx.set_volume(sfx_slider.value) #Set select sfx volume to slider value
        cannon_sfx.set_volume(sfx_slider.value)
        pause_sfx_slider.sync_volume(sfx_slider)
    #---------------Language Toggle---------------#
        
        if Language == "english":
            english_on_toggle.update() #Turn on
        elif Language != "english":
            english_off_toggle.update() #Turn off
        if Language == "french":
            french_on_toggle.update() #Turn on
        elif Language != "french":
            french_off_toggle.update() #Turn off
        if Language == "spanish":
            spanish_on_toggle.update() #Turn on
        elif Language != "spanish":
            spanish_off_toggle.update() #Turn off

        if click_event:
            if Language != "english" and english_on_toggle.checkPressed(mouse_pos):
                set_language("english")
                Language = "english"
            elif Language != "french" and french_on_toggle.checkPressed(mouse_pos):
                set_language("french")
                Language = "french"
            elif Language != "spanish" and spanish_on_toggle.checkPressed(mouse_pos):
                set_language("spanish")
                Language = "spanish"

    #--------------Go Back-----------------------#
        if esc_pressed:
            game_state.go_back()
        if click_event:
            if button3.checkPressed(mouse_pos):
                game_state.go_back()

def checkstagemenu(event, mouse_pos):#-----------------------------------------------------------STAGE MENU CHECKER FUNCTION#
    global stage
    if game_state.get_state() == "stage_menu": #Set game state to stage menu
        screen.blit(background, (0,0)) #Stage Menu Background
        button3.update() #Back Button
        button3.hover()  #Back Button Hover effect
        screen.blit(back, (25*scale_x, 25*scale_y)) #Back Button Image
        mercury_button.update()
        venus_button.update()
        earth_button.update()
        mars_button.update()
        jupiter_button.update()
        saturn_button.update()
        uranus_button.update()
        neptune_button.update()
        pluto_button.update()
        hypothetical_button.update()

        mercury_button.hover()
        venus_button.hover()
        earth_button.hover()
        mars_button.hover()
        jupiter_button.hover()
        saturn_button.hover()
        uranus_button.hover()
        neptune_button.hover()
        pluto_button.hover()
        hypothetical_button.hover()

        if event.type is not None:
            if esc_pressed:
                game_state.set_state("main_menu")
            if click_event:
                if button3.checkPressed(mouse_pos):
                    game_state.set_state("main_menu")

            if mercury_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Mercury"
            if venus_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Venus"
            if earth_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Earth"
            if mars_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Mars"
            if jupiter_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Jupiter"
            if saturn_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Saturn"
            if uranus_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Uranus"
            if neptune_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Neptune"
            if pluto_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Pluto"
            if hypothetical_button.checkPressed(mouse_pos):
                if click_event:
                    game_state.set_state("simulation")
                    stage = "Hypothetical"

def checksimulation(events , mouse_pos):#---------------------------------------------------------SIMULATION CHECKER FUNCTION#
    global stage, gravity, pause_frame, active, fire_count
    if game_state.get_state() == "simulation":
        if stage in planets:
            screen.blit(planets[stage]["image"], (0,0))
            button3.update()
            button3.hover()
            reset_button.update()
            reset_button.hover()
            screen.blit(reset, (918*scale_x, 18*scale_y))
            screen.blit(pause, (30*scale_x, 30*scale_y))
            screen.blit(velocity_text, (27*scale_x, 120*scale_y))
            screen.blit(angle_text, (27*scale_x, 200*scale_y))
            velocity_slider.draw(screen)
            velocity_slider.drag(events)
            angle_slider.draw(screen)
            angle_slider.drag(events)
            
            #bullseye_button.update()
            #bullseye_button.hover()

            screen.blit(max_height_text, (800*scale_x, 100*scale_y))
            screen.blit(range_text, (800*scale_x, 130*scale_y))
            screen.blit(x_velocity_text, (800*scale_x, 160*scale_y))
            screen.blit(y_velocity_text, (800*scale_x, 190*scale_y))
            screen.blit(gravity_text, (800*scale_x, 220*scale_y))
            screen.blit(time_text, (800*scale_x, 250*scale_y))
            if stage == "Hypothetical":
                screen.blit(gravity_slider_text, (27*scale_x, 280*scale_y))
                gravity_slider.draw(screen)
                gravity_slider.drag(events)

            if projectile == "Phone":
                phone.update(dt)
                phone.draw(screen)
                if not active:
                    phone.set_velocity(capped_velocity_for_screen(velocity_slider.value, gravity)) #change velocity to slider value
                    phone.set_angle(angle_slider.value) #change angle to slider value

            if projectile == "Rock":
                rock.update(dt)
                rock.draw(screen)
                if not active:
                    rock.set_velocity(capped_velocity_for_screen(velocity_slider.value, gravity)) #change velocity to slider value
                    rock.set_angle(angle_slider.value) #change angle to slider value
      
            if projectile == "Piano":
                piano.update(dt)
                piano.draw(screen)
                if not active:
                    piano.set_velocity(capped_velocity_for_screen(velocity_slider.value, gravity)) #change velocity to slider value
                    piano.set_angle(angle_slider.value) #change angle to slider value
                    
            # ----------------- CANNON ROTATION -----------------
            draw_angle = angle_slider.value - 24 #Adjust angle to match cannon image orientation

            firing_pos = pygame.math.Vector2(100 * scale_x, 500 * scale_y)  #Position of the cannon's pivot point 
            pivot_local = pygame.math.Vector2(50 * scale_x, 50 * scale_y)  #Local position of the pivot point within the cannon image

            image_rect = cannon_sim.get_rect(
                topleft=(firing_pos.x - pivot_local.x, firing_pos.y - pivot_local.y) 
            )
            offset_center_to_pivot = firing_pos - pygame.math.Vector2(image_rect.center) #Vector from the image center to the pivot point
            rotated_offset = offset_center_to_pivot.rotate(-draw_angle)
            rotated_center = (firing_pos.x - rotated_offset.x, firing_pos.y - rotated_offset.y)

            rotated_cannon = pygame.transform.rotate(cannon_sim, draw_angle)
            rect = rotated_cannon.get_rect(center=rotated_center)
            screen.blit(rotated_cannon, rect.topleft)

            screen.blit(cannon_stand, (50*scale_x, 450*scale_y))



            if button3.checkPressed(mouse_pos):
                if click_event:
                    pause_frame = screen.copy()
                    game_state.set_state("pause_menu")

            #if keys[pygame.K_RIGHT]:
            #    bullseye_button.x_pos += 5*scale_x 
            #if keys[pygame.K_LEFT]:
            #    bullseye_button.x_pos -= 5*scale_x

        if esc_pressed:
            game_state.set_state("stage_menu")

def checkpausemenu(events , mouse_pos):#----------------------------------------------------------PAUSE MENU CHECKER FUNCTION#
    
    global stage, active, pause_frame
    
    if game_state.get_state() == "pause_menu":
        if pause_frame is not None:
            screen.blit(pause_frame, (0,0))
        else:
            screen.blit(planets[stage]["image"], (0,0))
        screen.blit(pause_background, (0,0))
        play_pause_button.update()
        play_pause_button.hover()
        screen.blit(pause_menu_translated_title, (400*scale_x, 50*scale_y))
        pause_projectile_button.update()
        pause_projectile_button.hover()
        menu_button.update()
        menu_button.hover()
        screen.blit(menu_icon, (675*scale_x, 260*scale_y))
        screen.blit(projectile_icon, (275*scale_x, 260*scale_y))
        screen.blit(sfx_text, sfx_text.get_rect(center=(pause_sfx_slider.rect.centerx, 443*scale_y)))

        #---------------Sliders----------------#
        pause_sfx_slider.draw(screen) #SFX Volume Slider
        pause_sfx_slider.drag(events) #SFX Volume Slider Event Handler
        select_sfx.set_volume(pause_sfx_slider.value) #Set select sfx volume to slider value
        cannon_sfx.set_volume(pause_sfx_slider.value) #Set cannon sfx volume to slider value             
        sfx_slider.sync_volume(pause_sfx_slider)

        #--------------------Projectile Toggle-------------------------#
        if click_event:
            if pause_projectile_button.checkPressed(mouse_pos):
                game_state.set_state("projectile_menu")
        #--------------------menu button-------------------------#
        if click_event:
            if menu_button.checkPressed(mouse_pos):
                active = False
                game_state.set_state("stage_menu")

        #--------------------Resume Button-------------------------#
        if click_event:
            if play_pause_button.checkPressed(mouse_pos):
                game_state.set_state("simulation")
        #---------------------Go Back------------------------------#
        if esc_pressed:
            game_state.set_state("simulation")

def mouse_buffer():#-----------------------------------------------------------------------------------MOUSE BUFFER FUNCTION#

    global mouse_was_pressed, click_event

    mouse_pressed = pygame.mouse.get_pressed()[0]
    if mouse_pressed and not mouse_was_pressed:
        click_event = True
    else:
        click_event = False
    mouse_was_pressed = mouse_pressed

def esc_buffer():#---------------------------------------------------------------------------------------ESC BUFFER FUNCTION#

    global esc_block, esc_pressed, keys

    if keys[pygame.K_ESCAPE]:
        if not esc_block:
            esc_pressed = True
            esc_block = True
        else:
            esc_pressed = False
    else:
        esc_pressed = False
        esc_block = False

#---------------GAME LOOP---------------#

running = True
while running:
    dt = clock.tick(60) / 1000
    events = pygame.event.get()
    event = pygame.event.Event(pygame.NOEVENT)
    for event in events:
        if event.type == pygame.QUIT:
            running = False
    mouse_pos = pygame.mouse.get_pos()
    keys = pygame.key.get_pressed()
    mouse_buffer()
    esc_buffer()
    gravity = get_gravity()

    #----------------------------SETTINGS TEXT------------------------------------------#

    settings_title = title_font.render(translate("settings"), True, (127, 181, 247))
    sfx_text = heading_font.render(translate("sfx"), True, (255, 255, 255))
    sound_txt = heading_font.render(translate("sound"), True, (127, 181, 247))
    language_text = heading_font.render(translate("language"), True, (127, 181, 247))
    english_text = heading_font.render(translate("English"), True, (255, 255, 255))
    french_text = heading_font.render(translate("French"), True, (255, 255, 255))
    spanish_text = heading_font.render(translate("Spanish"), True, (255, 255, 255))

    #----------------------------PROJECTILE MENU TEXT------------------------------------#

    projectile_menu_title = title_font.render(translate("projectile_menu"), True, (127, 181, 247))
    phone_text = heading_font.render(translate("phone"), True, (255, 255, 255))
    rock_text = heading_font.render(translate("rock"), True, (255, 255, 255))
    piano_text = heading_font.render(translate("piano"), True, (255, 255, 255))
    phone_description = description_font.render(translate("phone_desc"), True, (255, 255, 255))
    rock_description = description_font.render(translate("rock_desc"), True, (255, 255, 255))
    piano_description = description_font.render(translate("piano_desc"), True, (255, 255, 255))

    #-----------------------------PAUSE MENU TEXT---------------------------------------#

    pause_menu_translated_title = title_font.render(translate(stage.lower()), True, (127, 181, 247))
    resume_text = heading_font.render(translate("resume"), True, (255, 255, 255))

    #-----------------------------SIMULATION TEXT---------------------------------------#

    if projectile == "Phone":
        velocity_text = heading_font.render(translate("Velocity") + f": {round(phone.velocity, 2)} m/s", True, (255, 255, 255))
        angle_text = heading_font.render(translate("Angle") + f": {round(math.degrees(phone.angle),2)}°", True, (255, 255, 255))
        x_velocity_text = caption_font.render(translate("X Velocity") + f": {round(phone.ux, 2)} m/s", True, (255, 255, 255))
        y_velocity_text = caption_font.render(translate("Y Velocity") + f": {round(phone.uy - gravity*phone.time, 2)} m/s", True, (255, 255, 255))
        max_height_text = caption_font.render(translate("Max Height") + f": {round((phone.uy**2)/(2*gravity), 2)} m", True, (255, 255, 255))
        time_text = caption_font.render(translate("Time") + f": {round(phone.time, 2)} s", True, (255, 255, 255))
        range_text = caption_font.render(translate("Range") + f": {round((phone.velocity**2 * math.sin(2 * phone.angle)) / gravity, 2)} m", True, (255, 255, 255))

    elif projectile == "Rock":
        velocity_text = heading_font.render(translate("Velocity") + f": {round(rock.velocity, 2)} m/s", True, (255, 255, 255))
        angle_text = heading_font.render(translate("Angle") + f": {round(math.degrees(rock.angle),2)}°", True, (255, 255, 255))
        x_velocity_text = caption_font.render(translate("X Velocity") + f": {round(rock.ux, 2)} m/s", True, (255, 255, 255))
        y_velocity_text = caption_font.render(translate("Y Velocity") + f": {round(rock.uy - gravity*rock.time, 2)} m/s", True, (255, 255, 255))
        max_height_text = caption_font.render(translate("Max Height") + f": {round((rock.uy**2)/(2*gravity), 2)} m", True, (255, 255, 255))
        time_text = caption_font.render(translate("Time") + f": {round(rock.time, 2)} s", True, (255, 255, 255))
        range_text = caption_font.render(translate("Range") + f": {round((rock.velocity**2 * math.sin(2 * rock.angle)) / gravity, 2)} m", True, (255, 255, 255))

    elif projectile == "Piano":
        velocity_text = heading_font.render(translate("Velocity") + f": {round(piano.velocity, 2)} m/s", True, (255, 255, 255))
        angle_text = heading_font.render(translate("Angle") + f": {round(math.degrees(piano.angle),2)}°", True, (255, 255, 255))
        x_velocity_text = caption_font.render(translate("X Velocity") + f": {round(piano.ux, 2)} m/s", True, (255, 255, 255))
        y_velocity_text = caption_font.render(translate("Y Velocity") + f": {round(piano.uy - gravity*piano.time, 2)} m/s", True, (255, 255, 255))
        max_height_text = caption_font.render(translate("Max Height") + f": {round((piano.uy**2)/(2*gravity), 2)} m", True, (255, 255, 255))
        time_text = caption_font.render(translate("Time") + f": {round(piano.time, 2)} s", True, (255, 255, 255))
        range_text = caption_font.render(translate("Range") + f": {round((piano.velocity**2 * math.sin(2 * piano.angle)) / gravity, 2)} m", True, (255, 255, 255))

    gravity_slider_text = heading_font.render(translate("Gravity") + f": {round(gravity,2)} m/s²", True, (255, 255, 255))
    gravity_text = caption_font.render(translate("Gravity") + f": {round(gravity,2)} m/s²", True, (255, 255, 255))

    #_______________GAME STATE CHECKERS_________________#

    if game_state.get_state() == "main_menu":
        checkmainmenu(event, mouse_pos)
    elif game_state.get_state() == "projectile_menu":
        checkprojectilemenu(event, mouse_pos)
    elif game_state.get_state() == "settings_menu":
        checksettingsmenu(events, mouse_pos)
    elif game_state.get_state() == "stage_menu":
        checkstagemenu(event, mouse_pos)
    elif game_state.get_state() == "simulation":
        checksimulation(events, mouse_pos)
    elif game_state.get_state() == "pause_menu":
        checkpausemenu(events, mouse_pos)


    pygame.display.flip()

pygame.quit()
sys.exit()
