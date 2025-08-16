def decode_cloudflare_email(encoded_email):
    r = int(encoded_email[:2], 16)
    email = ''.join([chr(int(encoded_email[i:i+2], 16) ^ r) for i in range(2, len(encoded_email), 2)])
    return email
