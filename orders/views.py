from decimal import Decimal
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from products.models import Item
from .models import Order, OrderItem


def _cart(request):
    return request.session.setdefault('cart', {})

def menu_view(request):
    items = Item.objects.filter(is_available=True)
    category = request.GET.get('category', '')
    if category:
        items = items.filter(category=category)
    return render(request, 'menu.html', {'menu_items': items, 'categories': Item.CATEGORY_CHOICES, 'selected_category': category})

def cart_view(request):
    cart = _cart(request)
    rows, total = [], Decimal('0.00')
    for item_id, quantity in cart.items():
        item = Item.objects.filter(pk=item_id, is_available=True).first()
        if item:
            quantity = max(1, min(int(quantity), 50))
            line_total = item.item_price * quantity
            rows.append({'item': item, 'quantity': quantity, 'line_total': line_total})
            total += line_total
    return render(request, 'orders/cart.html', {'rows': rows, 'total': total})

def add_to_cart(request, item_id):
    if request.method != 'POST':
        return redirect('menu')
    item = get_object_or_404(Item, pk=item_id, is_available=True)
    cart = _cart(request)
    cart[str(item.pk)] = min(int(cart.get(str(item.pk), 0)) + 1, 50)
    request.session.modified = True
    messages.success(request, f'{item.item_name} added to your cart.')
    return redirect(request.POST.get('next') or 'menu')

def remove_from_cart(request, item_id):
    if request.method == 'POST':
        cart = _cart(request)
        cart.pop(str(item_id), None)
        request.session.modified = True
    return redirect('cart')

def checkout_view(request):
    cart = _cart(request)
    available = {str(i.pk): i for i in Item.objects.filter(pk__in=cart.keys(), is_available=True)}
    if not available:
        messages.info(request, 'Your cart is empty. Add some dishes first.')
        return redirect('menu')
    if request.method == 'POST':
        name, email, phone = (request.POST.get(k, '').strip() for k in ('customer_name', 'email', 'phone'))
        address = request.POST.get('delivery_address', '').strip()
        if not name or not email or not phone:
            messages.error(request, 'Name, email and phone are required.')
            return redirect('checkout')
        with transaction.atomic():
            order = Order.objects.create(customer=request.user if request.user.is_authenticated else None,
                customer_name=name, email=email, phone=phone, delivery_address=address,
                notes=request.POST.get('notes', '').strip())
            total = Decimal('0.00')
            for item_id, item in available.items():
                quantity = max(1, min(int(cart.get(item_id, 1)), 50))
                OrderItem.objects.create(order=order, menu_item=item, item_name=item.item_name,
                    unit_price=item.item_price, quantity=quantity)
                total += item.item_price * quantity
            order.total_amount = total
            order.save(update_fields=['total_amount'])
        request.session['cart'] = {}
        messages.success(request, f'Your order #{order.pk} has been placed.')
        return redirect('order_success', order_id=order.pk)
    summary = [{'item': item, 'quantity': max(1, min(int(cart.get(key, 1)), 50))} for key, item in available.items()]
    total = sum((row['item'].item_price * row['quantity'] for row in summary), Decimal('0.00'))
    return render(request, 'orders/checkout.html', {'summary': summary, 'total': total})

def order_success_view(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    if order.customer_id and request.user != order.customer and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view that order.')
        return redirect('home')
    return render(request, 'orders/success.html', {'order': order})
