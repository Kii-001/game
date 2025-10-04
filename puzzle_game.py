from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from random import shuffle
from kivy.core.window import Window

class PuzzlePiece(Button):
    def __init__(self, number, **kwargs):
        super().__init__(**kwargs)
        self.number = number
        self.text = str(number) if number != 0 else ""
        self.font_size = 40

class PuzzleGame(GridLayout):
    def __init__(self, size=4, **kwargs):
        super().__init__(**kwargs)
        self.size = size
        self.cols = size
        self.spacing = [2, 2]
        self.pieces = []
        self.empty_pos = (size-1, size-1)
        self.create_board()
        self.shuffle_board()

    def create_board(self):
        self.pieces = []
        self.clear_widgets()
        
        numbers = list(range(1, self.size*self.size)) + [0]
        for i in range(self.size):
            for j in range(self.size):
                index = i * self.size + j
                piece = PuzzlePiece(numbers[index])
                piece.pos = (i, j)
                piece.bind(on_press=self.on_piece_click)
                self.pieces.append(piece)
                self.add_widget(piece)

    def shuffle_board(self):
        numbers = [piece.number for piece in self.pieces if piece.number != 0]
        shuffle(numbers)
        numbers.append(0)
        
        for index, piece in enumerate(self.pieces):
            piece.number = numbers[index]
            piece.text = str(numbers[index]) if numbers[index] != 0 else ""
        
        self.empty_pos = (self.size-1, self.size-1)

    def on_piece_click(self, instance):
        clicked_pos = instance.pos
        
        # Cek apakah kotak yang diklik bersebelahan dengan kotak kosong
        if ((abs(clicked_pos[0] - self.empty_pos[0]) == 1 and clicked_pos[1] == self.empty_pos[1]) or
            (abs(clicked_pos[1] - self.empty_pos[1]) == 1 and clicked_pos[0] == self.empty_pos[0])):
            
            # Tukar posisi
            empty_piece = next(p for p in self.pieces if p.pos == self.empty_pos)
            
            # Update teks
            empty_piece.text = instance.text
            empty_piece.number = instance.number
            instance.text = ""
            instance.number = 0
            
            # Update posisi kosong
            self.empty_pos = clicked_pos
            
            # Cek apakah puzzle sudah terselesaikan
            if self.check_win():
                self.parent.show_win_message()

    def check_win(self):
        for i, piece in enumerate(self.pieces[:-1]):
            if piece.number != i + 1:
                return False
        return True

class PuzzleApp(App):
    def build(self):
        self.title = 'Game Puzzle Angka'
        main_layout = BoxLayout(orientation='vertical', spacing=10, padding=10)
        
        self.game = PuzzleGame(size=4)
        main_layout.add_widget(self.game)
        
        self.win_label = Label(text="", size_hint=(1, 0.1))
        main_layout.add_widget(self.win_label)
        
        restart_btn = Button(text="Acak Ulang", size_hint=(1, 0.1))
        restart_btn.bind(on_press=self.restart_game)
        main_layout.add_widget(restart_btn)
        
        return main_layout
    
    def show_win_message(self):
        self.win_label.text = "Selamat! Anda menang!"
    
    def restart_game(self, instance):
        self.win_label.text = ""
        self.game.shuffle_board()

if __name__ == '__main__':
    Window.clearcolor = (0.9, 0.9, 0.9, 1)
    PuzzleApp().run()

