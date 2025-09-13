import pygame
from components import Button

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BG_COLOR = (20, 20, 40)

class MainMenu:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.Font(None, 100)
        self.title = self.font_title.render("Visual DS", True, WHITE)
        self.title_rect = self.title.get_rect(center=(screen.get_width() / 2, screen.get_height() / 2 - 100))
        self.ds_button = Button(screen.get_width() / 2 - 150, screen.get_height() / 2, 300, 50, 'Data Structures')

    def handle_event(self, event):
        if self.ds_button.is_clicked(event):
            return "DATA_STRUCTURE_MENU"
        return None

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        self.screen.blit(self.title, self.title_rect)
        self.ds_button.draw(self.screen)

class DataStructureMenu:
    def __init__(self, screen):
        self.screen = screen
        self.buttons = []
        self.data_structures = ["Array", "Stack", "Queue", "Tree", "Graph", "Heap"]
        x_pos = screen.get_width() / 2 - 100
        y_pos = 100
        for ds in self.data_structures:
            button = Button(x_pos, y_pos, 200, 50, ds)
            self.buttons.append(button)
            y_pos += 70

    def handle_event(self, event):
        for button in self.buttons:
            if button.is_clicked(event):
                if button.text == "Stack":
                    return "STACK_VISUALIZER"
                if button.text == "Queue":
                    return "QUEUE_VISUALIZER"
                if button.text == "Array":
                    return "ARRAY_VISUALIZER"
                if button.text == "Tree":
                    return "TREE_VISUALIZER"
                if button.text == "Graph":
                    return "GRAPH_VISUALIZER"
                if button.text == "Heap":
                    return "HEAP_MENU"
        return None

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        for button in self.buttons:
            button.draw(self.screen)

class HeapMenu:
    def __init__(self, screen):
        self.screen = screen
        self.min_heap_button = Button(screen.get_width() / 2 - 100, 200, 200, 50, 'Min Heap')
        self.max_heap_button = Button(screen.get_width() / 2 - 100, 300, 200, 50, 'Max Heap')
        self.back_button = Button(screen.get_width() / 2 - 100, 400, 200, 50, 'Back')

    def handle_event(self, event):
        if self.min_heap_button.is_clicked(event):
            return "MIN_HEAP"
        if self.max_heap_button.is_clicked(event):
            return "MAX_HEAP"
        if self.back_button.is_clicked(event):
            return "DATA_STRUCTURE_MENU"
        return None

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        self.min_heap_button.draw(self.screen)
        self.max_heap_button.draw(self.screen)
        self.back_button.draw(self.screen)
