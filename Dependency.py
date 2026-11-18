class Projector:
    def show_movie(self, title: str):
        print(f"Showing: {title}")

class Title:
    def __init__(self, text:str):
        self.text = text
        
    def show_title(self, projector_device: Projector):
        projector_device.show_movie(self.text)

hp = Projector()
movie_title = Title("Abbot Elementary") 

movie_title.show_title(hp)
