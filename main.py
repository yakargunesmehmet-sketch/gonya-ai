from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
from kivy.core.window import Window
from gonya_engine import GonyaAI
from ui_theme import ThemeManager
import json
import os

Window.size = (400, 700)

class GonyaAIApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.gonya = GonyaAI()
        self.theme_manager = ThemeManager()
        self.chat_history = []
        self.load_theme()

    def load_theme(self):
        """Tema yükle"""
        if os.path.exists('config.json'):
            with open('config.json', 'r', encoding='utf-8') as f:
                config = json.load(f)
                theme = config.get('theme', 'ottoman')
                self.theme_manager.set_theme(theme)

    def build(self):
        """Uygulamayı oluştur"""
        self.title = 'Gonya AI - Selamün aleyküm!'
        
        # Ana layout
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        main_layout.canvas.before.clear()
        
        # Chat ekranı
        scroll = ScrollView()
        self.chat_display = Label(text='', markup=True, size_hint_y=None)
        self.chat_display.bind(texture_size=self.chat_display.setter('size'))
        scroll.add_widget(self.chat_display)
        main_layout.add_widget(scroll)
        
        # Input alanı
        input_layout = BoxLayout(orientation='horizontal', size_hint_y=0.15, spacing=5)
        self.text_input = TextInput(multiline=False, hint_text='Yazını yaz...')
        send_button = Button(text='Gönder', size_hint_x=0.3)
        send_button.bind(on_press=self.send_message)
        input_layout.add_widget(self.text_input)
        input_layout.add_widget(send_button)
        
        main_layout.add_widget(input_layout)
        
        # Ayarlar butonu
        settings_button = Button(text='⚙️ Ayarlar', size_hint_y=0.1)
        settings_button.bind(on_press=self.show_settings)
        main_layout.add_widget(settings_button)
        
        return main_layout

    def send_message(self, instance):
        """Mesaj gönder"""
        user_input = self.text_input.text.strip()
        if not user_input:
            return
        
        # Kullanıcı mesajını ekle
        self.chat_history.append(('user', user_input))
        
        # Çıkış kontrolü
        if self.gonya.sogut_cikis_kontrol(user_input):
            response = self.gonya.konus(user_input)
            self.chat_history.append(('bot', response))
            self.update_chat_display()
            self.stop()
            return
        
        # Bot yanıtı al
        response = self.gonya.konus(user_input)
        self.chat_history.append(('bot', response))
        
        # Ekranı güncelle
        self.update_chat_display()
        self.text_input.text = ''

    def update_chat_display(self):
        """Chat ekranını güncelle"""
        text = ""
        for sender, message in self.chat_history:
            if sender == 'user':
                text += f"[b][color=0099ff]Sen:[/color][/b] {message}\n\n"
            else:
                text += f"[b][color=ff6600]Gonya:[/color][/b] {message}\n\n"
        self.chat_display.text = text

    def show_settings(self, instance):
        """Ayarlar menüsü"""
        print("Ayarlar menüsü açılıyor...")
        # Dialogs.py'dan tema değiştirme ekranı gösterilecek

if __name__ == '__main__':
    app = GonyaAIApp()
    app.run()
