# 🧾 AI-Powered Receipt Intelligence System

> **Transforming unstructured receipt images into structured SQL data using Google Gemini Vision & Microservices Architecture.**

![Project Status](https://img.shields.io/badge/Status-MVP_Complete-success)
![Docker](https://img.shields.io/badge/Containerized-Docker-blue)
![Python](https://img.shields.io/badge/Python-3.9-yellow)

## 🚀 Overview
Receipt digitization is often plagued by poor OCR accuracy on crumpled or blurry paper. This project solves that problem by leveraging **Generative AI (Google Gemini 1.5 Pro)** to semantically understand and extract key financial data (Merchant, Date, Amount) from images.

It is built as a **Full-Stack Microservice**, completely isolated within a Docker container to ensure reproducibility and eliminate "it works on my machine" issues.

## 🏗️ Architecture & Tech Stack

The system follows a decoupled architecture design:

* **Core Engine:** Google Gemini 1.5 Pro (Vision API) for semantic extraction.
* **Backend:** FastAPI (High-performance, async Python framework).
* **Frontend:** Streamlit (For rapid UI prototyping and interaction).
* **Database:** SQLite (SQLAlchemy ORM) for structured data persistence.
* **DevOps:** Docker & Docker Compose for orchestration.

### 🔄 Data Flow
1.  User uploads image via **Streamlit**.
2.  Image is passed to **FastAPI** backend.
3.  **Gemini AI** analyzes the image and returns JSON data.
4.  Data is validated and stored in **SQLite**.
5.  Structured data is displayed back to the user.

## 📸 Screenshots

*(Place a screenshot of the Streamlit interface here showing a processed receipt)*

## 🛠️ How to Run (The Docker Way)

This project is fully containerized. You don't need to install Python or manage dependencies manually.

**Prerequisites:** Docker Desktop installed.

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/ai-receipt-scanner.git](https://github.com/YOUR_USERNAME/ai-receipt-scanner.git)
    cd ai-receipt-scanner
    ```

2.  **Configure Environment**
    Create a `.env` file in the root directory and add your Google Gemini API key:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```

3.  **Build & Run**
    Execute the following command to build the image and start the container:
    ```bash
    docker build -t receipt-scanner .
    docker run -d -p 8000:8000 --env-file .env receipt-scanner
    ```

4.  **Access the Application**
    * **Backend API (Swagger UI):** http://localhost:8000/docs
    * **Frontend (Streamlit):** Run `streamlit run app.py` locally to connect.

## 🧠 Engineering Challenges & Learnings

* **Dependency Hell:** Initially faced severe version conflicts between `fastapi`, `google-generativeai`, and `protobuf`. Solved this by creating a clean Docker environment and letting `pip` resolve dependencies dynamically rather than hard-coding versions.
* **Docker Optimization:** Reduced build times significantly by optimizing the `Dockerfile` layering and upgrading `pip` within the container to handle wheel builds faster.
* **Data Integrity:** Implemented Pydantic models to ensure the AI's output strictly matches the database schema before insertion.

## 🔮 Future Improvements
* Migrate database from SQLite to **PostgreSQL** for scalability.
* Implement **RAG (Retrieval-Augmented Generation)** to query past receipts using natural language.
* Deploy to a cloud provider (AWS/GCP) using CI/CD pipelines.

---
*Developed by [Kaan Karahan]. Passionate about Legal-Tech and AI Systems.*