from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from category.forms import SneakerForm
from category.models import Sneaker


def sneaker_list(request: HttpRequest) -> HttpResponse:
    sneakers = Sneaker.objects.all()

    search: str | None = request.GET.get("search")
    price_min: str | None = request.GET.get("price_min")
    price_max: str | None = request.GET.get("price_max")
    sort: str | None = request.GET.get("sort")

    if search:
        sneakers = sneakers.filter(name__icontains=search)

    if price_min:
        sneakers = sneakers.filter(price__gte=price_min)

    if price_max:
        sneakers = sneakers.filter(price__lte=price_max)

    if sort:
        if sort == "price_asc":
            sneakers = sneakers.order_by("price")
        elif sort == "price_desc":
            sneakers = sneakers.order_by("-price")
        elif sort == "rating_desc":
            sneakers = sneakers.order_by("-rating")
        elif sort == "rating_asc":
            sneakers = sneakers.order_by("rating")

    context = {
        "sneakers": sneakers,
        "search": search or "",
        "price_min": price_min or "",
        "price_max": price_max or "",
        "sort": sort or "",
    }
    return render(request, "list.html", context)


def sneaker_detail(request: HttpRequest, id: int) -> HttpResponse:
    sneaker: Sneaker = Sneaker.objects.get(id=id)
    return render(request, "detail.html", {"sneaker": sneaker})


def sneaker_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = SneakerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("sneaker_list")
    else:
        form = SneakerForm()

    return render(request, "create.html", {"form": form})