import pygame
from components import Button, InputBox
import random

# Basic colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
CYAN = (0, 255, 255)
BG_COLOR = (20, 20, 40)

class GraphNode:
    def __init__(self, value, x, y):
        self.value = value
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x - 20, y - 20, 40, 40)
        self.dragging = False

class GraphVisualizer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 24)
        self.nodes = []
        self.edges = []
        
        # --- UI Elements ---
        self.add_node_button = Button(320, 50, 120, 50, 'Add Node')
        self.add_edge_button = Button(460, 50, 120, 50, 'Add Edge')
        self.node_input = InputBox(50, 50, 100, 50, "Value")
        self.edge_input1 = InputBox(170, 50, 60, 50, "From")
        self.edge_input2 = InputBox(240, 50, 60, 50, "To")
        self.back_button = Button(680, 580, 100, 50, 'Back')

    def handle_event(self, event):
        self.node_input.handle_event(event)
        self.edge_input1.handle_event(event)
        self.edge_input2.handle_event(event)

        if self.add_node_button.is_clicked(event) and self.node_input.text:
            self.add_node(self.node_input.text)
            self.node_input.text = ""

        if self.add_edge_button.is_clicked(event) and self.edge_input1.text and self.edge_input2.text:
            self.add_edge(self.edge_input1.text, self.edge_input2.text)
            self.edge_input1.text = ""
            self.edge_input2.text = ""

        if self.back_button.is_clicked(event):
            return "DATA_STRUCTURE_MENU"

        for node in self.nodes:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if node.rect.collidepoint(event.pos):
                    node.dragging = True
                    mouse_x, mouse_y = event.pos
                    offset_x = node.x - mouse_x
                    offset_y = node.y - mouse_y
            elif event.type == pygame.MOUSEBUTTONUP:
                node.dragging = False
            elif event.type == pygame.MOUSEMOTION:
                if node.dragging:
                    mouse_x, mouse_y = event.pos
                    node.x = mouse_x + offset_x
                    node.y = mouse_y + offset_y
                    node.rect.center = (node.x, node.y)
        return None

    def add_node(self, value):
        for node in self.nodes:
            if node.value == value:
                return # Node already exists
        
        x = random.randint(50, self.screen.get_width() - 50)
        y = random.randint(150, self.screen.get_height() - 100)
        self.nodes.append(GraphNode(value, x, y))

    def add_edge(self, from_val, to_val):
        from_node = next((n for n in self.nodes if n.value == from_val), None)
        to_node = next((n for n in self.nodes if n.value == to_val), None)

        if from_node and to_node and from_node != to_node:
            # Prevent duplicate edges
            if not any(e == (from_node, to_node) or e == (to_node, from_node) for e in self.edges):
                self.edges.append((from_node, to_node))

    def update(self):
        pass

    def draw(self):
        self.screen.fill(BG_COLOR)
        
        # Draw UI
        self.node_input.draw(self.screen)
        self.edge_input1.draw(self.screen)
        self.edge_input2.draw(self.screen)
        self.add_node_button.draw(self.screen)
        self.add_edge_button.draw(self.screen)
        self.back_button.draw(self.screen)

        # Draw Edges
        for edge in self.edges:
            pygame.draw.line(self.screen, WHITE, (edge[0].x, edge[0].y), (edge[1].x, edge[1].y), 2)

        # Draw Nodes
        for node in self.nodes:
            pygame.draw.circle(self.screen, CYAN, (int(node.x), int(node.y)), 20)
            value_text = self.font.render(node.value, True, BLACK)
            text_rect = value_text.get_rect(center=(node.x, node.y))
            self.screen.blit(value_text, text_rect)
