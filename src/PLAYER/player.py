from ursina import Vec2
from src.PLAYER.first_person_controller import FirstPersonController

class Player(FirstPersonController):
    def __init__(self):
        super().__init__()
        jump_height = 2  # Default: 2
        jump_duration = 0.5  # Default: 0.5
        gravity_scale = 0.2  # Default: 1
        mouse_sensitivity : Vec2 = Vec2(120, 120)  # Default: (40,40)
        run_speed = 10  # Default: 5
        self.jump_height = jump_height
        self.jump_up_duration = jump_duration
        self.mouse_sensitivity = mouse_sensitivity
        self.speed = run_speed
        self.gravity = gravity_scale
