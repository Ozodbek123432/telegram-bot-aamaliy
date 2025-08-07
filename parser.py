from bs4 import BeautifulSoup
# site ga so'rov jo'natish uchun method
import requests

url = "https://asaxiy.uz/product/televizory-video-i-audio/televizory"
# user haqida jo'natilyotgan ma'lumot
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36'
}
sorov = requests.get(url, headers=headers)
data = sorov.text
# yuklangan ma'lumotlar uchun
product_list = []

soup = BeautifulSoup(data, "html.parser")
main_block = soup.find("div", class_="row")
block = main_block.find_all("div", class_="col-6")
for product in block:
    image = product.find("img", class_="img-fluid")['data-src']
    product_name = product.find("span", class_="product__item__info-title").get_text()
    product_price = product.find("span", class_="product__item-price").get_text()
    product_credit = product.find("div", class_="installment__price").get_text()
    product_list.append({
        "Kampyuter nomi": product_name,
        "Kompyuter rasmi": image,
        "Kompyuter narxi": product_price,
        "Kompyuter credit": product_credit
    })

print(product_list)
