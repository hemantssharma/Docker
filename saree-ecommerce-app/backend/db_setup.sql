CREATE TABLE IF NOT EXISTS sarees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL
);
INSERT INTO sarees (name, price) VALUES ('Banarasi Silk', 2500), ('Kanjeevaram', 3200);

