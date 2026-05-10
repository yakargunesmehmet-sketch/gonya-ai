"""
NLP Processor - Doğal dil işleme ve intent tespiti
"""

class NLPProcessor:
    def __init__(self):
        # Intent anahtar kelimeleri
        self.greetings = ["selam", "merhaba", "selamün", "hoş geldin", "n'örüyon", "nasılsın"]
        self.farewells = ["güle güle", "hoşça kal", "eyvallah", "çık", "bay bay", "görüşürüz"]
        self.food = ["yemek", "açım", "aç", "yeme", "dönür", "etli ekmek", "simit", "çay", "ayran", "tatlı"]
        self.activity = ["yapıyorsun", "n'örek", "neredesin", "ne yapıyorsun", "aktivite", "dolaşıyorum", "ziyaret"]
        self.weather = ["hava", "yağmur", "güneş", "soğuk", "sıcak", "kar", "rüzgar", "ısıtma"]
        self.history = ["tarih", "konya", "mevlana", "selçuk", "osmanlı", "osmanlılar", "tarihçe"]
        
    def detect_intent(self, text):
        """Metinden amaçı tespit et"""
        text = text.lower().strip()
        
        # Greeting kontrolü
        if any(keyword in text for keyword in self.greetings):
            return "greeting"
        
        # Farewell kontrolü
        if any(keyword in text for keyword in self.farewells):
            return "farewell"
        
        # Food kontrolü
        if any(keyword in text for keyword in self.food):
            return "food"
        
        # Activity kontrolü
        if any(keyword in text for keyword in self.activity):
            return "activity"
        
        # Weather kontrolü
        if any(keyword in text for keyword in self.weather):
            return "weather"
        
        # History kontrolü
        if any(keyword in text for keyword in self.history):
            return "history"
        
        return "unknown"
    
    def extract_entities(self, text):
        """Metinden varlıkları çıkart"""
        entities = {
            "location": self._extract_location(text),
            "time": self._extract_time(text),
            "person": self._extract_person(text)
        }
        return entities
    
    def _extract_location(self, text):
        """Mekan adlarını çıkart"""
        locations = ["konya", "mevlana", "ankara", "istanbul", "izmir"]
        for loc in locations:
            if loc in text.lower():
                return loc
        return None
    
    def _extract_time(self, text):
        """Zaman ifadelerini çıkart"""
        times = ["bugün", "yarın", "dün", "bu akşam", "sabah"]
        for time in times:
            if time in text.lower():
                return time
        return None
    
    def _extract_person(self, text):
        """Kişi adlarını çıkart"""
        persons = ["mevlana", "rumi", "selçuk", "ottoman"]
        for person in persons:
            if person in text.lower():
                return person
        return None
    
    def sentiment_analysis(self, text):
        """Duygu analizi (pozitif, negatif, nötr)"""
        positive_words = ["güzel", "okkallı", "mükemmel", "harika", "seviyorum", "hoşuma gidiyor"]
        negative_words = ["kötü", "bayağı", "berbat", "feribuz", "hoşlanmıyorum"]
        
        pos_count = sum(1 for word in positive_words if word in text.lower())
        neg_count = sum(1 for word in negative_words if word in text.lower())
        
        if pos_count > neg_count:
            return "positive"
        elif neg_count > pos_count:
            return "negative"
        else:
            return "neutral"
