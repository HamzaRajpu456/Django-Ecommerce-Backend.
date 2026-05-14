# 🛒 Multi-Vendor E-Commerce API

A production-style Multi-Vendor E-Commerce Backend API built with:

- Django
- Django REST Framework (DRF)
- PostgreSQL
- JWT Authentication

This project demonstrates real-world backend development concepts including:

- Authentication & Authorization
- Role-based permissions
- Product management
- Cart system
- Order processing
- Payment workflow
- Filtering & Pagination
- Email notifications
- API security

---

# 🚀 Features

## 👤 Authentication System

- User Registration
- JWT Login Authentication
- Access & Refresh Tokens
- Role-based users:
  - Customer
  - Vendor

---

## 🛍 Product Module

Vendors can:

- Create products
- Update products
- Delete products

Users can:

- View products
- Search products
- Filter products

---

## 🛒 Cart Module

Authenticated users can:

- Add products to cart
- Update quantity
- Remove cart items
- View cart details

---

## 📦 Order Module

Users can:

- Place orders
- Convert cart into order
- View order history

System automatically:

- Creates order items
- Calculates total price
- Deducts stock
- Clears cart after order

---

## 💳 Payment Module

- Mock payment workflow
- Transaction ID generation
- Payment status handling
- Order confirmation after payment

---

## 🔐 Security Features

- JWT Authentication
- Role-based permissions
- Protected APIs

---

## ⚡ Advanced Features

- Pagination
- Search
- Filtering
- Email notifications

---

# 🧱 Tech Stack

| Technology | Purpose |
|---|---|
| Django | Backend Framework |
| Django REST Framework | API Development |
| PostgreSQL | Database |
| Simple JWT | Authentication |
| django-filter | Filtering |
| Git & GitHub | Version Control |

---

# 📂 Project Structure

```bash
ecommerce/
│
├── apps/
│   ├── users/
│   ├── products/
│   ├── cart/
│   ├── orders/
│   └── payments/
│
├── ecommerce/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/django-ecommerce-api.git
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Linux/Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure PostgreSQL

Create PostgreSQL database and update:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'example_db',
        'USER': 'username',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 5️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7️⃣ Run Server

```bash
python manage.py runserver
```

---

# 🔑 Authentication

This project uses JWT Authentication.

## Login Endpoint

```http
POST /api/users/login/
```

### Response

```json
{
  "access": "your_access_token",
  "refresh": "your_refresh_token"
}
```

---

# 📌 API Endpoints

# 👤 Users

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/users/register/` | Register user |
| POST | `/api/users/login/` | Login user |

---

# 🛍 Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products/` | List products |
| POST | `/api/products/` | Create product |
---

# 🛒 Cart

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/cart/add/` | Add to cart |
| GET | `/api/cart/` | View cart |
| PATCH | `/api/cart/update/{id}/` | Update quantity |
| DELETE | `/api/cart/remove/{id}/` | Remove item |

---

# 📦 Orders

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/orders/create/` | Create order |
| GET | `/api/orders/history/` | Order history |

---

# 💳 Payments

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/payments/pay/` | Make payment |

---

# 🔍 Filtering & Search

## Search Products

```http
GET /api/products/?search=laptop
```

---

## Filter Products by Category

```http
GET /api/products/?category=1
```

---

# 📄 Pagination

Pagination is enabled globally.

Example response:

```json
{
  "count": 20,
  "next": "...",
  "previous": null,
  "results": []
}
```

---

# 🔐 Permissions

| Role | Permissions |
|---|---|
| Vendor | Manage products |
| Customer | Place orders |
| Authenticated User | Manage cart |

---


# 📧 Email System

Order confirmation emails are sent using Django email backend.

---

# 🔥 Future Improvements

- Stripe Integration
- Docker Support
- Celery & Redis
- Product Image Upload
- Reviews & Ratings
- Wishlist System
- Real-time Notifications

---

# 👨‍💻 Author

Developed by: Ameer Hamza

---

# 📜 License

This project is for learning and educational purposes.
