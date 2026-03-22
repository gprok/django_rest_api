from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'company_name', 'rating', 'created_at']
    list_filter = ['rating', 'company_name']
    search_fields = ['company_name', 'content']

