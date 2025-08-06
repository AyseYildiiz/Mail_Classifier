def classify_email(subject):
    subject_lower = subject.lower()
    if "fatura" in subject_lower:
        return "Fatura"
    elif "destek" in subject_lower or "hata" in subject_lower:
        return "Destek Talebi"
    elif "sipariş" in subject_lower or "order" in subject_lower:
        return "Sipariş"
    elif "reklam" in subject_lower or "indirim" in subject_lower or "kampanya" in subject_lower:
        return "Reklam/Promosyon"
    elif "rapor" in subject_lower:
        return "Rapor"
    return "Diğer"