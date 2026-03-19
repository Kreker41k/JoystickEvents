import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Геймпад не подключен")
    exit()

joystick = pygame.joystick.Joystick(0)
joystick.init()

print(f"Подключен: {joystick.get_name()}")

DEADZONE = 0.1

try:
    while True:
        pygame.event.pump()

        x = joystick.get_axis(0)
        y = joystick.get_axis(1)

        if abs(x) < DEADZONE:
            x = 0
        if abs(y) < DEADZONE:
            y = 0

        print(f"Ось X: {round(x, 2)} | Ось Y: {round(y, 2)}")

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nВыход")
    pygame.quit()