# Create your views here.
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from category.models import Brand, Category, Sneaker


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
        brand_id: str | None = request.POST.get("brand") or None
        category_id: str | None = request.POST.get("category") or None

        Sneaker.objects.create(
            brand_id=int(brand_id) if brand_id else None,
            category_id=int(category_id) if category_id else None,
            name=request.POST.get("name", ""),
            size=int(request.POST.get("size", 0)),
            price=float(request.POST.get("price", 0)),
            rating=float(request.POST.get("rating", 0)),
            release_date=request.POST.get("release_date"),
        )
        return redirect("sneaker_list")

    context = {
        "brands": Brand.objects.all(),
        "categories": Category.objects.all(),
    }
    return render(request, "create.html", context)