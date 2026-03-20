from fastapi import FastAPI, Query, Response
from pydantic import BaseModel, Field
from typing import Optional
import math

app = FastAPI(title="FastAPI Day 6 - Search, Sort & Pagination")

# ─────────────────────────────────────────────
#  DATA
# ─────────────────────────────────────────────

products = [
    {"id": 1, "name": "Wireless Mouse",  "category": "Electronics", "price": 499,  "in_stock": True},
    {"id": 2, "name": "Notebook",        "category": "Stationery",  "price": 99,   "in_stock": True},
    {"id": 3, "name": "USB Hub",         "category": "Electronics", "price": 799,  "in_stock": False},
    {"id": 4, "name": "Pen Set",         "category": "Stationery",  "price": 49,   "in_stock": True},
]

orders = []
order_counter = 1


# ─────────────────────────────────────────────
#  PYDANTIC MODEL
# ─────────────────────────────────────────────

class OrderRequest(BaseModel):
    customer_name: str = Field(..., min_length=2)
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0, le=20)


# ─────────────────────────────────────────────
#  HOME ROUTE
# ─────────────────────────────────────────────

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Day 6 - Search, Sort & Pagination"}


# ─────────────────────────────────────────────
#  GET ALL PRODUCTS
# ─────────────────────────────────────────────

@app.get("/products")
def get_all_products():
    return {"total": len(products), "products": products}


# ══════════════════════════════════════════════
#  Q1 — GET /products/search
#  Search by keyword (case-insensitive)
#  FIXED route — above /products/{product_id}
# ══════════════════════════════════════════════

@app.get("/products/search")
def search_products(keyword: str = Query(...)):
    results = [
        p for p in products
        if keyword.lower() in p["name"].lower()
    ]

    if not results:
        return {
            "message": f"No products found for: {keyword}",
            "total_found": 0,
            "products": []
        }

    return {
        "keyword": keyword,
        "total_found": len(results),
        "products": results
    }


# ══════════════════════════════════════════════
#  Q2 — GET /products/sort
#  Sort by 'price' or 'name', asc or desc
#  FIXED route — above /products/{product_id}
# ══════════════════════════════════════════════

@app.get("/products/sort")
def sort_products(
    sort_by: str = Query(default="price"),
    order:   str = Query(default="asc"),
):
    valid_sort_by = ["price", "name"]
    valid_order   = ["asc", "desc"]

    if sort_by not in valid_sort_by:
        return {"error": f"Invalid sort_by '{sort_by}'. Choose from {valid_sort_by}"}

    if order not in valid_order:
        return {"error": f"Invalid order '{order}'. Choose 'asc' or 'desc'"}

    reverse = (order == "desc")
    sorted_products = sorted(products, key=lambda p: p[sort_by], reverse=reverse)

    return {
        "sort_by": sort_by,
        "order":   order,
        "total":   len(sorted_products),
        "products": sorted_products
    }


# ══════════════════════════════════════════════
#  Q3 — GET /products/page
#  Paginate products list
#  FIXED route — above /products/{product_id}
# ══════════════════════════════════════════════

@app.get("/products/page")
def paginate_products(
    page:  int = Query(default=1, ge=1),
    limit: int = Query(default=2, ge=1, le=20),
):
    total       = len(products)
    total_pages = math.ceil(total / limit)
    start       = (page - 1) * limit
    items       = products[start: start + limit]

    return {
        "page":        page,
        "limit":       limit,
        "total":       total,
        "total_pages": total_pages,
        "products":    items
    }


# ══════════════════════════════════════════════
#  Q5 — GET /products/sort-by-category
#  Sort by category A-Z, then price asc within each
#  FIXED route — above /products/{product_id}
# ══════════════════════════════════════════════

@app.get("/products/sort-by-category")
def sort_by_category():
    result = sorted(products, key=lambda p: (p["category"], p["price"]))
    return {
        "sort": "category (A-Z) then price (asc) within each",
        "total": len(result),
        "products": result
    }


# ══════════════════════════════════════════════
#  Q6 — GET /products/browse
#  Combined: Search + Sort + Paginate in ONE endpoint
#  FIXED route — above /products/{product_id}
# ══════════════════════════════════════════════

@app.get("/products/browse")
def browse_products(
    keyword: Optional[str] = Query(None),
    sort_by: str  = Query(default="price"),
    order:   str  = Query(default="asc"),
    page:    int  = Query(default=1, ge=1),
    limit:   int  = Query(default=4, ge=1, le=20),
):
    valid_sort_by = ["price", "name"]
    valid_order   = ["asc", "desc"]

    if sort_by not in valid_sort_by:
        return {"error": f"Invalid sort_by '{sort_by}'. Choose from {valid_sort_by}"}
    if order not in valid_order:
        return {"error": "Invalid order. Choose 'asc' or 'desc'"}

    # Step 1 — Filter by keyword
    result = products[:]
    if keyword is not None:
        result = [p for p in result if keyword.lower() in p["name"].lower()]

    # Step 2 — Sort
    reverse = (order == "desc")
    result  = sorted(result, key=lambda p: p[sort_by], reverse=reverse)

    # Step 3 — Paginate
    total       = len(result)
    total_pages = math.ceil(total / limit) if total > 0 else 1
    start       = (page - 1) * limit
    paged       = result[start: start + limit]

    return {
        "keyword":     keyword,
        "sort_by":     sort_by,
        "order":       order,
        "page":        page,
        "limit":       limit,
        "total_found": total,
        "total_pages": total_pages,
        "products":    paged
    }


# ─────────────────────────────────────────────
#  Variable route — MUST be BELOW all fixed routes
# ─────────────────────────────────────────────

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            return p
    return {"error": "Product not found"}


# ─────────────────────────────────────────────
#  ORDERS — fixed routes first, then variable
# ─────────────────────────────────────────────

@app.get("/orders")
def get_all_orders():
    return {"total": len(orders), "orders": orders}


# ══════════════════════════════════════════════
#  Q4 — GET /orders/search
#  Search orders by customer_name (case-insensitive)
#  FIXED route — above any /orders/{id}
# ══════════════════════════════════════════════

@app.get("/orders/search")
def search_orders(customer_name: str = Query(...)):
    results = [
        o for o in orders
        if customer_name.lower() in o["customer_name"].lower()
    ]

    if not results:
        return {
            "message": f"No orders found for: {customer_name}",
            "total_found": 0,
            "orders": []
        }

    return {
        "customer_name": customer_name,
        "total_found":   len(results),
        "orders":        results
    }


# ══════════════════════════════════════════════
#  BONUS — GET /orders/page
#  Paginate the orders list
#  FIXED route — above any /orders/{id}
# ══════════════════════════════════════════════

@app.get("/orders/page")
def paginate_orders(
    page:  int = Query(default=1, ge=1),
    limit: int = Query(default=3, ge=1, le=20),
):
    total       = len(orders)
    total_pages = math.ceil(total / limit) if total > 0 else 1
    start       = (page - 1) * limit
    items       = orders[start: start + limit]

    return {
        "page":        page,
        "limit":       limit,
        "total":       total,
        "total_pages": total_pages,
        "orders":      items
    }


# ─────────────────────────────────────────────
#  POST /orders — Place an order (creates test data for Q4 & Bonus)
# ─────────────────────────────────────────────

@app.post("/orders")
def place_order(data: OrderRequest, response: Response):
    global order_counter

    product = None
    for p in products:
        if p["id"] == data.product_id:
            product = p
            break

    if not product:
        return {"error": "Product not found"}

    if not product["in_stock"]:
        return {"error": f"'{product['name']}' is out of stock"}

    order = {
        "order_id":      order_counter,
        "customer_name": data.customer_name,
        "product_id":    product["id"],
        "product_name":  product["name"],
        "quantity":      data.quantity,
        "total_price":   product["price"] * data.quantity,
        "status":        "confirmed"
    }

    orders.append(order)
    order_counter += 1
    response.status_code = 201
    return order
