import pygame
import math
from components import Button, InputBox

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
BG_COLOR = (20, 20, 40)
ELEMENT_SPEED = 5

class TreeNode:
    def __init__(self, value, x, y):
        self.value = value
        self.left = None
        self.right = None
        self.rect = pygame.Rect(x - 20, y - 20, 40, 40)
        self.x = x
        self.y = y

class TreeVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.root = None
        
        # --- UI Elements ---
        self.insert_button = Button(200, 50, 100, 50, 'Insert')
        self.delete_button = Button(320, 50, 100, 50, 'Delete')
        self.input_box = InputBox(50, 50, 140, 50)
        self.back_button = Button(680, 580, 100, 50, 'Back')
        
        self.animating_node = None
        self.is_animating = False

    def handle_event(self, event):
        self.input_box.handle_event(event)
        if self.insert_button.is_clicked(event) and self.input_box.text:
            self.insert(int(self.input_box.text))
            self.input_box.text = ""
        if self.delete_button.is_clicked(event) and self.input_box.text:
            self.delete(int(self.input_box.text))
            self.input_box.text = ""
        if self.back_button.is_clicked(event):
            return "DATA_STRUCTURE_MENU"
        return None

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value, 0, 0)
        else:
            self._insert_recursive(self.root, value)
        self._recalculate_positions()

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value, 0, 0)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value, 0, 0)
            else:
                self._insert_recursive(node.right, value)

    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)
        self._recalculate_positions()

    def _delete_recursive(self, node, value):
        if node is None:
            return node
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            min_larger_node = self._find_min(node.right)
            node.value = min_larger_node.value
            node.right = self._delete_recursive(node.right, min_larger_node.value)
        return node

    def _find_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def _recalculate_positions(self):
        if self.root is None:
            return
        
        in_order_nodes = []
        self._in_order_traversal(self.root, in_order_nodes)
        
        total_nodes = len(in_order_nodes)
        horizontal_spacing = self.screen.get_width() / (total_nodes + 1)

        for i, node in enumerate(in_order_nodes):
            node.x = (i + 1) * horizontal_spacing
            node.y = 150 + self._get_depth(self.root, node.value) * 80
            node.rect.center = (node.x, node.y)

    def _in_order_traversal(self, node, result):
        if node:
            self._in_order_traversal(node.left, result)
            result.append(node)
            self._in_order_traversal(node.right, result)

    def _get_depth(self, node, value, depth=0):
        if node is None:
            return -1
        if node.value == value:
            return depth
        
        left_depth = self._get_depth(node.left, value, depth + 1)
        if left_depth != -1:
            return left_depth
            
        return self._get_depth(node.right, value, depth + 1)

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        self.input_box.draw(self.screen)
        self.insert_button.draw(self.screen)
        self.delete_button.draw(self.screen)
        self.back_button.draw(self.screen)
        self._draw_tree(self.root)

    def _draw_tree(self, node):
        if node:
            if node.left:
                pygame.draw.line(self.screen, WHITE, (node.x, node.y), (node.left.x, node.left.y), 2)
                self._draw_tree(node.left)
            if node.right:
                pygame.draw.line(self.screen, WHITE, (node.x, node.y), (node.right.x, node.right.y), 2)
                self._draw_tree(node.right)
            
            pygame.draw.circle(self.screen, CYAN, (node.x, node.y), 20)
            value_text = self.font.render(str(node.value), True, BLACK)
            text_rect = value_text.get_rect(center=(node.x, node.y))
            self.screen.blit(value_text, text_rect)
