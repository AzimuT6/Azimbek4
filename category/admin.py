from django.contrib import admin
from category.models import Brand, Sneaker

# Register your models here.

admin.site.register(Sneaker)
admin.site.register(Brand)