from ursina import load_texture
from panda3d.core import Texture

blocks = [
    load_texture("assets/textures/shimmerstone.png",filtering='nearest'),  # 0
    load_texture("assets/textures/shimmerstone.png",filtering='nearest'),  # 1
    load_texture("assets/textures/redstone.png",filtering='nearest'),  # 2
    load_texture("assets/textures/amberstone.png",filtering='nearest'),   # 3
    load_texture("assets/textures/bluestone.png",filtering='nearest'),   # 4
    load_texture("assets/textures/emeraldstone.png",filtering='nearest'),   # 4
]

current_block_id = 1
