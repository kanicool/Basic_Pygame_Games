# I hate comments, so there are very few of them here
import pygame
import sys
from sprites import Plane, Meteorite, Boundary
from text import timed_text, button_input
from decimal import Decimal


WHITE = (255, 255,255 )
BLACK = (0, 0, 0)
WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

points = 0
previous_points = 0 
hearts = Decimal('10')
bullets = 0

pygame.init()
pygame.mixer.init()

shoot_sound = pygame.mixer.Sound("sounds/shoot sound.wav")
explode_sound = pygame.mixer.Sound("sounds/explode sound.ogg")
buzzer_sound = pygame.mixer.Sound("sounds/buzzer sound.wav")

plane = Plane()
plane_group = pygame.sprite.Group()
plane_group.add(plane)


bottom_boundary = Boundary(0, HEIGHT - 10, WIDTH, 10)
boundary_group = pygame.sprite.Group()
boundary_group.add(bottom_boundary)


frequency = 600  # Meteor spawn frequency in milliseconds
speed_multiplier = 6  # Initial speed multiplier for meteorites
goal_points = 100  # Points needed to win the level
class Levels:
    current_level = 1 # Making current_level accessible everywhere
    def __init__(self, level=1):
        Levels.current_level = level
       
    def get_level(self):
        level_methods = {
            1: self.level_1,
            2: self.level_2,
        }
        return level_methods.get(Levels.current_level, self.win)()

    def next_level(self):
        Levels.current_level += 1
        return self.get_level()
    
    def win(self):
         pygame.display.set_caption("YOU WINNNNNNN!")
         timed_text(screen, 5, "You have completed all levels!")


    def level_1(self):
        frequency = 600
        speed_multiplier = 6
        bullets = 200
        goal_points = 100
        return frequency, speed_multiplier, bullets, goal_points

    def level_2(self):
        frequency = 600
        speed_multiplier = 6.5
        bullets = 175
        goal_points = 120
        return frequency, speed_multiplier, bullets, goal_points

level_attributes = Levels()

frequency, speed_multiplier, bullets, goal_points = level_attributes.get_level()


level_mode = True
infinite = "infinite"
levels = "levels"
max_level_infinite = False
if button_input(screen, infinite, levels) == infinite:
    caption = f"{points} points, {hearts} hearts"
    level_mode = False
else:   
    caption = f"{points} points, {hearts} hearts, {goal_points - points} to victory, {bullets} bullets left"


bullets_group = pygame.sprite.Group()
meteorites_group = pygame.sprite.Group()
METEOR_EVENT = pygame.USEREVENT + 1

meteorites_group.add(Meteorite(speed_multiplier))
pygame.time.set_timer(METEOR_EVENT, frequency)



background = pygame.image.load("images/space background.jfif")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))


pygame.display.set_caption(caption)

pygame.mouse.set_visible(False)
pygame.event.set_grab(True) # This will keep the mouse inside the game window
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if level_mode is True and bullets > 0:
                    bullet = plane.shoot()
                    shoot_sound.play()
                    bullets_group.add(bullet)
                    bullets -= 1
                else:
                    bullet = plane.shoot()
                    shoot_sound.play()
                    bullets_group.add(bullet)
        ## God Mode
        # elif level_mode is False:
        #     bullet = plane.shoot()
        #     shoot_sound.play()
        #     bullets_group.add(bullet)

        elif event.type == METEOR_EVENT:
            #print("New meteor spawned")
            new_meteor = Meteorite(speed_multiplier)
            meteorites_group.add(new_meteor)
            #print(f"Total meteors: {len(meteorites_group.sprites())}")

    bullets_group.update()
    meteorites_group.update()
    plane_group.update()

    plane_sprite = plane_group.sprites()[0]

    collisions = pygame.sprite.groupcollide(bullets_group, meteorites_group, True, False)
    for bullet, meteorite_list in collisions.items():
        for meteorite in meteorite_list:
            meteorite.decrease_health(1)
            explode_sound.play()
            # playsound("Shooter/sounds/explode sound.ogg")
            points += meteorite.points


    # Update caption based on game mode
    if level_mode:
        caption = f"{points} points, {hearts} hearts, {goal_points - points} to victory, {bullets} bullets left, level {Levels.current_level}"
    else:
        caption = f"{points} points, {hearts} hearts"
    pygame.display.set_caption(caption)

    plane_collided_meteors = pygame.sprite.spritecollide(plane_sprite, meteorites_group, True)


    for meteor in plane_collided_meteors:
        hearts -= Decimal('1.5')  # Using Decimal for consistency
        buzzer_sound.play()
        points += meteor.points
    
    meteors_passed = pygame.sprite.groupcollide(meteorites_group, boundary_group, True, False) 
    for meteor in meteors_passed.keys():
        hearts -= meteor.hearts_decrease
        buzzer_sound.play()

    if hearts <= 0:
        if level_mode is True:
            pygame.display.set_caption("LOOOOSER!!!!!!")
            timed_text(screen, 5, f"YOU LOSE, only {points} points")
        elif level_mode is False and points > 300:
            pygame.display.set_caption("Thats Really Good")
            timed_text(screen, 5, f"Fantastic job! {points} points!")
        elif level_mode is False and points > 150:
            pygame.display.set_caption("Pretty good but you still LOST")
            timed_text(screen, 5, f"Nice job, {points} points")
        else:
            pygame.display.set_caption("ur not that good at this game")
            timed_text(screen, 5, f"bruh only {points} points")
        break

    if points >= goal_points and level_mode is True:
        try:
            # Clear all sprites before setting up next level
            bullets_group.empty()
            meteorites_group.empty()  # Clear existing meteors for new level
            
            pygame.display.set_caption("YOU WINNNNNNN!")
            hearts = Decimal('10')
            points = 0
            frequency, speed_multiplier, bullets, goal_points = level_attributes.next_level()
           
            pygame.time.set_timer(METEOR_EVENT, 100000) # A bunch of meteors would spawn at once otherwise
            timed_text(screen, 5, "On the next level!")
            
            # meteorites_group.add(Meteorite(speed_multiplier))
            pygame.time.set_timer(METEOR_EVENT, frequency)
            continue
        except TypeError:
            level_attributes.win()
            break


    elif level_mode is False and points != previous_points:
    
        ## spawn_delay calculation for infinite mode
        spawn_delay = max(600 - 100 * (int(points) // 100), 250)  

        pygame.time.set_timer(METEOR_EVENT, spawn_delay)
        previous_points = points  


    # Draw background first, then sprites on top
    screen.blit(background, (0, 0))    # First draw the background
    meteorites_group.draw(screen)      # Then draw the meteors
    bullets_group.draw(screen)         # Then the bullets
    plane_group.draw(screen)           # Finally draw the plane on top


    pygame.display.flip()
    pygame.display.update()
    clock.tick(60)


pygame.quit()
sys.exit()

