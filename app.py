import streamlit as st
#from process_receipt import process_receipt
import os 
from PIL import Image 
from database import select_receipts, db
import pandas as pd 
import requests


API_URL = 'http://127.0.0.1:8000/upload-receipt/'
st.set_page_config(page_title="Receipt Scanner", page_icon="🧾")

st.title("🧾 Receipt Scanner")
st.write("Upload a receipt image to extract the total amount.")
st.markdown("---")

uploaded_file = st.file_uploader("Choose a receipt image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Receipt Image.', use_column_width=True)

    if st.button('Extract Total Amount'):
        with st.spinner('Processing...'):
            temp_filename = "test_fis.jpeg"
            image.save(temp_filename)
            files = {"dosya": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            try: 
                response = requests.post(API_URL, files=files)
                st.write(response.status_code)
                st.write(response.text)

                st.success('Extraction Complete!')

                col1 = st.columns(1)[0]

                with col1:
                    st.write("### Extracted Receipt Data:")
                    st.json(response.json())

                # with col2:
                #     st.metric(label="Date Extracted", value=f"Date: {data['date']}")

                # col3, col4, col5 = st.columns(3)
                # with col3:
                #     st.metric(label="Merchant Found", value=f"Merchant: {data['merchants']}")
                    
                # with col4:
                #     st.info("Raw OCR Text Extracted:")
                
                # with st.expander("Show OCR Text"):
                #     st.text(data['raw_text'])

                st.markdown("---")

                receipts = select_receipts()
                if receipts: 
                    df = pd.DataFrame(receipts, columns=["ID", "Merchant", "Date", "Total Amount"])
                    st.dataframe(df)

                else:
                    st.info("No receipts found.") 

            except Exception as e:
                import traceback
                st.error(f"An error occurred during processing: {e}")
                st.text(traceback.format_exc())

            if os.path.exists(temp_filename):
                os.remove(temp_filename)
