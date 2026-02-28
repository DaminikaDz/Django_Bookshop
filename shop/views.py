from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Book, Order, OrderItem
from .forms import BookSearchForm, ReviewForm, CheckoutForm

def home(request):
    books = Book.objects.all()[:8]
    return render(request, 'shop/home.html', {'books': books})

def book_list(request):
    form = BookSearchForm(request.GET or None)
    qs = Book.objects.all()
    if form.is_valid():
        data = form.cleaned_data
        if data.get('query'):
            qs = qs.filter(
                Q(title__icontains=data['query']) |
                Q(author__first_name__icontains=data['query']) |
                Q(author__last_name__icontains=data['query'])
            )
        if data.get('min_price') is not None:
            qs = qs.filter(price__gte=data['min_price'])
        if data.get('max_price') is not None:
            qs = qs.filter(price__lte=data['max_price'])
        if data.get('category'):
            qs = qs.filter(category__icontains=data['category'])
        if data.get('available_only'):
            qs = qs.filter(stock__gt=0)
    return render(request, 'shop/book_list.html', {'books': qs, 'form': form})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    reviews = book.reviews.select_related('user')
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Musisz być zalogowany, aby dodać recenzję.')
            return redirect('login')
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            try:
                review.save()
                messages.success(request, 'Dziękujemy za recenzję!')
                return redirect('shop:book-detail', pk=book.pk)
            except Exception:
                messages.error(request, 'Już dodałeś recenzję tej książki.')
    else:
        form = ReviewForm()
    return render(request, 'shop/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'form': form,
    })

@login_required
def cart_view(request):
    order = Order.get_cart_for_user(request.user)
    return render(request, 'shop/cart.html', {'order': order})

@login_required
def add_to_cart(request, pk):
    book = get_object_or_404(Book, pk=pk)
    order = Order.get_cart_for_user(request.user)
    if not order:
        order = Order.objects.create(user=request.user)
    item, created = OrderItem.objects.get_or_create(order=order, book=book)
    item.quantity += 1
    item.save()
    messages.success(request, f'Dodano "{book.title}" do koszyka.')
    return redirect('shop:book-detail', pk=book.pk)

@login_required
def update_cart_item(request, pk):
    order = Order.get_cart_for_user(request.user)
    if not order:
        return redirect('shop:cart')
    item = get_object_or_404(OrderItem, pk=pk, order=order)
    if request.method == 'POST':
        qty = int(request.POST.get('quantity', 1))
        if qty <= 0:
            item.delete()
        else:
            item.quantity = qty
            item.save()
    return redirect('shop:cart')

@login_required
def checkout(request):
    order = Order.get_cart_for_user(request.user)
    if not order or order.items.count() == 0:
        messages.error(request, 'Twój koszyk jest pusty.')
        return redirect('shop:book-list')

    if request.method == 'POST':
        form = CheckoutForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            order.status = Order.STATUS_PLACED
            order.save()
            messages.success(request, 'Zamówienie zostało złożone!')
            return redirect('shop:order-summary', pk=order.pk)
    else:
        form = CheckoutForm(instance=order)

    return render(request, 'shop/checkout.html', {'order': order, 'form': form})

@login_required
def order_summary(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'shop/order_summary.html', {'order': order})

@login_required
def my_orders(request):
    orders = request.user.orders.exclude(status=Order.STATUS_CART)
    return render(request, 'shop/my_orders.html', {'orders': orders})


from django.http import JsonResponse
from django.views.decorators.http import require_POST

@require_POST
@login_required
def update_cart_quantity(request):
    item_id = request.POST.get("item_id")
    delta = int(request.POST.get("delta", 0))

    order = Order.get_cart_for_user(request.user)
    item = get_object_or_404(OrderItem, id=item_id, order=order)

    item.quantity += delta

    if item.quantity <= 0:
        item.delete()
        quantity = 0
    else:
        item.save()
        quantity = item.quantity

    return JsonResponse({
        "quantity": quantity,
        "item_total": float(item.subtotal) if quantity > 0 else 0,
        "order_total": float(order.total_price)
    })
