import psycopg2
from parser import *

connect = psycopg2.connect(
    host="localhost",
    user="postgres",
    database="ozodbek",
    password="ozodbek1211"
)

cursor = connect.cursor()

def product_create():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            Kampyuter_nomi VARCHAR(255),
            Kompyuter_rasmi VARCHAR(255),
            Kompyuter_narxi VARCHAR(255),
            Kompyuter_credit VARCHAR(255)
        );
    """)

    connect.commit()
    print("Table yaraldi")

product_create()

def insert_products_info():
    cursor.execute("""
            INSERT INTO products (kampyuter_nomi, kompyuter_rasmi, kompyuter_narxi, kompyuter_credit)
            VALUES (%s, %s, %s, %s)
        """, (product_name, image, product_price, product_credit))
    connect.commit()
    print("Ma'lumotlar saqlandi")


def get_info():
    cursor.execute("""
        SELECT *
        FROM products
    """)

    products = cursor.fetchall()

    print(products)
    return products
get_info()
connect.commit()