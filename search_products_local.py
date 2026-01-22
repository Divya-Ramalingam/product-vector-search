import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import mysql.connector
import json
from sklearn.metrics.pairwise import cosine_similarity

# ---------- 1. Load products from MySQL ----------
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="password",
    database="products"
)
cursor = conn.cursor()

cursor.execute("SELECT product_name, vector FROM products_vectors")
rows = cursor.fetchall()
cursor.close()
conn.close()

product_names = [row[0] for row in rows]
vectors = [json.loads(row[1]) for row in rows]

# ---------- 2. Build TF-IDF vectorizer ----------
vectorizer = TfidfVectorizer()
vectorizer.fit(product_names)  # fit on all product names

# ---------- 3. Function to search ----------
def search_products(query, top_n=5):
    query_vec = vectorizer.transform([query]).toarray()
    similarities = cosine_similarity(query_vec, vectors)[0]
    top_indices = similarities.argsort()[-top_n:][::-1]
    results = [(product_names[i], similarities[i]) for i in top_indices]
    return results

# ---------- 4. Example usage ----------
query = input("Enter product name to search: ")
results = search_products(query)

print("\nTop 5 similar products:")
for name, score in results:
    print(f"{name} (score: {score:.3f})")
