from django.contrib import admin
from django.urls import path, include  # ⬅ Додаємо include сюди

urlpatterns = [
    path('admin/', admin.site.urls),
    path('lab3/', include('lab3.urls')),  # ⬅ Підключаємо urls нашої аплікухи
]