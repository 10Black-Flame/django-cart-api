# Django Cart API

A Django REST Framework shopping cart API. Each authenticated user has one cart, and each product can appear only once in that cart.

## Requirements and installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

From the directory containing `manage.py`, configure the environment and migrate:

```powershell
$env:DJANGO_SECRET_KEY = 'replace-with-a-random-secret'
$env:DJANGO_DEBUG = 'true'
$env:DJANGO_ALLOWED_HOSTS = '127.0.0.1,localhost'
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`DJANGO_SECRET_KEY` is required for production. `DJANGO_DEBUG` defaults to `False`; `DJANGO_ALLOWED_HOSTS` defaults to `127.0.0.1,localhost`. Do not commit `.env`, databases, virtual environments, or secrets.

## Architecture

```text
User -> Cart -> CartItem -> Product
```

A cart is created automatically when an authenticated user first views or adds to it. Cart item quantities must be positive and cannot exceed current product stock. The database enforces one product per cart and a minimum quantity of one.

## Authentication

All cart endpoints require authentication. The project supports DRF session authentication and HTTP Basic authentication. For local browser use, log in through Django admin; API clients may send an `Authorization: Basic ...` header.

## Endpoints

All routes use the `/api/cart/` prefix.

### Add item

`POST /api/cart/add-item/`

```json
{"product_id": 1, "quantity": 2}
```

Adding an existing product increases its cart quantity. The final quantity must not exceed stock.

### View cart

`GET /api/cart/get-cart/`

Returns only the authenticated user's items:

```json
[{"id": 1, "product": 1, "product_name": "Laptop", "quantity": 2}]
```

### Update item

`PUT /api/cart/update-item/<item_id>/`

```json
{"quantity": 3}
```

The item must belong to the authenticated user's cart.

### Remove item

`DELETE /api/cart/remove-item/<item_id>/`

Returns `204 No Content` when successful.

## Common responses

- `401 Unauthorized`: authentication is required or invalid.
- `400 Bad Request`: invalid quantity, missing fields, or quantity greater than stock.
- `404 Not Found`: the requested cart item is not in the authenticated user's cart.
- A nonexistent `product_id` is reported as a DRF validation error.
