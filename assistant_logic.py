"""
  Amac:
 -gerçek bir yapay zeka modeli kullanmadan, sabit cevaplar arasından rastgele seçim yapan basit bir akıllı asistan geliştirelim
"""

import random

def fake_smart_assistant(user_message: str)-> str:
    """
    kullanıcıdan gelen mesaj ne olursa olsun,
    hazır cevaplar arasından rastgele bir tanesini döndürür
    """
    #... burada ai gelmeli

    response = [
        "Merhaba, size nasıl yardımcı olabilirim?",
        "Tabii, bu konuda size destek olmaya çalışayım",
        "Anladım, isterseniz bunu birlikte inceleyebiliriz",
        "Elebette, size yardımcı olmak için buradayım."
    ]

    return random.choice(response)

if __name__ =="__main__":
    user_text = input("Bir mesaj yazın: ")
    answer = fake_smart_assistant(user_text)
    print(f"Asistan cevabı: {answer}")