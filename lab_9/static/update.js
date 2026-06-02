function updateProd(el) {
    let product_id = el.value
    fetch('/in_stock/'+product_id,{
        method: 'PATCH',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({'in_stock': el.checked})
    })
    // console.log(product_id)
}

function addProd() {
        let ProductName = document.getElementById('product_name').value
        let price = document.getElementById('price').value
        fetch('/add',{
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({'prod_name': ProductName,
            'price': price,
            'in_stock': true})
    })
    console.log("Add")
}