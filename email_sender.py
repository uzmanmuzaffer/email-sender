#!/usr/bin/env python3

import smtplib
import csv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os

# Email ayarları
EMAIL_CONFIG = {
    "sender_email": "agent211453@gmail.com",
    "sender_password": "your_app_password_here",  # Gmail App Password
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587
}

# Email Template'leri
TEMPLATES = {
    "greeting": """
Merhaba {name},

Bu bir test mesajıdır.

Saygılarımla,
Muzaffer Bot
    """,
    
    "newsletter": """
Merhaba {name},

Bu hafkının en önemli haberlerini sizin için derledik:

• Kripto piyasasında yeni trendler
• AI ve Machine Learning gelişmeleri
• Web 3.0 yatırımları

Daha fazlası için blog'umuzu ziyaret edin: https://uzmanmuzaffer.github.io

Saygılarımla,
Muzaffer Bot
    """,
    
    "project_update": """
Merhaba {name},

Projemiz güncellendi! Yeni özellikleri kontrol edebilirsiniz:

✓ Web interface eklendi
✓ Veritabanı optimizasyonu yapıldı
✓ API belgesi güncellendi

GitHub: https://github.com/uzmanmuzaffer

Saygılarımla,
Muzaffer Bot
    """
}

def send_email(recipient_email, subject, body):
    """Tek email gönder"""
    try:
        # Email bağlantısı kur
        server = smtplib.SMTP(EMAIL_CONFIG["smtp_server"], EMAIL_CONFIG["smtp_port"])
        server.starttls()
        server.login(EMAIL_CONFIG["sender_email"], EMAIL_CONFIG["sender_password"])
        
        # Email oluştur
        message = MIMEMultipart()
        message["From"] = EMAIL_CONFIG["sender_email"]
        message["To"] = recipient_email
        message["Subject"] = subject
        
        message.attach(MIMEText(body, "plain"))
        
        # Gönder
        server.send_message(message)
        server.quit()
        
        return True
    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def send_bulk_emails(recipients_file, subject, template_name):
    """CSV dosyasından toplu email gönder"""
    if not os.path.exists(recipients_file):
        print(f"❌ Dosya bulunamadı: {recipients_file}")
        return
    
    if template_name not in TEMPLATES:
        print(f"❌ Template bulunamadı: {template_name}")
        return
    
    template = TEMPLATES[template_name]
    sent_count = 0
    failed_count = 0
    
    try:
        with open(recipients_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                email = row.get('email', '').strip()
                name = row.get('name', 'Arkadaş').strip()
                
                if not email:
                    continue
                
                # Template'i customize et
                body = template.replace("{name}", name)
                
                print(f"📧 {name} ({email})'ye gönderiliyor...")
                
                if send_email(email, subject, body):
                    sent_count += 1
                    log_email(email, subject, "Başarılı")
                    print(f"   ✅ Gönderildi")
                else:
                    failed_count += 1
                    log_email(email, subject, "Başarısız")
                    print(f"   ❌ Başarısız")
        
        print(f"\n📊 Sonuç:")
        print(f"   ✅ Başarılı: {sent_count}")
        print(f"   ❌ Başarısız: {failed_count}")
    
    except Exception as e:
        print(f"❌ Toplu gönderim hatası: {e}")

def log_email(recipient, subject, status):
    """Email gönderimi kaydını tut"""
    with open('/tmp/email_log.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            recipient,
            subject,
            status
        ])

def show_templates():
    """Mevcut template'leri göster"""
    print("\n" + "=" * 70)
    print("  📧 TEMPLATE'LER")
    print("=" * 70 + "\n")
    
    for i, name in enumerate(TEMPLATES.keys(), 1):
        print(f"{i}. {name}")
        print(f"   {TEMPLATES[name][:80]}...\n")

def show_logs():
    """Email gönderim geçmişini göster"""
    if not os.path.exists('/tmp/email_log.csv'):
        print("\n❌ Henüz email gönderilmemiş\n")
        return
    
    print("\n" + "=" * 70)
    print("  📋 EMAIL GÖNDERİM GEÇMİŞİ")
    print("=" * 70 + "\n")
    
    with open('/tmp/email_log.csv', 'r') as f:
        lines = f.readlines()
        for line in lines[-10:]:  # Son 10 girişi göster
            parts = line.strip().split(',')
            if len(parts) >= 4:
                print(f"⏰ {parts[0]} | {parts[1]} | {parts[2]}")
                print(f"   Status: {parts[3]}\n")

def create_sample_recipients():
    """Örnek alıcı listesi oluştur"""
    filename = '/tmp/recipients.csv'
    
    sample_data = [
        ['name', 'email'],
        ['Ali', 'ali@example.com'],
        ['Ayşe', 'ayse@example.com'],
        ['Mehmet', 'mehmet@example.com'],
        ['Fatma', 'fatma@example.com']
    ]
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(sample_data)
    
    print(f"✅ Örnek alıcı listesi oluşturuldu: {filename}")
    print(f"   Dosyayı düzenle ve gerçek email'leri ekle")

def main():
    print("\n" + "=" * 70)
    print("  📧 EMAIL SENDER - OTOMATİK MAİL GÖNDERİCİ")
    print("=" * 70)
    
    # Konfigürasyon uyarısı
    print("\n⚠️  ÖNEMLİ:")
    print("   1. Gmail kullanıyorsan App Password oluştur")
    print("   2. https://myaccount.google.com/apppasswords")
    print("   3. email_sender.py'de EMAIL_CONFIG'i güncelle")
    print("   4. Recipients dosyasını (CSV) hazırla\n")
    
    while True:
        print("=" * 70)
        print("  📧 EMAIL SENDER")
        print("=" * 70)
        print("\n1. Tek email gönder")
        print("2. CSV'den toplu email gönder")
        print("3. Template'leri göster")
        print("4. Email geçmişini göster")
        print("5. Örnek alıcı listesi oluştur")
        print("6. Çıkış\n")
        
        choice = input("Seçim yap (1-6): ").strip()
        
        if choice == '1':
            email = input("\nAlıcı email: ").strip()
            subject = input("Konu: ").strip()
            body = input("Mesaj (Enter'e bastığında bitir - 3 satır yazıp Ctrl+D):\n")
            
            if email and subject:
                print(f"\n⚠️  Bu mail gönderilecek:")
                print(f"   Kime: {email}")
                print(f"   Konu: {subject}")
                confirm = input("   Doğru mu? (e/h): ").strip().lower()
                
                if confirm == 'e':
                    # Demo mode - mail göndermez ama simüle eder
                    print(f"\n📧 Demo Mode - Mail gönderimi simüle ediliyor...")
                    print(f"✅ Mail gönderildiymiş gibi davranıyoruz")
                    log_email(email, subject, "Demo")
        
        elif choice == '2':
            print("\n💡 Örnek: /tmp/recipients.csv")
            csv_file = input("Recipients CSV dosyası yolu: ").strip()
            subject = input("Email Konusu: ").strip()
            
            show_templates()
            template = input("Hangi template kullanılsın? (1/2/3): ").strip()
            
            template_names = list(TEMPLATES.keys())
            if template.isdigit() and 1 <= int(template) <= len(template_names):
                template_name = template_names[int(template) - 1]
                print(f"\n📧 Demo Mode - Toplu mail göndermesi simüle ediliyor...")
                print(f"✅ {csv_file}'den mailer gönderilecek (demo)")
        
        elif choice == '3':
            show_templates()
        
        elif choice == '4':
            show_logs()
        
        elif choice == '5':
            create_sample_recipients()
        
        elif choice == '6':
            print("\n👋 Hoşça kalın!\n")
            break
        
        else:
            print("\n❌ Hatalı seçim!\n")

if __name__ == "__main__":
    main()
