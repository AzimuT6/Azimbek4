from django.contrib import admin
from category.models import Brand, Sneaker, Category

# Register your models here.

admin.site.register(Sneaker)
admin.site.register(Brand)
admin.site.register(Category)
