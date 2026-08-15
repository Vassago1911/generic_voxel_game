import sys
sys.dont_write_bytecode = True

from ursina import Audio, Entity, Ursina, Vec2, Vec3, camera, scene, window, held_keys
from src.PLAYER.player import Player
from src.WORLD.voxel import Voxel
import src.WORLD.textures as textures
from src.WORLD.textures import blocks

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

hand = Entity(
    parent=hud_root,
    model="assets/block",
    texture=blocks[textures.current_block_id],
    scale=0.2,
    rotation=Vec3(-10, -10, 10),
    position=Vec2(0.6, -0.6),
)

def update():
    if held_keys["left mouse"] or held_keys["right mouse"]:
        punch.play()
        hand.position = Vec2(0.4, -0.5)
    else:
        hand.position = Vec2(0.6, -0.6)

def generate_base_platform():
    for z in range(20):
        for x in range(20):
            voxel = Voxel(position=(x, 0, z))

app = Ursina()
window.fps_counter.enabled = True
window.exit_button.visible = True

generate_base_platform()
player = Player()

def input(key):
    global hand
    if key.isdigit():
        block_id = int(key)
        if block_id >= len(blocks):
            block_id = len(blocks) - 1
        textures.current_block_id = block_id
        hand.texture = blocks[textures.current_block_id]
    if key == 'quit':
        app.user_exit()

app.run()
