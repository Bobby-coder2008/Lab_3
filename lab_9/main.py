from flask import Flask, render_template, request

app = Flask(__name__)


products = [
    {'prod_name': 'Диван', 'price': 12000, 'in_stock': False, 'id': 0},
    {'prod_name': 'Стол', 'price': 7000, 'in_stock': True, 'id': 1},
    {'prod_name': 'Стул', 'price': 3000, 'in_stock': False, 'id': 2},
]


@app.route('/')
def main():
    return render_template('index.html', products_list=products)


@app.route('/in_stock/<int:product_id>', methods=['PATCH'])
def modify_product(product_id):
    global products
    in_stock = request.json.get('in_stock', False)
    for product in products:
        if product['id'] == product_id:
            product['in_stock'] = in_stock
            break
    return '', 204

@app.route('/add', methods=['POST'])
def add_product():
    data = request.json
    id_last = products[-1]['id']
    id_new = id_last + 1
    data['id'] = id_new
    products.append(data)
    return 'Ok'

if __name__ == '__main__':
    app.run(debug=True)

