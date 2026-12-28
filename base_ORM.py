from pages.models import Product


keyword = "Filter"
min_price = 25
max_price = 100
is_stock = True
price_list_mode = "price_asc"
max_list = 2

products = Product.objects.all()

if keyword:
    products = products.filter(
        name__icontains=keyword
    )

if min_price is not None:
    products = products.filter(
        price__gte=min_price
    )

if max_price is not None:
    products = products.filter(
        price__lte=max_price
    )

if is_stock:
    products = products.filter(
        stock__gt=0
    )

sort_options = {
    "price_asc": "price",
    "price_desc": "-price",
}

sort_by = sort_options.get(price_list_mode, "price")

products = products.order_by(sort_by)

products_count = products.count()

print("符合条件的产品总数：", products_count)

show_products = products[0: max_list]

for product in show_products:
    print(product.name, product.price)