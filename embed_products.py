import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import mysql.connector
import json

# ---------- 1. Load CSV ----------
df = pd.read_csv("products.csv")

# ---------- 2. Generate embeddings ----------
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['product_name'])

# Convert each row to a list
vectors = X.toarray().tolist()

# ---------- 3. Connect to MySQL ----------
conn = mysql.connector.connect(
    host="localhost",
    port=3307,  # remember we used 3307
    user="root",
    password="password",
    database="products"
)
cursor = conn.cursor()

# ---------- 4. Insert products and vectors ----------
for i, row in df.iterrows():
    product_id = int(row['product_id'])
    product_name = row['product_name']
    vector_json = json.dumps(vectors[i])
    
    cursor.execute("""
        INSERT INTO products_vectors (product_id, product_name, vector)
        VALUES (%s, %s, %s)
    """, (product_id, product_name, vector_json))

conn.commit()
cursor.close()
conn.close()

print("✅ All products inserted with embeddings.")
