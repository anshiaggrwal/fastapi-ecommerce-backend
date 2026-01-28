from dotenv import load_dotenv
import os
from fastapi import FastAPI, Request, HTTPException, Depends, Query, Path
from services.products import get_all_products, add_product, remove_product, change_product, load_products
from typing import List, Dict
from fastapi.responses import JSONResponse


load_dotenv()
app = FastAPI() # created app to create routes

@app.middleware("http")   #Runs for every HTTP request (GET, POST, PUT, DELETE)
async def lifecycle(request:Request, call_next):
    print("Before request")
    response = await call_next(request)
    response.headers["lifecycle"] = "mas_inside"
    print("After request")
    return response

def common_login():
    return "hello there"


# there are 4 operations - create, read, update, delete i.e., post, get, put, delete

# / is the static route i.e., if we hit the base url, it will return the welcome message
@app.get("/", response_model = dict)  # should return a string only
def root(dep = Depends(common_login)):
    DB_PATH = os.getenv("BASE_URL")
    return JSONResponse(
        status_code = 200,   #can change also
        content = {
            "message": "welcome to fastapi ecommerce application.", 
            "dependency": dep, 
            "data_path": DB_PATH
        },
    )

    

# dynamic route - /items/{item_id} - it will return the item details based on the item_id passed in the url
# @app.get("/products")
# def get_products():
#     return get_all_products()

# filter by name

#names will be in query form like /products?name=abc
#understand query parameters - optional parameters passed in the url after ? mark
@app.get("/products", response_model = dict)
def list_products(
    dep = Depends(load_products),
    name: str = Query(
        default = None, 
        min_length = 1, 
        max_length = 50, 
        description = "search by product name (case insensitive)"
    ),
    sort_by_price: bool = Query(
        default = False,
        description = "Sort products by price "
    ),
    order : str = Query(
        default = "asc",
        description = "Sort order when sort_by_price = true. Allowed values: 'asc', 'desc'",
    ),
    limit: int = Query(
        default = 10,
        gt = 0,
        lt = 100,
        description = "No. of items to return"
    ),
    offset: int = Query(
        default = 0,
        ge = 0,
        description = "The number of items to skip before starting to collect the result set."
    )   
):
    products = dep   # depends(load_products)
    if name:
        needle = name.strip().lower()
        products = [p for p in products if needle in p.get("name", "").lower()] # If "name" does not exist → return ""
        
    if not products:
        raise HTTPException(status_code = 404, detail = f"No products found matching name = {name}.")
    
    if sort_by_price:
        reverse = order.lower()
        if reverse not in ("asc", "desc"):
            raise HTTPException(status_code = 400, detail = "Invalid order value. Allowed values are 'asc' and 'desc'.")
        reverse = order == "desc"
        products.sort(key = lambda p:p.get("price", 0), reverse = reverse)
    
    total = len(products)
    products = products[offset:offset +limit]  
    return {"total": total, "items": products}

# understand path parameters - mandatory parameters passed in the url path

@app.get("/products/{product_id}", response_model=dict)
def get_product_by_id(product_id: str = Path(
    ...,  # ellipsis means mandatory parameter
    min_length = 36, max_length = 36, description = "Enter the UUID of the product",
    examples = "123e4567-e89b-12d3-a456-426614174000"
)):
    products = get_all_products()
    for product in products:
        if product.get("id") == product_id:
            return product
    raise HTTPException(status_code = 404, detail = f"Product with p_id {product_id} not available.")

# checking all these here in query is very hectic hence we use pydantic models in request and response body



# method POST
from schema.product_type import Product_type, ProductUpdate
from uuid import uuid4, UUID
from datetime import datetime



@app.post("/products", status_code = 201)  # 201 means created
def create_product(product: Product_type):   
    product_dict = product.model_dump(mode = "json")
    product_dict["id"] = str(uuid4())
    product_dict["created_at"] = datetime.utcnow().isoformat() + "Z"
    try:
        add_product(product_dict)
    except ValueError as e:
        raise HTTPException(status_code = 400, detail = str(e))

    return product.model_dump(mode = "json")

#delete operation

@app.delete("/products/{product_id}")
def delete_product(product_id: UUID = Path(..., description = "Product_uuid")):
    try:
        res = remove_product(str(product_id))
        return res
    except Exception as e:
        raise HTTPException(status_code = 400, detail = str(e))
    
    
# Update
@app.put("/products/{product_id}")
def update_product(product_id: UUID = Path(..., description = "Product UUID"), payload: ProductUpdate = ...):
    try:
        update_product = change_product(str(product_id), payload.model_dump(mode = "json", exclude_unset =True))  # only include the fields user actually sent
        return update_product
    except ValueError as e:
        raise HTTPException(status_code = 404, detail = str(e))




