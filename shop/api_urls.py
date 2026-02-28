from django.urls import path
from . import api_views

app_name = 'api'

urlpatterns = [
    path('books/', api_views.BookListAPIView.as_view(), name='book-list'),
    path('books/<int:pk>/', api_views.BookDetailAPIView.as_view(), name='book-detail'),
    path('cart/add/', api_views.AddToCartAPIView.as_view(), name='cart-add'),
]
