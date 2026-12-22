from fastapi import FastAPI

app = FastAPI()

data = [
    {
        "id": 1,
        "name": "Mouse",
        "category": "Electronics",
        "price": 300,
    },
    {
        "id": 2,
        "name": "Keyboard",
        "category": "Electronics",
        "price": 800,
    },
    {
        "id": 3,
        "name": "Monitor",
        "category": "Electronics",
        "price": 10000,
    }
]

@app.get("/")
async def root():
    return {"message": "hello world from fastapi"}

@app.get("/products")
async def products():
    return {"products": data}

@app.get("/products/{id}")
async def product_by_id(id:int):
    product = None

    for pd in data:
        if pd["id"] == id:
            product = pd

    return product if product != None else "product not found"

@app.post("/products")
async def add_products(body:dict):
    data.append(body)
    return body

@app.delete("/products")
async def delete_products(id: int):
    for pd in data:
        if pd["id"] == id:                
            data.pop(id-1)
    return data