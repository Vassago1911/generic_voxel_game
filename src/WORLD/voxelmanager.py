class VoxelManager():
    def __init__(self):
        self.all_voxel_blocks = []

    def register_voxel(self,voxel):
        self.all_voxel_blocks = self.all_voxel_blocks + [ voxel ]


global_voxel_manager = VoxelManager()
