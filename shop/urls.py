from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book-list'),
    path('books/<int:pk>/', views.book_detail, name='book-detail'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='add-to-cart'),
    path('cart/item/<int:pk>/update/', views.update_cart_item, name='update-cart-item'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.my_orders, name='my-orders'),
    path('orders/<int:pk>/', views.order_summary, name='order-summary'),
    path("cart/update-qty/", views.update_cart_quantity, name="update-cart-qty"),

]
