# The Golden Fork — Restaurant Management System

A Django-based restaurant web application built on the supplied starter project. It includes a public homepage, menu browsing, session-based cart, customer checkout, order management, reservations, registration/login, and Django admin management.

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py makemigrations products orders
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
Open http://127.0.0.1:8000/ for the website and http://127.0.0.1:8000/admin/ for administration.

## First-time setup
1. Sign in to `/admin/` using the superuser account.
2. Add menu items under **Menu items**. Add a name, description, price, category, and optionally an image URL. Set **Available** to on.
3. Manage incoming **Orders** and **Reservations** in the admin. Update their status as work progresses.
4. Test the customer journey: menu → add to cart → cart → checkout → order confirmation.

## Main features
- Menu catalogue with categories and vegetarian/availability flags.
- Session cart and checkout; prices are calculated server-side from database records.
- Order and order-line records with status tracking in admin.
- Table reservation request form with date and guest-count validation.
- Customer registration, login, profile, and logout.
- Django REST Framework endpoint: `GET/POST /api/products/items/`.

## Notes before production
This is a learning/college project configuration. Replace the sample restaurant contact details, configure a private `SECRET_KEY`, set `DEBUG=False`, restrict `ALLOWED_HOSTS`, configure HTTPS and production static/media storage, and add payment integration only if required. Checkout currently records an order request; it does not collect online payments or provide live delivery tracking.
