from utils.blocks import *
from model.scene import *
from model.texture import *

class PodProcessor:
    def __init__(self, pod_map):
        self.pod_map = pod_map
        
    def pod_processor(self):
        version =        self.pod_map.get(1000, None)
        export_options = self.pod_map.get(1002, None)
        history =        self.pod_map.get(1003, None)
        scene_data =     self.pod_map.get(1001, None)
        
        return self.handle_scene_data(scene_data)
        
    def handle_scene_data(self, scene_data):
        if not scene_data:
            return None
        
        scenes = []
        for scene in scene_data:
            pass
        
        pass
    
    def handle_lights(self):
        pass
    
    def handle_textures(self):
        pass
    
    def handle_cameras(self):
        pass
    
    def handle_materials(self):
        pass
    
    def handle_meshes(self):
        pass