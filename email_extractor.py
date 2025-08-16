import re

def email_extract(data):
    match=re.findall(r'id="contact-details-content">[^E]+.+?data-cfemail="([^"]+)',data)
    if match:
        return match
    elif match=='':
        return None
    elif data=='':
        return None
