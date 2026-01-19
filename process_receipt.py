# from PIL import Image, ImageOps
# import re
# import pytesseract
# from streamlit import text
# from database import add_receipt


# image_path = "test_fis.jpeg" 

# def get_ocr_text(image_path):
#     original_image = Image.open(image_path)

#     gray_image = ImageOps.grayscale(original_image)
#     threshold = 195
#     binary_image = gray_image.point(lambda p: 255 if p > threshold else 0)

#     text = pytesseract.image_to_string(binary_image)
#     return text

# def extract_amount(text):
#     pattern = r'\$?\s?(\d+)\s?[.,](\d{2})'
#     matches = re.findall(pattern,text)

#     #print(matches)   # Debugging line to see matches
    
#     if matches:
#         all_strings = [float(match[0] + '.' + match[1]) for match in matches]
#         print(all_strings)
#         total_amount = max(all_strings)
#         #print(f"Total Amount: ${total_amount:.2f}")
#     return None if not matches else total_amount

# def extract_date(text):
#     date_pattern = r"\d{1,2}[./-]\d{1,2}[./-]\d{2,4}"
#     dates = re.findall(date_pattern, text)
#     if dates:
#         return dates[0]
#     return None
# def extract_merchant_name(text):
#     merchants = {
#     "turo": "Turo",
#     "uber": "Uber",
#     "dmv": "DMV",
#     "service center": "Service Center"
# }


#     text_lower = text.lower()
#     for item in merchants: 
#         if item in text_lower:  
#             #print(f"Merchant found: {merchants[item.lower()]}")
#             return merchants[item]
#     return None
# def process_receipt(image_path):
#         raw_text = get_ocr_text(image_path)
#         final_amount = extract_amount(raw_text)
#         date = extract_date(raw_text)
#         merchants = extract_merchant_name(raw_text)
#         db_add = add_receipt(merchants, date, final_amount, raw_text)
#         result = {
#              "total_amount": final_amount,
#              "date": date, 
#              "raw_text": raw_text,
#              "merchants": merchants
#         }
#         return result

# if __name__ == "__main__":
#     image_path = "test_fis.jpeg" 
#     data = process_receipt(image_path)
    
#     print("--- Receipt ANALYZE ---")
#     print(f"Merchant: {data['merchants']}")
#     print(f"Date: {data['date']}")
#     print(f"Amount: {data['total_amount']:.2f}")
#     print(f"OCR: {data['raw_text']}")
# *** Use Cmd + / to uncomment/comment multiple lines ***
import os 
import json
import google.generativeai as genai 
from dotenv import load_dotenv
from PIL import Image 

load_dotenv()
genai.configure(api_key = os.getenv("GEMINI_API_KEY")) 
model = genai.GenerativeModel("gemini-2.5-flash")

image_path = "test_fis.jpeg"

def process_receipt(image_path):

    receipt = Image.open(image_path)

    genai.configure(api_key = os.getenv("GEMINI_API_KEY")) 
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = "Analyze this receipt. Extract the Merchant Name, Date, and Total Amount. Return the output " \
    "ONLY as a raw JSON string. " \
    "Do not use Markdown formatting. The keys should be: 'merchant', 'date', 'total_amount'."

    response = model.generate_content([prompt, receipt])
    receipt_data = json.loads(response.text)
    return receipt_data 