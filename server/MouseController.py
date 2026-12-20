"""
'main.py'
import threading
import MouseController
import network

network_thread = threading.Thread(target=network.run,daemon=True)

network_thread.start()

MouseController.run()
"""

import pygame
import state
from pynput.mouse import Button, Controller
from pynput import keyboard

pygame.init()

clock = pygame.time.Clock()

W=pygame.display.Info().current_w
H=pygame.display.Info().current_h

def on_press(key):
    global running
    if key == keyboard.Key.esc:
        running = False
        return False

def run():
    global running
    mouse = Controller()

    running = True
    pressed=False
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    while running:
        packet = dict(state.latest_packet)
        

        X = packet["x"] * W
        Y = packet["y"] * H
        if packet["buttons"] == 1:
            mouse.position = (X, Y)
            if not pressed:
                mouse.press(Button.left)
                pressed = True
        elif packet["buttons"] == 0 and pressed:
            mouse.release(Button.left)
            pressed = False
        clock.tick(60)
    if pressed:
        mouse.release(Button.left)

    listener.join()