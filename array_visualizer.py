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
        self.rect = pygame.Rect(x, y, 100, 50)
        self.target_x = target_x
        self.target_y = target_y

class ArrayVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.array = []
        self.max_size = 15
        self.state = 'defining_size' # 'defining_size' or 'manipulating'

        # --- UI Elements for 'defining_size' state ---
        self.size_input = InputBox(50, 50, 140, 50, 'Size (<=15)')
        self.create_button = Button(200, 50, 100, 50, 'Create')

        # --- UI Elements for 'manipulating' state ---
        self.value_input = InputBox(50, 50, 140, 50, 'Value')
        self.insert_button = Button(200, 50, 100, 50, 'Insert')
        self.delete_button = Button(310, 50, 100, 50, 'Delete')
        self.delete_index_input = InputBox(420, 50, 140, 50, 'Index to Del')
        
        self.back_button = Button(680, 580, 100, 50, 'Back')
        
        self.element_width = 60
        self.element_height = 60
        self.start_x = 50
        self.y_pos = 250

    def _reset(self):
        self.array = []
        self.state = 'defining_size'
        self.size_input.text = ""
        self.value_input.text = ""
        self.delete_index_input.text = ""

    def handle_event(self, event):
        if self.back_button.is_clicked(event):
            self._reset()
            return "DATA_STRUCTURE_MENU"

        if self.state == 'defining_size':
            self.size_input.handle_event(event)
            if self.create_button.is_clicked(event) and self.size_input.text:
                try:
                    size = int(self.size_input.text)
                    if 0 < size <= self.max_size:
                        self.array = [None] * size
                        self.state = 'manipulating'
                        self._calculate_layout(size)
                    else:
                        self.size_input.text = "" # Clear invalid input
                except ValueError:
                    self.size_input.text = "" # Clear invalid input
        
        elif self.state == 'manipulating':
            self.value_input.handle_event(event)
            self.delete_index_input.handle_event(event)

            if self.insert_button.is_clicked(event) and self.value_input.text:
                self.insert()
            if self.delete_button.is_clicked(event) and self.delete_index_input.text:
                self.delete()
        
        return None

    def _calculate_layout(self, size):
        if size == 0: return
        total_width = self.screen.get_width() - 100 # margins
        self.element_width = (total_width / size) * 0.8 # 80% for box, 20% for spacing
        self.element_height = self.element_width
        spacing = (total_width / size) * 0.2
        self.start_x = 50
        # Recalculate start_x to center the array
        actual_total_width = size * (self.element_width + spacing) - spacing
        self.start_x = (self.screen.get_width() - actual_total_width) / 2


    def insert(self):
        try:
            value = int(self.value_input.text)
            
            # Find the first available contiguous index
            next_contiguous_index = -1
            for i, val in enumerate(self.array):
                if val is None:
                    next_contiguous_index = i
                    break
            
            if next_contiguous_index != -1:
                self.array[next_contiguous_index] = value
            else:
                print("Array is full")

            self.value_input.text = ""
        except ValueError:
            self.value_input.text = ""

    def delete(self):
        index_str = self.delete_index_input.text

        try:
            if index_str: # Delete by index
                index = int(index_str)
                if 0 <= index < len(self.array) and self.array[index] is not None:
                    # Shift elements to the left
                    for i in range(index, len(self.array) - 1):
                        self.array[i] = self.array[i+1]
                    self.array[-1] = None
                else:
                    print("Invalid index or element is already None")
            
            self.delete_index_input.text = ""
        except ValueError:
            self.delete_index_input.text = ""

    def update(self):
        if self.state == 'defining_size':
            self.size_input.update()
        else:
            self.value_input.update()
            self.delete_index_input.update()

    def draw(self):
        self.screen.fill((255, 255, 255))
        self.back_button.draw(self.screen)

        if self.state == 'defining_size':
            self.size_input.draw(self.screen)
            self.create_button.draw(self.screen)
            title_text = self.font.render("Define Array Size", True, (0,0,0))
            self.screen.blit(title_text, (self.screen.get_width() // 2 - title_text.get_width() // 2, 10))

        elif self.state == 'manipulating':
            self.value_input.draw(self.screen)
            self.insert_button.draw(self.screen)
            self.delete_button.draw(self.screen)
            self.delete_index_input.draw(self.screen)

            spacing = 0
            if len(self.array) > 1:
                spacing = (self.screen.get_width() - 100 - (len(self.array) * self.element_width)) / (len(self.array) - 1)
            
            for i, val in enumerate(self.array):
                x = self.start_x + i * (self.element_width + spacing)
                
                rect = pygame.Rect(x, self.y_pos, self.element_width, self.element_height)
                pygame.draw.rect(self.screen, (0, 0, 0), rect, 2)

                if val is not None:
                    val_text = self.font.render(str(val), True, (0, 0, 0))
                    text_rect = val_text.get_rect(center=rect.center)
                    self.screen.blit(val_text, text_rect)

                index_text = self.font.render(str(i), True, (0, 0, 0))
                self.screen.blit(index_text, (x + self.element_width / 2 - index_text.get_width() / 2, self.y_pos + self.element_height + 5))
