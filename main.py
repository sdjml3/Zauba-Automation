import time
import random
import cloudscraper
import pandas as pd
import requests
from email_extractor import email_extract
from excel_file_generator import create_excel_file
from email_decoder import decode_cloudflare_email

my_file = pd.read_excel('Source_file/latest_zubacorp.xlsx')
main_file = pd.DataFrame(my_file)
Roc=main_file['RoC']
urls = main_file['url']
scraper = cloudscraper.create_scraper()
count=-1
def scrap_zoubacorp(url):
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:112.0) Gecko/20100101 Firefox/112.0',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 16_3_1 like Mac OS X) AppleWebKit/537.36 (KHTML, like Gecko) Version/16.3 Mobile/15E148 Safari/537.36',
        'Mozilla/5.0 (Linux; Android 11; SM-G960F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36 OPR/85.0.4341.55',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36 Edg/112.0.1722.48',
        'Mozilla/5.0 (X11; Linux x86_64; rv:112.0) Gecko/20100101 Firefox/112.0',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36 Edg/112.0.1722.64',
        'Mozilla/5.0 (iPad; CPU OS 16_3_1 like Mac OS X) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36',
        'Mozilla/5.0 (iPad; CPU OS 16_3_1 like Mac OS X) AppleWebKit/537.36 (KHTML, like Gecko) Version/16.3 Mobile/15E148 Safari/537.36',
        'Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 16_3_1 like Mac OS X) AppleWebKit/537.36 (KHTML, like Gecko) FxiOS/112.0b8 Mobile/15E148 Safari/537.36'
    ]

    try:
        headers = {"Range":"bytes=0-300","User-Agent": random.choice(user_agents)}
        response = scraper.get(url, headers=headers)
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 25))
            print(f"Rate limit hit, retrying after {retry_after} seconds.")
            time.sleep(retry_after)
            return scrap_zoubacorp(url)
        time.sleep(random.randint(5, 10))
        response.raise_for_status()
        raw_code=response.text
        if raw_code:
            company_name.append(Roc[count])
        return raw_code
    except requests.exceptions.RequestException as e:
        print(f"An error occurred with URL {url}: {e}")
        return None

extracted_email=[]
company_name=[]

for url in urls:
    count = count+1
    data=scrap_zoubacorp(url)
    email = email_extract(data)

    if email!=None:
        email=email[0]
        decoded_email=decode_cloudflare_email(email)
    else:
        decoded_email='email not found!!'
    print(f"progressing : {count+1}/{len(urls)}",company_name[count]," ",decoded_email)

    if email!='None':
        extracted_email.append(decoded_email)
    else:
        extracted_email.append('None')
    if count%3==0 or count==len(urls):
        create_excel_file(company_name,extracted_email)






