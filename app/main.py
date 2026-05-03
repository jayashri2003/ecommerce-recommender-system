from fastapi import FastAPI
import pickle

app = FastAPI()

# Load data
product_df = pickle.load(open("product_df.pkl", "rb"))
tfidf_similarity = pickle.load(open("tfidf_similarity.pkl", "rb"))
w2v_similarity = pickle.load(open("w2v_similarity.pkl", "rb"))


@app.get("/")
def home():
    return {"message": "Ecommerce Recommender API is running 🚀"}


@app.get("/recommend/tfidf")
def recommend_tfidf(product_index: int):
    scores = list(enumerate(tfidf_similarity[product_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    
    results = []
    for i in scores[1:6]:
        results.append({
            "ProductId": product_df.iloc[i[0]]['ProductId'],
            "Similarity": float(i[1])
        })
    
    return {"recommendations": results}


@app.get("/recommend/w2v")
def recommend_w2v(product_index: int):
    scores = list(enumerate(w2v_similarity[product_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    
    results = []
    for i in scores[1:6]:
        results.append({
            "ProductId": product_df.iloc[i[0]]['ProductId'],
            "Similarity": float(i[1])
        })
    
    return {"recommendations": results}