from django import forms

from category.models import Sneaker


class SneakerForm(forms.ModelForm):
    class Meta:
        model = Sneaker
        fields = ["brand", "category", "name", "size", "price", "rating", "release_date", "image"]

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price is not None and price <= 0:
            raise forms.ValidationError("Цена должна быть больше 0")
        return price

    def clean_name(self):
        name = self.cleaned_data.get("name", "")
        if len(name.strip()) < 2:
            raise forms.ValidationError("Название должно быть длиннее 1 символа")
        return name.strip()