from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('api/', include('shop.api_urls', namespace='api')),
    path('', include('shop.urls', namespace='shop')),
    path('', RedirectView.as_view(pattern_name='shop:home', permanent=False)),
]
