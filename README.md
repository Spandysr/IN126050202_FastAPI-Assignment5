# 📦 FastAPI Day 6 — Search, Sort & Pagination

This project is **Assignment 5** of the FastAPI Internship Training at **Innomatics Research Labs**.  
It demonstrates how to build real-world API features — keyword search, sorting, and pagination — using FastAPI and Python.

---

## 🚀 How to Run

**1. Install dependencies**
```bash
pip install fastapi uvicorn
```

**2. Start the server**
```bash
uvicorn main:app --reload
```

**3. Open Swagger UI in your browser**
```
http://127.0.0.1:8000/docs
```

---

## 📋 What's Implemented

| Q | Endpoint | Feature | Method |
|---|----------|---------|--------|
| Q1 | `GET /products/search` | Search products by keyword (case-insensitive) | GET |
| Q2 | `GET /products/sort` | Sort by `price` or `name`, ascending or descending | GET |
| Q3 | `GET /products/page` | Paginate products list with page & limit | GET |
| Q4 | `GET /orders/search` | Search orders by customer name | GET |
| Q5 | `GET /products/sort-by-category` | Sort by category A→Z, then price within each | GET |
| Q6 | `GET /products/browse` | Combined: Search + Sort + Paginate in one endpoint | GET |
| ⭐ | `GET /orders/page` | Bonus — Paginate the orders list | GET |

---

## 🔍 Endpoint Details

### Q1 — Search Products
```
GET /products/search?keyword=mouse
GET /products/search?keyword=MOUSE       ← same result (case-insensitive)
GET /products/search?keyword=laptop      ← returns friendly "no results" message
```

### Q2 — Sort Products
```
GET /products/sort                             ← defaults: price, asc
GET /products/sort?sort_by=price&order=asc     ← cheapest first
GET /products/sort?sort_by=price&order=desc    ← most expensive first
GET /products/sort?sort_by=name&order=asc      ← A to Z
GET /products/sort?sort_by=category            ← returns validation error
```

### Q3 — Paginate Products
```
GET /products/page                       ← defaults: page=1, limit=2
GET /products/page?page=1&limit=2        ← first 2 products
GET /products/page?page=2&limit=2        ← next 2 products
GET /products/page?page=1&limit=1        ← 1 product per page, total_pages=4
```

### Q4 — Search Orders
> First place a few orders using `POST /orders`, then:
```
GET /orders/search?customer_name=rahul   ← finds all orders with "rahul" in name
GET /orders/search?customer_name=xyz     ← returns friendly "no orders found" message
```

### Q5 — Sort by Category then Price
```
GET /products/sort-by-category
```
Returns: Electronics (cheaper first) → Stationery (cheaper first)

### Q6 — Browse (All-in-One)
```
GET /products/browse                                              ← all defaults
GET /products/browse?keyword=e&sort_by=price&order=asc&page=1&limit=2
GET /products/browse?sort_by=name&order=desc&page=1&limit=2
```

### ⭐ Bonus — Paginate Orders
> Place 5+ orders first, then:
```
GET /orders/page?page=1&limit=3
GET /orders/page?page=2&limit=3
```

---

## 🗂️ Project Structure

```
YOUR_UNIQUE_INTERNID_FASTAPI/
└── ASSIGNMENT 5/
    ├── main.py
    ├── README.md
    ├── Q1_Output.png
    ├── Q2_Output.png
    ├── Q3_Output.png
    ├── Q4_Output.png
    ├── Q5_Output.png
    ├── Q6_Output.png
    └── Bonus_Output.png
```

---

## 🧠 Key Concepts Used

- **Search** — `keyword.lower() in p["name"].lower()` for case-insensitive matching
- **Sort** — `sorted(list, key=lambda p: p[field], reverse=True/False)`
- **Multi-key Sort** — `sorted(list, key=lambda p: (p["category"], p["price"]))` (Q5)
- **Pagination** — `start = (page - 1) * limit`, then `list[start : start + limit]`
- **Total Pages** — `math.ceil(total / limit)`
- **Route Order Rule** — All fixed routes (`/search`, `/sort`, `/page`) placed **above** variable routes (`/{id}`)
- **Query params** — `Query(default=..., ge=..., le=...)` for validation

---

## ✅ Submission Checklist

- [x] Q1 — Search works case-insensitively, friendly message for no results
- [x] Q2 — All 4 sort combinations work, invalid sort_by returns error
- [x] Q3 — Pagination formula correct, total_pages accurate
- [x] Q4 — Orders searchable by customer name
- [x] Q5 — Products sorted by category then price
- [x] Q6 — Browse combines all three operations in correct order
- [x] ⭐ Bonus — Orders paginated correctly

---

Built with ❤️ using **FastAPI** · **Pydantic** · **Python**  
Internship Training — **Innomatics Research Labs**
