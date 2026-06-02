class Scene:
    def __init__(self, textures):
        self.textures = textures
        
    def __str__(self):
        return "\n".join(str(t) for t in self.textures)