import pygame

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (120, 120, 120)
BUTTON_COLOR = (100, 100, 200)
ACTIVE_COLOR = (150, 150, 220)

class Button:
    """A simple clickable button class."""
    def __init__(self, x, y, width, height, text=''):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = BUTTON_COLOR
        self.text = text
        self.font = pygame.font.Font(None, 32)
        self.active = True # Buttons can be disabled

    def draw(self, screen):
        """Draws the button on the screen."""
        color = self.color if self.active else DARK_GRAY
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)

        if self.text != '':
            text_surface = self.font.render(self.text, True, WHITE)
            text_rect = text_surface.get_rect(center=self.rect.center)
            screen.blit(text_surface, text_rect)

    def is_clicked(self, event):
        """Checks if the button was clicked."""
        if self.active and event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False

class InputBox:
    """An input box for text entry."""
    def __init__(self, x, y, width, height, placeholder=''):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = GRAY
        self.text = ''
        self.placeholder = placeholder
        self.font = pygame.font.Font(None, 32)
        self.active = False

    def handle_event(self, event):
        """Handles events for the input box."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Toggle active state on click
            self.active = self.rect.collidepoint(event.pos)
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                pass
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                self.text += event.unicode

    def update(self):
        pass

    def draw(self, screen):
        """Draws the input box."""
        color = ACTIVE_COLOR if self.active else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        if self.text == '' and not self.active:
            text_surface = self.font.render(self.placeholder, True, DARK_GRAY)
            screen.blit(text_surface, (self.rect.x + 5, self.rect.y + 5))
        else:
            text_surface = self.font.render(self.text, True, BLACK)
            screen.blit(text_surface, (self.rect.x + 5, self.rect.y + 5))