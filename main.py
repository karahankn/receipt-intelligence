from fastapi import FastAPI , File, UploadFile
import shutil 
import uvicorn
from process_receipt import process_receipt
from database import add_receipt, select_receipts
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.post("/upload-receipt/")
async def upload_receipt(dosya: UploadFile = File(...)):
        with open("saved_receipt.jpg", "wb") as buffer:
            shutil.copyfileobj(dosya.file, buffer)
            result = process_receipt("saved_receipt.jpg")
        try:
            save_receipt = add_receipt(result['merchant'], result['date'], result['total_amount'])
        except Exception as e:
            print(f"Error saving to database: {e}")
        return result

# async def upload_receipt(dosya: UploadFile = File(...)):
#     with open("saved_receipt.jpg", "wb") as buffer:
#         shutil.copyfileobj(dosya.file, buffer)
#         result = process_receipt("saved_receipt.jpg")
#     try:
#         select_receipts(result['merchants'], 
#                             result['date'], 
#                             result['total_amount'])
#     except Exception as e:
#         print(f"Error saving to database: {e}")
#     return result