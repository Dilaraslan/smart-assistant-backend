"""
1.fastapi uygulamasını oluştur
2.kullanıcıdan mesaj alan post enpointi
3.sahte akıllı asistan cevabı
4.soru ve cevabı database e kaydet
5.tüm mesajları listeleyen bir get endpointi oluştur
"""

from fastapi import FastAPI
from pydantic import BaseModel

from assistant_logic import fake_smart_assistant
from database import  create_table,save_message,get_all_messages

app = FastAPI()

#database başlat
create_table()

class MessageRequest(BaseModel):
    user_message: str

@app.get("/")
def home():
    return {
        "message":"Akıllı asistan api çalışıyor."
    }

@app.post("/chat")
def chat_with_assistant(request: MessageRequest):
    user_message = request.user_message

    #sahte asistan cevabı
    assistant_response = fake_smart_assistant(user_message)

    #soru ve cevabı database e kaydet
    save_message(user_message,assistant_response)

    return{
        "user_message": user_message,
        "assistant_response": assistant_response
    }
@app.get("/messages")
def reas_all_messages():
    messages = get_all_messages()
    return{"messages":messages}