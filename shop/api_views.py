from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from .models import Book, Order, OrderItem
from .serializers import BookSerializer, OrderSerializer

class BookListAPIView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.query_params.get('q')
        if q:
            qs = qs.filter(title__icontains=q)
        return qs

class BookDetailAPIView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class AddToCartAPIView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def post(self, request, *args, **kwargs):
        book_id = request.data.get('book_id')
        quantity = int(request.data.get('quantity', 1))
        book = get_object_or_404(Book, pk=book_id)

        if not request.user.is_authenticated:
            return Response(
                {'detail': 'Musisz być zalogowany, aby dodać do koszyka.'},
                status=status.HTTP_403_FORBIDDEN,
            )

        order = Order.get_cart_for_user(request.user)
        if not order:
            order = Order.objects.create(user=request.user)

        item, created = OrderItem.objects.get_or_create(order=order, book=book)
        item.quantity += quantity
        item.save()

        serializer = OrderSerializer(order)
        return Response(serializer.data)
