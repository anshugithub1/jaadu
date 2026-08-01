import time

from agent.mouse_controller import mouse

print("Moving in 3 seconds...")

time.sleep(3)

mouse.move(
    normalized_x=0.5,
    normalized_y=0.5,
)

print("Done.")