from django.contrib import admin
from .models import Movie, Product

admin.site.register([Movie, Product])
