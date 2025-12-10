# Full Stack Data Engineer Demo Application

A simple Django REST API with PostgreSQL, demonstrating CRUD operations, third-party API integration, and data visualization.

## 🚀 Features

- ✅ **Complete CRUD API** - 5 REST endpoints for Product management
- ✅ **External API Integration** - JSONPlaceholder API for user data
- ✅ **Data Visualization** - Matplotlib charts and dashboard statistics  
- ✅ **Interactive Frontend** - HTML dashboard with full CRUD forms
- ✅ **PostgreSQL Database** - Remote database with 28 sample products

## 📋 Prerequisites

- Python 3.11+
- pip (Python package manager)
- PostgreSQL database (already configured)

## 🛠️ Quick Start

### 1. Activate Virtual Environment

```powershell
.venv\Scripts\activate
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Server

```powershell
python manage.py runserver
```

### 4. Open Dashboard

Open `dashboard_simple.html` in your browser or visit `http://127.0.0.1:8000/`

**Note:** Database is already configured with 28 sample products!

## 📚 All 8 API Endpoints

### Base URL: `http://127.0.0.1:8000`

---

### 🔵 CRUD Endpoints (5)

#### 1. List All Products
```http
GET /api/products/
```

#### 2. Create Product
```http
POST /api/products/
Content-Type: application/json

{
  "name": "Wireless Mouse",
  "description": "Ergonomic mouse",
  "price": 29.99,
  "stock_quantity": 100
}
```

#### 3. Get Single Product
```http
GET /api/products/{id}/
```

#### 4. Update Product
```http
PUT /api/products/{id}/
Content-Type: application/json

{
  "name": "Updated Product",
  "price": 39.99,
  "stock_quantity": 150
}
```

#### 5. Delete Product
```http
DELETE /api/products/{id}/
```

---

### 🟢 External API Endpoint (1)

#### 6. Fetch Users from JSONPlaceholder
```http
GET /api/external/users/
```

**Response:**
```json
{
  "success": true,
  "count": 5,
  "users": [
    {
      "id": 1,
      "name": "Leanne Graham",
      "email": "Sincere@april.biz"
    }
  ]
}
```

---

### � Analytics Endpoints (2)

#### 7. Dashboard Statistics
```http
GET /api/analytics/dashboard/
```

**Response:**
```json
{
  "total_products": 28,
  "total_inventory_value": 103518.73,
  "average_price": 3697.10,
  "total_stock": 2010
}
```

#### 8. Generate Chart
```http
GET /api/analytics/chart/
```

**Response:**
```json
{
  "chart": "data:image/png;base64,iVBORw0KGgo...",
  "chart_type": "bar"
}
```

---

## 🧪 Testing with PowerShell

```powershell
# List all products
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/products/" -Method GET

# Create product
$body = @{
    name = "Gaming Keyboard"
    price = 89.99
    stock_quantity = 50
} | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/products/" -Method POST -Body $body -ContentType "application/json"

# Get dashboard stats
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/analytics/dashboard/" -Method GET

# Fetch external API
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/external/users/" -Method GET
```

---

## 🎨 Using the Frontend Dashboard

1. **Open** `dashboard_simple.html` in your browser
2. **Use the interactive cards** to test all CRUD operations:
   - **CREATE**: Fill form and click "Create Product"
   - **READ**: Click "Load All Products"
   - **UPDATE**: Enter ID and new values, click "Update"
   - **DELETE**: Enter ID and click "Delete"
   - **EXTERNAL API**: Click "Load Users"
   - **VISUALIZATION**: Click "View Dashboard" or "Generate Chart"

---

## 📁 Project Structure

```
Demotask/
├── config/                      # Django project configuration
│   ├── settings.py             # Database, apps, middleware
│   └── urls.py                 # Root URL routing
├── products/                    # CRUD app
│   ├── models.py               # Product model (single table)
│   ├── serializers.py          # JSON conversion
│   ├── views.py                # CRUD + External API
│   └── urls.py                 # Product routes
├── analytics/                   # Data visualization app
│   ├── views.py                # Dashboard stats + Charts
│   └── urls.py                 # Analytics routes
├── dashboard_simple.html        # Interactive frontend
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
└── manage.py                    # Django commands
```

---

## 🛠️ Tech Stack

- **Backend**: Django 5.0.1 + Django REST Framework 3.14.0
- **Database**: PostgreSQL (remote server: 34.93.200.175)
- **Visualization**: Matplotlib 3.8.2, Pandas 2.1.4
- **Frontend**: HTML5 + JavaScript Fetch API
- **External API**: JSONPlaceholder (free, no auth required)

---

 

### ✅ Task 1: "Basic CRUD functionality via REST APIs"
- **Implementation**: 5 CRUD endpoints using Django REST Framework's ModelViewSet
- **Files**: `products/views.py` (ProductViewSet), `products/models.py` (Product model)
- **Endpoints**: POST, GET (list), GET (detail), PUT, DELETE

### ✅ Task 2: "At least one API integration example"
- **Implementation**: JSONPlaceholder API integration (no authentication required)
- **Files**: `products/views.py` (ExternalAPIViewSet)
- **Endpoint**: GET /api/external/users/

### ✅ Task 3: "Simple data visualization or reporting feature"
- **Implementation**: Dashboard statistics + Matplotlib bar chart
- **Files**: `analytics/views.py` (dashboard_stats, generate_chart)
- **Technologies**: Django aggregation (Sum, Avg), Matplotlib chart generation
- **Endpoints**: GET /api/analytics/dashboard/, GET /api/analytics/chart/

---

## 📊 Database

**Product Model (Single Table):**
```python
- id (Primary Key)
- name (CharField)
- description (TextField)
- price (DecimalField)
- stock_quantity (IntegerField)
- created_at (DateTimeField)
- updated_at (DateTimeField)
```

**Sample Data**: 28 products pre-loaded in PostgreSQL

---

 

1. **Clean Architecture**: Modular design with separate apps (products, analytics)
2. **ModelViewSet Efficiency**: 5 CRUD endpoints from 2 lines of code
3. **Real Database**: PostgreSQL on remote server (not SQLite)
4. **Full Stack**: Backend APIs + Interactive HTML frontend
5. **Data Aggregation**: Uses Django ORM's Sum(), Avg(), Count()
6. **Visualization**: Server-side chart generation with base64 encoding

---

## 🎉 Summary

This demo application fulfills all task requirements:

✅ **CRUD APIs** - 5 RESTful endpoints with Django REST Framework  
✅ **API Integration** - JSONPlaceholder external API  
✅ **Data Visualization** - Dashboard stats + Matplotlib charts  
✅ **PostgreSQL** - Remote database with 28 products  
✅ **Frontend** - Interactive HTML dashboard with full CRUD forms

**Total: 8 API endpoints | 1 Product model | 2 apps (products, analytics)**

 
