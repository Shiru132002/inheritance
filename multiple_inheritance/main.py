print("--- Multiple Inheritance ---")

class Photographer:
    def take_potos(self):
        return "Can take photos."

class Editor:
    def edit_videos(self):
        return "Can edit videos."

class ContentCreator(Photographer, Editor):
    def __init__(self, name):
        self.name = name
    
    def show_skills(self):
        return f"{self.name}: {self.take_potos()} {self.edit_videos()}"

creator = ContentCreator("Femar")
print(creator.show_skills())
print("-" * 30)