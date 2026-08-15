import sys
sys.dont_write_bytecode = True

from ursina import Audio, Entity, Ursina, Vec2, Vec3, camera, scene, window, held_keys
from src.PLAYER.player import Player
from src.WORLD.voxel import Voxel
import src.WORLD.textures as textures
from src.WORLD.textures import blocks
from src.WORLD.voxelmanager import global_voxel_manager

punch = Audio("assets/sounds/punch", autoplay=False)
main_root = scene
hud_root = camera.ui

sky = Entity(
    parent=main_root,
    model="sky_dome",
    texture='sky_sunset',
    scale=500,
    double_sided=True,
)

def generate_base_platform():
    for z in range(20):
        for x in range(20):
            voxel = Voxel(position=(x, 0, z))

app = Ursina()
window.fps_counter.enabled = True
# window.exit_button.visible = True
window.vsync = False

generate_base_platform()
player = Player()

hand = Entity(
    parent=camera.ui,
    model="assets/models/block",
    texture=blocks[0],
    scale=0.15,
    double_sided=True,
    rotation=Vec3(70, 30, 0),
    position=Vec2(0.0, 0.0),
)

def update():
    if held_keys["left mouse"] or held_keys["right mouse"]:
        punch.play()
        hand.position = Vec2(0.4, -0.3)
    else:
        hand.position = Vec2(0.5, -0.35)
    if held_keys["wall vision"]:
        pass

def input(key):
    if key.isdigit():
        block_id = int(key)
        if block_id >= len(blocks):
            block_id = len(blocks) - 1
        textures.current_block_id = block_id
    if key == 'quit':
        app.user_exit()

app.run()
