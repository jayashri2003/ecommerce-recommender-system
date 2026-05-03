# 🛒 Ecommerce Recommendation System

This project builds an intelligent product recommendation system using NLP techniques.  
It suggests similar products based on user reviews using **TF-IDF** and **Word2Vec** models.

---

## 🚀 Features

- TF-IDF based recommendations  
- Word2Vec semantic recommendations  
- FastAPI backend for real-time inference  
- Cosine similarity engine for product matching  
- Scalable design for large datasets  

---

## 🧠 Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- NLTK  
- Gensim (Word2Vec)  
- FastAPI  
- Uvicorn  

---

## 📌 API Endpoints

- `/recommend/tfidf?product_index=10`  
- `/recommend/w2v?product_index=10`  

---

## ▶️ How to Run the Project

### 1. Start FastAPI Server

```bash
cd app
uvicorn main:app --reload

### 2. Open in Browser

- Home API:  
  http://127.0.0.1:8000  

- Swagger UI:  
  http://127.0.0.1:8000/docs  

3. Test endpoints
TF-IDF:
http://127.0.0.1:8000/recommend/tfidf?product_index=10
Word2Vec:
http://127.0.0.1:8000/recommend/w2v?product_index=10

📂 Project Structure
ecommerce-recommender/
│
├── data/
├── notebooks/
├── app/
├── src/
├── requirements.txt
└── README.md

👨‍💻 Author

Jayashri Pawar