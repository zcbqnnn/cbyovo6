from flask import Flask, render_template, request
from momo import search_momo
from PChome import search_PChome
import os

app = Flask(__name__)

def price_to_int(price):
    return int(
        price.replace("NT$", "")
             .replace("$", "")
             .replace(",", "")
             .strip()
    )

@app.route("/", methods=["GET", "POST"])

def index():

    products = []

    if request.method == "POST":

        keyword = request.form["keyword"]

        momo_products = search_momo(keyword)
        pchome_products = search_PChome(keyword)

        products = momo_products + pchome_products

        sort_price = request.form.get("sort_price")
        budget = request.form.get("budget")

        if budget:

            budget = int(budget)

            products = [
                p for p in products
                if price_to_int(p["price"]) <= budget
            ]

        if sort_price:

            products.sort(
            key=lambda x: price_to_int(x["price"])
            )

    return render_template(
        "index.html",
        products=products
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)