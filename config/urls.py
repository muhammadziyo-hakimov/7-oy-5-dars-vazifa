from django.contrib import admin
from django.urls import path

from main.views import MovieAPIView, ProductAPIView, MovieEditAPIView, ProductEditAPIView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('movies/', MovieAPIView.as_view()),
    path('movies/<int:pk>/', MovieEditAPIView.as_view()),
    path('prods/<int:pk>/', ProductEditAPIView.as_view()),
    path('prods/', ProductAPIView.as_view())
]
