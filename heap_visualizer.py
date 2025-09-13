import pygame
from components import Button, InputBox
import math

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
BG_COLOR = (20, 20, 40)

class HeapVisualizer:
    def __init__(self, screen, heap_type='min'):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.heap = []
        self.node_positions = {}
        self.heap_type = heap_type

        # --- UI Elements ---
        self.insert_button = Button(200, 50, 100, 50, 'Insert')
        extract_text = 'Extract Min' if self.heap_type == 'min' else 'Extract Max'
        self.extract_button = Button(320, 50, 150, 50, extract_text)
        self.input_box = InputBox(50, 50, 140, 50, 'Value')
        self.back_button = Button(680, 580, 100, 50, 'Back')

    def handle_event(self, event):
        self.input_box.handle_event(event)
        if self.insert_button.is_clicked(event) and self.input_box.text:
            self.insert(int(self.input_box.text))
            self.input_box.text = ""
        if self.extract_button.is_clicked(event):
            self.extract()
        if self.back_button.is_clicked(event):
            return "HEAP_MENU"
        return None

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)
        self._recalculate_positions()

    def extract(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            val = self.heap.pop()
        else:
            val = self.heap[0]
            self.heap[0] = self.heap.pop()
            self._heapify_down(0)
        self._recalculate_positions()
        return val

    def _compare(self, a, b):
        if self.heap_type == 'min':
            return a < b
        else:
            return a > b

    def _heapify_up(self, index):
        parent_index = (index - 1) // 2
        if index > 0 and self._compare(self.heap[index], self.heap[parent_index]):
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            self._heapify_up(parent_index)

    def _heapify_down(self, index):
        extreme = index
        left_child = 2 * index + 1
        right_child = 2 * index + 2

        if left_child < len(self.heap) and self._compare(self.heap[left_child], self.heap[extreme]):
            extreme = left_child
        if right_child < len(self.heap) and self._compare(self.heap[right_child], self.heap[extreme]):
            extreme = right_child

        if extreme != index:
            self.heap[index], self.heap[extreme] = self.heap[extreme], self.heap[index]
            self._heapify_down(extreme)

    def _recalculate_positions(self):
        self.node_positions = {}
        if not self.heap:
            return

        def position_node(index, x, y, h_spacing):
            if index < len(self.heap):
                self.node_positions[index] = (x, y)
                left_child = 2 * index + 1
                right_child = 2 * index + 2
                position_node(left_child, x - h_spacing, y + 80, h_spacing / 2)
                position_node(right_child, x + h_spacing, y + 80, h_spacing / 2)

        position_node(0, self.screen.get_width() // 2, 150, self.screen.get_width() / 4)

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        self.input_box.draw(self.screen)
        self.insert_button.draw(self.screen)
        self.extract_button.draw(self.screen)
        self.back_button.draw(self.screen)

        for i, pos in self.node_positions.items():
            # Draw lines to children
            left_child_idx = 2 * i + 1
            right_child_idx = 2 * i + 2
            if left_child_idx in self.node_positions:
                pygame.draw.line(self.screen, WHITE, pos, self.node_positions[left_child_idx], 2)
            if right_child_idx in self.node_positions:
                pygame.draw.line(self.screen, WHITE, pos, self.node_positions[right_child_idx], 2)

        for i, pos in self.node_positions.items():
            # Draw node
            pygame.draw.circle(self.screen, CYAN, pos, 20)
            value_text = self.font.render(str(self.heap[i]), True, BLACK)
            text_rect = value_text.get_rect(center=pos)
            self.screen.blit(value_text, text_rect)
