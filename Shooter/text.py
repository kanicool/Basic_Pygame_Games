import pygame
import time



GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)


def text(screen, x, y, size, color, text):
  font = pygame.font.Font(None, size)
  lines = text.split('\n')  # Handle line breaks
  line_height = font.get_linesize()

  for i, line in enumerate(lines):
      text_surface = font.render(line, True, color)
      screen.blit(text_surface, (x, y + i * line_height))



def timed_text(screen, duration, repeated_text):
    end_time = time.time() + duration
    while time.time() < end_time:
        screen.fill(GREEN)
        text_x = 400 - len(repeated_text) * 10  
        text_y = 275  
        text(screen, text_x, text_y, 50, BLACK, repeated_text)
        pygame.display.flip()


def button_input(screen, text1, text2):
    button1 = pygame.Rect(250, 100, 300, 100)
    button2 = pygame.Rect(250, 350, 300, 100)

    entering = True
    while entering:
        screen.fill(GREEN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button1.collidepoint(event.pos):
                    return text1 #signin

                elif button2.collidepoint(event.pos):
                    return text2 #signup

        pygame.draw.rect(screen, BLUE, button1)
        pygame.draw.rect(screen, BLUE, button2)

        text(screen, button1.centerx - 60, button1.centery - 15, 50, BLACK, text1)
        text(screen, button2.centerx - 60, button2.centery - 15, 50, BLACK, text2)

        pygame.display.flip()
