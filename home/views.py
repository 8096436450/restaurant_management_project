from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils import timezone
from products.models import Item
from orders.models import Reservation


def home_view(request):
    featured = Item.objects.filter(is_available=True)[:6]
    return render(request, 'home.html', {'restaurant_name': 'The Golden Fork', 'featured_items': featured})

def about_view(request):
    return render(request, 'about.html', {'restaurant_name': 'The Golden Fork'})

def contact_view(request):
    return render(request, 'contact.html')

def reservation_view(request):
    if request.method == 'POST':
        data = request.POST
        try:
            date = timezone.datetime.strptime(data.get('reservation_date', ''), '%Y-%m-%d').date()
            if date < timezone.localdate():
                raise ValueError
            guests = int(data.get('guests', 0))
            if not 1 <= guests <= 20:
                raise ValueError
            Reservation.objects.create(
                customer_name=data.get('customer_name', '').strip(), email=data.get('email', '').strip(),
                phone=data.get('phone', '').strip(), reservation_date=date,
                reservation_time=data.get('reservation_time'), guests=guests,
                special_request=data.get('special_request', '').strip())
            messages.success(request, 'Reservation request received. We will contact you to confirm it.')
            return redirect('reservation')
        except (ValueError, TypeError):
            messages.error(request, 'Please enter a valid future date and a guest count from 1 to 20.')
    return render(request, 'reservations.html', {'today': timezone.localdate().isoformat()})
