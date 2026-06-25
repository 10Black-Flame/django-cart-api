# Django Cart API

A simple Django REST API for managing a shopping cart. This project demonstrates how to build a basic cart system with Django and Django REST Framework, using SQLite for data storage.

## Features

- Add products to the cart
- Update the quantity of an existing cart item
- Remove items from the cart
- View all items currently in the cart
- Enforce basic stock checks before adding or updating items

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite

## Project Structure

```text
cart_api/
├── cart/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── manage.py
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd cart_api
```

### 2. Create and activate a virtual environment

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## API Endpoints

All cart routes are prefixed with:

```text
/api/cart/
```

### Add item to cart

- Method: POST
- URL: `/api/cart/add-item/`

Example request body:

```json
{
  "product_id": 1,
  "quantity": 2
}
```

### Update cart item

- Method: PUT
- URL: `/api/cart/update-item/<item_id>/`

Example request body:

```json
{
  "quantity": 3
}
```

### Remove cart item

- Method: DELETE
- URL: `/api/cart/remove-item/<item_id>/`

### Get cart contents

- Method: GET
- URL: `/api/cart/get-cart/`

## Example Response

```json
{
  "id": 1,
  "product": 1,
  "product_name": "Laptop",
  "quantity": 2
}
```

## Notes

This project is a beginner-friendly example of building a RESTful cart API with Django. It is intended for learning and demonstration purposes rather than production use.

## Future Improvements

Possible enhancements include:

- Add product creation endpoints
- Add authentication and authorization
- Improve cart logic with totals and checkout flow
- Add tests for API behavior
