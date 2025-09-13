import pygame
from components import Button, InputBox

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
BG_COLOR = (20, 20, 40)
ELEMENT_SPEED = 10 # Animation speed

class AnimatingElement:
    """A helper class for the element being animated."""
    def __init__(self, value, x, y, target_x, target_y):
        self.value = value
        self.rect = pygame.Rect(x, y, 150, 50)
        self.target_x = target_x
        self.target_y = target_y

class StackVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        
        self.stack_data = []
        self.stack_limit = 8
        
        # --- UI Elements ---
        self.push_button = Button(280, 50, 100, 50, 'Push')
        self.pop_button = Button(400, 50, 100, 50, 'Pop')
        self.input_box = InputBox(50, 50, 140, 50)
        self.back_button = Button(680, 580, 100, 50, 'Back')
        
        # --- Animation State ---
        self.animating_element = None
        self.is_animating = False
        self.animation_type = None # "push" or "pop"

    def handle_event(self, event):
        """Handles events, now triggers animations."""
        self.input_box.handle_event(event)

        if self.push_button.is_clicked(event) and self.input_box.text:
            if len(self.stack_data) < self.stack_limit and not self.is_animating:
                self.trigger_push_animation()
        
        if self.pop_button.is_clicked(event):
            if self.stack_data and not self.is_animating:
                self.trigger_pop_animation()

        if self.back_button.is_clicked(event):
            return "DATA_STRUCTURE_MENU"
        return None

    def trigger_push_animation(self):
        """Starts the push animation."""
        value = int(self.input_box.text)
        self.is_animating = True
        self.animation_type = "push"
        
        start_x = self.input_box.rect.centerx - 75
        start_y = self.input_box.rect.y
        target_y = 550 - len(self.stack_data) * 55
        
        self.animating_element = AnimatingElement(value, start_x, start_y, 425, target_y)
        self.input_box.text = "" # Clear input box

    def trigger_pop_animation(self):
        """Starts the pop animation."""
        value = self.stack_data.pop() # Remove data immediately
        self.is_animating = True
        self.animation_type = "pop"
        
        start_y = 550 - (len(self.stack_data)) * 55
        self.animating_element = AnimatingElement(value, 425, start_y, 425, -100) # Target is off-screen

    def update(self):
        """Moves the element frame by frame during animation."""
        if not self.is_animating:
            # Disable buttons if stack is full/empty
            self.push_button.active = len(self.stack_data) < self.stack_limit
            self.pop_button.active = bool(self.stack_data)
            return

        # Disable all buttons during animation
        self.push_button.active = False
        self.pop_button.active = False
        
        elem = self.animating_element
        
        # Move towards target x
        if elem.rect.x < elem.target_x:
            elem.rect.x += min(ELEMENT_SPEED, elem.target_x - elem.rect.x)
        elif elem.rect.x > elem.target_x:
            elem.rect.x -= min(ELEMENT_SPEED, elem.rect.x - elem.target_x)

        # Move towards target y
        if elem.rect.y < elem.target_y:
            elem.rect.y += min(ELEMENT_SPEED, elem.target_y - elem.rect.y)
        elif elem.rect.y > elem.target_y:
            elem.rect.y -= min(ELEMENT_SPEED, elem.rect.y - elem.target_y)
        
        # Check if animation is finished
        if elem.rect.y == elem.target_y and elem.rect.x == elem.target_x:
            if self.animation_type == "push":
                self.stack_data.append(elem.value) # Add data after animation
            
            # Reset animation state
            self.is_animating = False
            self.animating_element = None

    def draw(self):
        """Draws the stack, UI, and the animating element."""
        self.screen.fill(BG_COLOR)
        
        # Draw UI
        self.input_box.draw(self.screen)
        self.push_button.draw(self.screen)
        self.pop_button.draw(self.screen)
        self.back_button.draw(self.screen)
        
        # Draw stack container and static elements
        pygame.draw.rect(self.screen, WHITE, (400, 100, 200, 500), 3)
        for i, value in enumerate(self.stack_data):
            y_pos = 550 - i * 55
            element_rect = pygame.Rect(425, y_pos, 150, 50)
            pygame.draw.rect(self.screen, CYAN, element_rect)
            value_text = self.font.render(str(value), True, BLACK)
            text_rect = value_text.get_rect(center=element_rect.center)
            self.screen.blit(value_text, text_rect)
            
        # Draw the moving element if it exists
        if self.is_animating and self.animating_element:
            elem = self.animating_element
            pygame.draw.rect(self.screen, CYAN, elem.rect)
            value_text = self.font.render(str(elem.value), True, BLACK)
            text_rect = value_text.get_rect(center=elem.rect.center)
            self.screen.blit(value_text, text_rect)