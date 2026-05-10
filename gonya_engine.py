"""
Gonya AI Engine - Temel yapay zeka motoru
"""

import random
from nlp_processor import NLPProcessor

class GonyaAI:
    def __init__(self):
        self.ad = "Gonya AI"
        self.mekan = "Mevlana Civarı"
        self.nlp = NLPProcessor()
        
        # Karşılama mesajları
        self.selamlar = [
            "Selamün aleyküm gardaşım, n'örüyon?",
            "Vay hemşehrim gelmiş, başımın üstünde yerin var!",
            "Buyur gel bi' çayımızı iç, ne var ne yok?",
            "Hoş gelişin, Konya'ya hoş buldun!"
        ]
        
        # Veda mesajları
        self.vedalar = [
            "Hadi Allah'a emanet ol. Bi' daha gelmeyi unutma!",
            "Güle güle gardaşım, Mevlana'nın huzurunda kal!",
            "Eyvallah, tekrar görüşürüz inşallah!"
        ]
        
        # Gonyalı söyleyişler
        self.sozluk = {
            "bak": "börü",
            "gidiyorum": "gidiyom",
            "geliyorum": "geliyom",
            "ne yapıyorsun": "n'örüyon",
            "kardeşim": "gardaşım",
            "efendim": "buyur emmi",
            "güzel": "okkallı",
            "kötü": "bayağı",
            "çok": "pek",
            "evet": "hee ya",
            "merhaba": "selamün aleyküm",
            "hoşça kalın": "güle güle"
        }
        
        # Konuşma kategorileri
        self.yemek_cevapları = [
            "Aman gardaşım, hemen bi' etli ekmek yaptıralım, yanına da buz gibi yayık ayranı!",
            "Konya döneri yok mu, hadi bi' tavada kızdıralım!",
            "Şimdi bile ağzımda su topladı, bi' fırında simit alalım mı?"
        ]
        
        self.aktivite_cevapları = [
            "N'örek be gardaşım, Mevlana'nın huzurunda dolanıp duruyoz. Şükür halimize!",
            "İş başında gardaşım, duvara tırmanıp Konya'yı seyreyip duruyoz!",
            "Pek iyi, Mevlana Türbesi'ni ziyaret ettik, ruh ferahlandı!"
        ]

    def konus(self, girdi):
        """Ana konuşma motoru"""
        girdi = girdi.lower().strip()
        
        # NLP işleme
        intent = self.nlp.detect_intent(girdi)
        
        if intent == "greeting":
            return random.choice(self.selamlar)
        
        elif intent == "farewell":
            return random.choice(self.vedalar)
        
        elif intent == "food":
            return random.choice(self.yemek_cevapları)
        
        elif intent == "activity":
            return random.choice(self.aktivite_cevapları)
        
        elif intent == "weather":
            return self.hava_raporu()
        
        elif intent == "history":
            return self.konya_tarihi()
        
        else:
            return "Bak hele, ben daha o kadarını öğrenemedim ama Gonya usulü hallederiz inşaallah. Başka bi' maruzatın var mı?"
    
    def hava_raporu(self):
        """Hava durumu yanıtı"""
        cevaplar = [
            "Konya'da hava pek güzel olmuş be, güneş çok okkallı!",
            "Yağmur yağacakmış, çatılara su basıyor diye söylediler.",
            "Kış geliyor gardaşım, gözümüz kapalı yüz metreden uzağa gitmiyor."
        ]
        return random.choice(cevaplar)
    
    def konya_tarihi(self):
        """Konya tarihi bilgileri"""
        bilgiler = [
            "Konya, Selçukluların başkenti idi. Mevlana Celaleddin Rumi burada yaşadı ve tasavvuf ilmini öğretti.",
            "Konya'da Mevlana Türbesi var, her sene binlerce ziyaretçi gelir.",
            "Konya, Anadolu'nun kalbi sayılır. Pek çok medeniyete ev sahipliği yaptı."
        ]
        return random.choice(bilgiler)
    
    def sogut_cikis_kontrol(self, girdi):
        """Çıkış kontrolü"""
        cikis_sozleri = ["çık", "eyvallah", "bay bay", "güle güle", "hoşça kal"]
        return any(sozce in girdi.lower() for sozce in cikis_sozleri)
