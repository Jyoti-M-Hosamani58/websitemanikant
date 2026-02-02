from django.shortcuts import render, redirect, get_object_or_404
from .models import Car, HappyClient, Blog, SearchRequest


def index(request):
    cars = Car.objects.filter(is_available=True)
    happy_clients = HappyClient.objects.filter(is_active=True)
    blogs = Blog.objects.order_by('-created_at')

    return render(request, 'index.html', {
        'cars': cars,
        'happy_clients': happy_clients,
        'blogs': blogs
    })


def about(request):
    happy_clients = HappyClient.objects.filter(is_active=True)
    return render(request, 'about.html', {'happy_clients': happy_clients})


def blog(request):
    blogs = Blog.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'blog.html', {'blogs': blogs})


def blog_single(request, id):
    blog = get_object_or_404(Blog, id=id)
    return render(request, 'blog_single.html', {'blog': blog})


def car(request):
    cars = Car.objects.filter(is_available=True)
    return render(request, 'car.html', {'cars': cars})


def car_single(request):
    return render(request, 'car-single.html')


def car_detail(request, id):
    car = get_object_or_404(Car, id=id)
    return render(request, 'car_detail.html', {'car': car})


def pricing(request):
    cars = Car.objects.all()
    return render(request, 'pricing.html', {'cars': cars})


def contact(request):
    return render(request, 'contact.html')


def save_search(request):
    if request.method == "POST":
        SearchRequest.objects.create(
            from_location=request.POST.get("from_location"),
            to_location=request.POST.get("to_location"),
            pickup_date=request.POST.get("pickup_date"),
            pickup_time=request.POST.get("pickup_time"),
        )
    return redirect("index")
