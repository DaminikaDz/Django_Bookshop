from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Author, Book

User = get_user_model()

class BookViewsTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name='Jan', last_name='Kowalski')
        self.book = Book.objects.create(
            title='Test Book',
            author=self.author,
            description='Opis',
            price=10,
            stock=5,
        )

    def test_home_view(self):
        resp = self.client.get(reverse('shop:home'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Test Book')

    def test_book_list_view(self):
        resp = self.client.get(reverse('shop:book-list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Test Book')

class ApiTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name='Jan', last_name='Kowalski')
        self.book = Book.objects.create(
            title='API Book',
            author=self.author,
            description='Opis',
            price=15,
            stock=3,
        )

    def test_books_list_api(self):
        resp = self.client.get('/api/books/')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'API Book')
