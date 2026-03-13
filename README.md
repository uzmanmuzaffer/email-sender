# Email Sender - Otomatik Mail Gönderici

Python ile otomatik email gönderici uygulama.

## Özellikler

- 📧 Tek email gönder
- 📨 CSV'den toplu mail gönder
- 📝 3 hazır template
- 💾 Gönderim geçmişi
- ✅ Email loglama
- 🎯 Personalizasyon

## Teknolojiler

- Python 3.11
- smtplib (SMTP protokolü)
- email.mime (Email formatı)
- CSV işlemleri
- Gmail SMTP

## Kurulum

```bash
python3 email_sender.py
```

## Konfigürasyon (Gmail)

1. Gmail hesabına gir
2. https://myaccount.google.com/apppasswords
3. App Password oluştur
4. Türü: Mail, Cihaz: Windows Computer
5. Generated password'ü kopyala
6. email_sender.py'de güncelle:

```python
EMAIL_CONFIG = {
    "sender_email": "your_email@gmail.com",
    "sender_password": "your_app_password_here",
    ...
}
```

## Recipients CSV Formatı

```
name,email
Ali,ali@example.com
Ayşe,ayse@example.com
Mehmet,mehmet@example.com
```

## Kullanım

Menu seçenekleri:
1. Tek email gönder
2. CSV'den toplu email gönder
3. Template'leri göster
4. Email geçmişini göster
5. Örnek alıcı listesi oluştur
6. Çıkış

## Template'ler

1. greeting - Basit selamlama
2. newsletter - Haftalık haber özeti
3. project_update - Proje güncelleme bildirimi

Her template'de {name} placeholder'ı otomatik isim ile değiştirilir.

## Veri Depolama

- Alıcı listesi: `recipients.csv`
- Gönderim geçmişi: `/tmp/email_log.csv`

## Güvenlik Tuyoları

- App Password kullan (normal password değil)
- CSV dosyasını versiyon kontrolünden hariç tut
- Passwords'i `.env` dosyasında sakla
- Rate limiting ekle (spam olmamak için)
- Recipient'lerin consent'i olduğundan emin ol

## Gelişmiş Özellikler

- HTML email desteği
- Ekler (attachments)
- Schedule özelliği (cronjob)
- Telegram bildirim
- Database desteği
- Web arayüzü (Flask)
- A/B testing

## SMTP Sunucuları

Gmail: smtp.gmail.com:587
Outlook: smtp-mail.outlook.com:587
Sendgrid: smtp.sendgrid.net:587
Mailgun: smtp.mailgun.org:587

Başarılar!
