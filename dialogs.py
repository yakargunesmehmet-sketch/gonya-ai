"""
Dialogs - Popup pencereleri ve ayarlar menüsü
"""

from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.switch import Switch

class SettingsDialog(Popup):
    def __init__(self, app_instance, **kwargs):
        super().__init__(**kwargs)
        self.app = app_instance
        self.title = "Ayarlar"
        self.size_hint = (0.9, 0.8)
        
        # Ana layout
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Tema seçimi
        theme_layout = BoxLayout(size_hint_y=0.3, spacing=10)
        theme_label = Label(text='Tema Seç:', size_hint_x=0.4)
        self.theme_spinner = Spinner(
            text='Ottoman',
            values=('Ottoman', 'Dark', 'Default'),
            size_hint_x=0.6
        )
        theme_layout.add_widget(theme_label)
        theme_layout.add_widget(self.theme_spinner)
        layout.add_widget(theme_layout)
        
        # Bildirimler
        notif_layout = BoxLayout(size_hint_y=0.3, spacing=10)
        notif_label = Label(text='Bildirimleri Aç:', size_hint_x=0.4)
        self.notif_switch = Switch(active=True, size_hint_x=0.6)
        notif_layout.add_widget(notif_label)
        notif_layout.add_widget(self.notif_switch)
        layout.add_widget(notif_layout)
        
        # Chat geçmişi
        history_layout = BoxLayout(size_hint_y=0.3, spacing=10)
        history_label = Label(text='Chat Geçmişi Kaydet:', size_hint_x=0.4)
        self.history_switch = Switch(active=True, size_hint_x=0.6)
        history_layout.add_widget(history_label)
        history_layout.add_widget(self.history_switch)
        layout.add_widget(history_layout)
        
        # Butonlar
        button_layout = BoxLayout(size_hint_y=0.2, spacing=10)
        save_button = Button(text='Kaydet')
        cancel_button = Button(text='İptal')
        save_button.bind(on_press=self.save_settings)
        cancel_button.bind(on_press=self.dismiss)
        button_layout.add_widget(save_button)
        button_layout.add_widget(cancel_button)
        layout.add_widget(button_layout)
        
        self.content = layout
    
    def save_settings(self, instance):
        """Ayarları kaydet"""
        theme = self.theme_spinner.text.lower()
        self.app.theme_manager.set_theme(theme)
        self.dismiss()

class InfoDialog(Popup):
    def __init__(self, title, message, **kwargs):
        super().__init__(**kwargs)
        self.title = title
        self.size_hint = (0.8, 0.5)
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        info_label = Label(text=message, size_hint_y=0.8)
        layout.add_widget(info_label)
        
        close_button = Button(text='Kapat', size_hint_y=0.2)
        close_button.bind(on_press=self.dismiss)
        layout.add_widget(close_button)
        
        self.content = layout
