"""
Analytics - İstatistik ve veri analizi
"""

import json
from datetime import datetime

class ChatAnalytics:
    def __init__(self):
        self.session_start = datetime.now()
        self.messages_count = 0
        self.intents_count = {}
        self.user_messages = []
        self.bot_messages = []
    
    def log_message(self, user_input, bot_response, intent):
        """Mesajı kaydet"""
        self.messages_count += 1
        
        # Intent sayını artır
        if intent not in self.intents_count:
            self.intents_count[intent] = 0
        self.intents_count[intent] += 1
        
        # Mesajları kaydet
        self.user_messages.append({
            "timestamp": datetime.now().isoformat(),
            "content": user_input
        })
        
        self.bot_messages.append({
            "timestamp": datetime.now().isoformat(),
            "content": bot_response,
            "intent": intent
        })
    
    def get_statistics(self):
        """İstatistikleri al"""
        session_duration = (datetime.now() - self.session_start).total_seconds()
        
        return {
            "total_messages": self.messages_count,
            "session_duration": session_duration,
            "intents": self.intents_count,
            "avg_messages_per_minute": self.messages_count / (session_duration / 60) if session_duration > 0 else 0
        }
    
    def save_analytics(self, filename="analytics.json"):
        """Analitikleri dosyaya kaydet"""
        data = {
            "session_start": self.session_start.isoformat(),
            "statistics": self.get_statistics(),
            "user_messages": self.user_messages,
            "bot_messages": self.bot_messages
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def most_common_intent(self):
        """En sık kullanılan intent"""
        if not self.intents_count:
            return None
        return max(self.intents_count, key=self.intents_count.get)
