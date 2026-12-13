Sahte Akıllı Asistan Fonksiyonunun Geliştrilmesi
SQLite ile Dtaatbese İşlemleri
Fastapi ile Endpoint Oluşturma
pip install fastapi uvicorn
uvicorn main:app --reload
swagger test
Backend Uygulamasını Docker ile Test Et
requirements.txt
docker build -t smart-assistant-api .
docker run -d -p 8000:8000 --name smart-assistant-container smart-assistant-api
http://localhost:8000/docs
Backendi Github'a Yükle ve Render ile Canlıya Al
.gitignore
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Dilaraslan/smart-assistant-backend.git
git push -u origin main
