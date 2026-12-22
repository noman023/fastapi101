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
