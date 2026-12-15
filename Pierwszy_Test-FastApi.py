from fastapi  import FastAPI, HTTPException


app = FastAPI()

items: list[dict] = [
    {"id": 1, "name": "Macbook m5", "price": 5500, "in_stock": True},
    {"id": 2, "name": "Macbook m4", "price": 5300, "in_stock": True},
    {"id": 3, "name": "Macbook m3", "price": 4300, "in_stock": False},

]   

@app.get("/items")
def get_items(
    max_price: float |None = None,
    in_stock: bool |None = None,
)   ->list[dict]:

    result: list[dict] = items

    if(max_price is not None):
        result = [item for item in result if item["price"] <= max_price ]

    if(in_stock is not None):
        result =[item for item in result if item["in_stock"] == in_stock]

    return result


@app.get("/items/{item_id}")

def get_item(item_id: int) -> dict:
    for item in items:
        if(item["id"] == item_id):
            return item


    raise HTTPException(status_code=404, detail="Item not found")

