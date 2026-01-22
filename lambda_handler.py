import json
from sklearn.feature_extraction.text import TfidfVectorizer
import mysql.connector
from sklearn.metrics.pairwise import cosine_similarity

# ---------- 1. Connect to MySQL ----------
def get_products():
    conn = mysql.connector.connect(
        host="localhost",
        port=3307,          # local testing, change in AWS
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
    return product_names, vectors

# ---------- 2. Lambda handler ----------
def lambda_handler(event, context):
    query = event.get("query", "")
    if not query:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Query missing"})
        }

    product_names, vectors = get_products()
    vectorizer = TfidfVectorizer()
    vectorizer.fit(product_names)

    query_vec = vectorizer.transform([query]).toarray()
    similarities = cosine_similarity(query_vec, vectors)[0]
    top_indices = similarities.argsort()[-5:][::-1]
    results = [{"product_name": product_names[i], "score": float(similarities[i])} for i in top_indices]

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }
