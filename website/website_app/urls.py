from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('blog/<int:id>/', views.blog_single, name='blog-single'),  # ✅ Must exist
    path('car/', views.car, name='car'),
    path('car-single/', views.car_single, name='car-single'),
    path('pricing/', views.pricing, name='pricing'),
    path('contact/', views.contact, name='contact'),
    path('save-search/', views.save_search, name='save_search'),
]
