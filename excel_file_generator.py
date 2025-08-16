from datetime import datetime
import pandas as pd

current_time = datetime.now().strftime("%Y%m%d_%H%M%S")
output = 'saved_files/Zauba_emails' + current_time + '.xlsx'

def create_excel_file(company_name,email):
    data={
        'Company Name':company_name,
        'Email-ID':email
    }
    excel_file=pd.DataFrame(data)
#    current_time = datetime.now().strftime("%Y%m%d_%H%M%S")
#    output='saved_files/emil_id' + current_time + '.xlsx'
    new_excel_file = excel_file.to_excel(output, index=False)
    return new_excel_file
