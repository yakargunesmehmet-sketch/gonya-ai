"""
UI Theme Manager - Tema sistemi (3 farklı tema)
"""

from kivy.core.window import Window

class ThemeManager:
    def __init__(self):
        self.current_theme = "ottoman"
        self.themes = {
            "ottoman": {
                "bg_color": (0.9, 0.85, 0.75, 1),  # Açık krem
                "text_color": (0.2, 0.1, 0.05, 1),  # Koyu kahve
                "button_color": (0.8, 0.6, 0.2, 1),  # Altın
                "accent_color": (0.6, 0.2, 0.1, 1),  # Koyu turuncu
                "name": "Osmanlı Stili"
            },
            "dark": {
                "bg_color": (0.1, 0.1, 0.1, 1),  # Siyah
                "text_color": (0.9, 0.9, 0.9, 1),  # Beyaz
                "button_color": (0.3, 0.3, 0.3, 1),  # Gri
                "accent_color": (0, 0.8, 1, 1),  # Açık mavi
                "name": "Koyu Mod"
            },
            "default": {
                "bg_color": (0.95, 0.95, 0.95, 1),  # Açık gri
                "text_color": (0.2, 0.2, 0.2, 1),  # Koyu gri
                "button_color": (0.2, 0.6, 1, 1),  # Mavi
                "accent_color": (1, 0.6, 0.2, 1),  # Turuncu
                "name": "Varsayılan"
            }
        }
    
    def set_theme(self, theme_name):
        """Temayı ayarla"""
        if theme_name in self.themes:
            self.current_theme = theme_name
            return True
        return False
    
    def get_current_theme(self):
        """Mevcut temayı al"""
        return self.themes[self.current_theme]
    
    def get_all_themes(self):
        """Tüm temalar"""
        return list(self.themes.keys())
    
    def apply_theme(self, app):
        """Temayı uygulamaya uygula"""
        theme = self.get_current_theme()
        Window.clearcolor = theme["bg_color"]
