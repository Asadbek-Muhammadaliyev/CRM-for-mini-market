from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path ,include

urlpatterns = [
    path('admin', admin.site.urls),
    path('clients/', include('clients.urls')),
    path('contracts/', include('contracts.urls')),
    path('optom/', include('optom.urls')),
    path('payment/', include('payment.urls')),
    path('', include('security.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)