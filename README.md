# FastAPI E-Commerce REST API

A backend RESTful API for an e-commerce system built using **FastAPI**, implementing full **CRUD (Create, Read, Update, Delete)** operations with proper request validation and modular project structure.

---

## 🚀 Features

- Full CRUD operations for products
- Modular and scalable project structure
- Pydantic models for data validation
- Service-based architecture
- Interactive Swagger API documentation
- JSON-based data handling (can be extended to database)
- Proper HTTP status codes and error handling

---

## 🛠️ Tech Stack

- **Backend Framework:** FastAPI
- **Language:** Python
- **API Server:** Uvicorn
- **Validation:** Pydantic
- **Data Storage:** JSON (extendable to SQLite/PostgreSQL)

---

## 📂 Project Structure

```
fastapi-ecommerce/
│── app/
│   ├── main.py
│   ├── services/
│   │   └── products.py
│   ├── schema/
│   │   └── product_type.py
│   └── data/
│       └── products.json
│── requirements.txt
│── .gitignore
│── README.md
```

---

## ▶️ Getting Started

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/anshiaggrwal/fastapi-ecommerce-backend.git
cd fastapi-ecommerce-api
```

---

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv fastapienv
```

**Windows**
```bash
fastapienv\Scripts\activate
```

**Mac/Linux**
```bash
source fastapienv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the Application

```bash
uvicorn app.main:app --reload
```

Server will start at:
```
http://127.0.0.1:8000
```

---

## 📘 API Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 👩‍💻 Author

**Anshi Agarwal**  
B.Tech CSE (AIML) Student  

---

## ⭐ Acknowledgements

- FastAPI Documentation
- Python Community
