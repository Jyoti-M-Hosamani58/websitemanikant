from django.contrib import admin
from .models import Car, HappyClient, Blog, SearchRequest


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price_per_km', 'is_available')
    list_filter = ('is_available',)
    search_fields = ('name', 'brand')


@admin.register(HappyClient)
class HappyClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'role')


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('title',)


@admin.register(SearchRequest)
class SearchRequestAdmin(admin.ModelAdmin):
    list_display = ('from_location', 'to_location', 'pickup_date', 'pickup_time', 'created_at')
    list_filter = ('pickup_date',)
    search_fields = ('from_location', 'to_location')
