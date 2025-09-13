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
    def __init__(self, value, x, y, target_x, target_y, width, height):
        self.value = value
        self.rect = pygame.Rect(x, y, width, height)
        self.target_x = target_x
        self.target_y = target_y

class QueueVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        
        self.queue_data = []
        self.queue_limit = 12 # Set the limit to 12
        
        # --- UI Elements ---
        self.enqueue_button = Button(280, 50, 120, 50, 'Enqueue')
        self.dequeue_button = Button(420, 50, 120, 50, 'Dequeue')
        self.input_box = InputBox(50, 50, 140, 50, 'Value')
        self.back_button = Button(680, 580, 100, 50, 'Back')
        
        # --- Animation State ---
        self.animating_element = None
        self.is_animating = False
        self.animation_type = None # "enqueue" or "dequeue"
        self.is_shifting = False
        self.shifting_elements = []

        # --- Layout ---
        self.container_rect = pygame.Rect(80, 280, 640, 90)

    def handle_event(self, event):
        self.input_box.handle_event(event)

        # Only allow enqueue if not animating and queue is not full
        if self.enqueue_button.is_clicked(event) and self.input_box.text and not self.is_animating and len(self.queue_data) < self.queue_limit:
            self.trigger_enqueue_animation()
        
        if self.dequeue_button.is_clicked(event) and self.queue_data and not self.is_animating:
            self.trigger_dequeue_animation()

        if self.back_button.is_clicked(event):
            self.queue_data = [] # Reset on exit
            self.is_shifting = False
            self.shifting_elements = []
            return "DATA_STRUCTURE_MENU"
        return None

    def _get_layout(self, num_elements):
        if num_elements == 0:
            return 100, 10, self.container_rect.y + 20, 50 # element_width, spacing, y_pos, element_height

        container_width = self.container_rect.width - 20 # padding
        
        # If elements don't fit with default size, shrink them
        if num_elements * 110 > container_width:
            element_width = (container_width / num_elements) * 0.9
            spacing = (container_width / num_elements) * 0.1
        else:
            element_width = 100
            spacing = 10
        
        element_height = 50
        y_pos = self.container_rect.centery - element_height / 2
        
        return element_width, spacing, y_pos, element_height

    def trigger_enqueue_animation(self):
        try:
            value = int(self.input_box.text)
        except ValueError:
            self.input_box.text = ""
            return

        self.is_animating = True
        self.animation_type = "enqueue"
        
        num_elements_after = len(self.queue_data) + 1
        elem_w, spacing, y_pos, elem_h = self._get_layout(num_elements_after)

        start_x = self.input_box.rect.centerx - elem_w / 2
        start_y = self.input_box.rect.y
        
        # Target position will be where the new element will be in the updated layout
        target_x = self.container_rect.x + 10 + (len(self.queue_data)) * (elem_w + spacing)
        
        self.animating_element = AnimatingElement(value, start_x, start_y, target_x, y_pos, elem_w, elem_h)
        self.input_box.text = ""

    def trigger_dequeue_animation(self):
        if self.is_shifting: return # Don't allow during shift
        elem_w, _, y_pos, elem_h = self._get_layout(len(self.queue_data))
        value = self.queue_data[0] # Don't pop yet, pop after animation
        self.is_animating = True
        self.animation_type = "dequeue"
        
        start_x = self.container_rect.x + 10
        self.animating_element = AnimatingElement(value, start_x, y_pos, start_x, y_pos - 100, elem_w, elem_h)

    def trigger_shift_animation(self):
        self.is_shifting = True
        self.shifting_elements = []
        
        num_elements = len(self.queue_data)
        if num_elements == 0:
            self.is_shifting = False
            return

        new_elem_w, new_spacing, new_y_pos, new_elem_h = self._get_layout(num_elements)
        old_elem_w, old_spacing, old_y_pos, _ = self._get_layout(num_elements + 1)

        for i, value in enumerate(self.queue_data):
            current_x = self.container_rect.x + 10 + (i + 1) * (old_elem_w + old_spacing)
            target_x = self.container_rect.x + 10 + i * (new_elem_w + new_spacing)
            
            # Create an animating element for the shift
            elem = AnimatingElement(value, current_x, old_y_pos, target_x, new_y_pos, old_elem_w, new_elem_h)
            self.shifting_elements.append(elem)


    def update(self):
        if not self.is_animating and not self.is_shifting:
            self.enqueue_button.active = len(self.queue_data) < self.queue_limit
            self.dequeue_button.active = bool(self.queue_data)
            return

        self.enqueue_button.active = False
        self.dequeue_button.active = False
        
        if self.is_animating:
            elem = self.animating_element
            
            # Move X
            if elem.rect.x < elem.target_x:
                elem.rect.x += min(ELEMENT_SPEED, elem.target_x - elem.rect.x)
            elif elem.rect.x > elem.target_x:
                elem.rect.x -= min(ELEMENT_SPEED, elem.rect.x - elem.target_x)
            # Move Y
            if elem.rect.y < elem.target_y:
                elem.rect.y += min(ELEMENT_SPEED, elem.target_y - elem.rect.y)
            elif elem.rect.y > elem.target_y:
                elem.rect.y -= min(ELEMENT_SPEED, elem.rect.y - elem.target_y)
            
            # Animation finished
            if abs(elem.rect.x - elem.target_x) < ELEMENT_SPEED and abs(elem.rect.y - elem.target_y) < ELEMENT_SPEED:
                elem.rect.topleft = (elem.target_x, elem.target_y) # Snap to final position
                if self.animation_type == "enqueue":
                    self.queue_data.append(elem.value)
                    self.is_animating = False
                    self.animating_element = None
                elif self.animation_type == "dequeue":
                    self.queue_data.pop(0)
                    self.is_animating = False
                    self.animating_element = None
                    self.trigger_shift_animation() # Start shifting after dequeue
        
        elif self.is_shifting:
            finished_shifting_count = 0
            for elem in self.shifting_elements:
                # Move X
                if elem.rect.x < elem.target_x:
                    elem.rect.x += min(ELEMENT_SPEED, elem.target_x - elem.rect.x)
                elif elem.rect.x > elem.target_x:
                    elem.rect.x -= min(ELEMENT_SPEED, elem.rect.x - elem.target_x)
                
                if abs(elem.rect.x - elem.target_x) < ELEMENT_SPEED:
                    elem.rect.x = elem.target_x # Snap
                    finished_shifting_count += 1
            
            if finished_shifting_count == len(self.shifting_elements):
                self.is_shifting = False
                self.shifting_elements = []


    def draw(self):
        self.screen.fill(BG_COLOR)
        
        self.input_box.draw(self.screen)
        self.enqueue_button.draw(self.screen)
        self.dequeue_button.draw(self.screen)
        self.back_button.draw(self.screen)
        
        # Draw queue container
        pygame.draw.rect(self.screen, WHITE, self.container_rect, 3)
        
        if self.is_shifting:
            # Draw shifting elements
            for elem in self.shifting_elements:
                pygame.draw.rect(self.screen, CYAN, elem.rect)
                font_size = 36 if elem.rect.width > 40 else int(elem.rect.width * 0.8)
                font = pygame.font.Font(None, font_size)
                value_text = font.render(str(elem.value), True, BLACK)
                text_rect = value_text.get_rect(center=elem.rect.center)
                self.screen.blit(value_text, text_rect)
            return # Don't draw old static elements while shifting

        num_elements_for_layout = len(self.queue_data)
        if self.is_animating and self.animation_type == 'enqueue':
             # Use layout for after the element is added
            num_elements_for_layout += 1

        elem_w, spacing, y_pos, elem_h = self._get_layout(num_elements_for_layout)

        # Draw static elements
        for i, value in enumerate(self.queue_data):
            # Don't draw the element that is currently being dequeued
            if self.is_animating and self.animation_type == 'dequeue' and i == 0:
                continue

            x_pos = self.container_rect.x + 10 + i * (elem_w + spacing)
            element_rect = pygame.Rect(x_pos, y_pos, elem_w, elem_h)
            pygame.draw.rect(self.screen, CYAN, element_rect)
            
            # Shrink font if elements are too small
            font_size = 36 if elem_w > 40 else int(elem_w * 0.8)
            font = pygame.font.Font(None, font_size)
            value_text = font.render(str(value), True, BLACK)
            text_rect = value_text.get_rect(center=element_rect.center)
            self.screen.blit(value_text, text_rect)
            
        # Draw animating element
        if self.is_animating and self.animating_element:
            elem = self.animating_element
            # Update animating element's size to match the new layout
            elem.rect.width, elem.rect.height = elem_w, elem_h
            pygame.draw.rect(self.screen, CYAN, elem.rect)
            
            font_size = 36 if elem.rect.width > 40 else int(elem.rect.width * 0.8)
            font = pygame.font.Font(None, font_size)
            value_text = font.render(str(elem.value), True, BLACK)
            text_rect = value_text.get_rect(center=elem.rect.center)
            self.screen.blit(value_text, text_rect)
