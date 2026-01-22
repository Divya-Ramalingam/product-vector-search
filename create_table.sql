-- SQL script to create the products_vectors table

CREATE TABLE IF NOT EXISTS products_vectors (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(255) NOT NULL,
    vector JSON NOT NULL
);
