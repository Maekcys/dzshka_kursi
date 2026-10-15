import re

def extract_emails_1_exersice(text: str) -> list[str]:
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    
    emails = re.findall(email_pattern, text)
    
    return emails

test = """
Вечір в хату! Зв'яжіться зі мною за адресою john.doe@example.com або support@my-domain.org.
Також ви можете написати нашій команді: info_test123@company.co.uk.
Некоректні адреси для перевірки: plainaddress, @missinguser.com, user@.com блаблабла тестовий тест.
"""

print(extract_emails_1_exersice(test))


def find_last_occurrence(text: str, sub: str) -> int:
    return text.rfind(sub)


def index_last_occurrence(text: str, sub: str) -> int:
    return text.rindex(sub)


text = "лорд верити мастер человечности"
xisting = "верити"
missing = "обесити"

print("--- Тест з існуючим підрядком ---")
print(f"rfind():  {find_last_occurrence(text, xisting)}")   
print(f"rindex(): {index_last_occurrence(text, missing)}")  