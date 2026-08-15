from ursina import Button, scene, color, mouse, destroy
from src.WORLD.textures import blocks
import src.WORLD.textures as textures
from src.WORLD.voxelmanager import global_voxel_manager

class Voxel(Button):
    def __init__(self, position=(0, 0, 0), texture=None):
        c = 0.95
        # Wenn keine Textur übergeben wird, nimm die aus der aktuellen globalen Auswahl
        if texture is None:
            texture = blocks[textures.current_block_id]
        self.default_radius = 0.0

        super().__init__(
            parent=scene,
            position=position,
            model="assets/models/block",
            origin_y=0.5,
            texture=texture,
            color=color.Color(c, c, c, 0.7),
            scale=0.49,
        )

        global_voxel_manager.register_voxel(self)

    def input(self, key):
        if self.hovered:
            if key == "left mouse down":
                # Baut einen neuen Voxel mit der aktuell ausgewählten Textur
                Voxel(position=self.position + mouse.normal, texture=blocks[textures.current_block_id])
            elif key == "right mouse down":
                destroy(self)
