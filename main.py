import pygame
import asyncio
from screens import MainMenu, DataStructureMenu, HeapMenu
from stack_visualizer import StackVisualizer
from queue_visualizer import QueueVisualizer
from array_visualizer import ArrayVisualizer
from tree_visualizer import TreeVisualizer
from graph_visualizer import GraphVisualizer
from heap_visualizer import HeapVisualizer

async def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 650))
    pygame.display.set_caption("DSA Visualizer")
    
    screens = {
        "MAIN_MENU": MainMenu(screen),
        "DATA_STRUCTURE_MENU": DataStructureMenu(screen),
        "STACK_VISUALIZER": StackVisualizer(screen),
        "QUEUE_VISUALIZER": QueueVisualizer(screen),
        "ARRAY_VISUALIZER": ArrayVisualizer(screen),
        "TREE_VISUALIZER": TreeVisualizer(screen),
        "GRAPH_VISUALIZER": GraphVisualizer(screen),
        "HEAP_MENU": HeapMenu(screen),
        "MIN_HEAP": HeapVisualizer(screen, 'min'),
        "MAX_HEAP": HeapVisualizer(screen, 'max')
    }
    current_screen_name = "MAIN_MENU"
    current_screen = screens[current_screen_name]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            new_screen = current_screen.handle_event(event)
            if new_screen:
                # Reset screen if it's a visualizer before switching
                if hasattr(current_screen, '_reset'):
                    current_screen._reset()
                current_screen_name = new_screen
                current_screen = screens[current_screen_name]

        current_screen.update()
        current_screen.draw()

        pygame.display.flip()
        await asyncio.sleep(0)

if __name__ == '__main__':
    asyncio.run(main())