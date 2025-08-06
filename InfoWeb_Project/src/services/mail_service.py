import imaplib
import email
from config import (settings)
from utils.email_utils import decode_email_header
from services.mail_classifier import classify_email

def process_my_emails():
    mail = None
    try:
        print(f"'{settings.USERNAME}' hesabına bağlanılıyor...")
        mail = imaplib.IMAP4_SSL(settings.IMAP_HOST)
        mail.login(settings.USERNAME, settings.PASSWORD)
        mail.select(settings.TARGET_MAILBOX)
        print("Bağlantı başarılı.")

        status, message_ids_raw = mail.search(None, 'UNSEEN')
        if status != 'OK':
            print("E-posta arama başarısız.")
            return

        message_ids = message_ids_raw[0].split()
        if not message_ids:
            print("Yeni okunmamış e-posta yok.")
            return

        for mail_id in message_ids:
            try:
                status, msg_data = mail.fetch(mail_id, "(RFC822)")
                if status != 'OK':
                    continue
                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)

                subject = decode_email_header(msg.get("Subject", "Konu Yok"))
                sender = decode_email_header(msg.get("From", "Gönderen Yok"))
                classification = classify_email(subject)
                print(f"Sınıf: {classification} | Konu: {subject} | Gönderen: {sender}")

            except Exception as e:
                print(f"E-posta işlenirken hata: {e}")

    finally:
        if mail:
            try:
                mail.logout()
            except:
                pass
