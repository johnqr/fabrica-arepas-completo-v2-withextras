from django.contrib import admin
from .models import Arepa

@admin.register(Arepa)
class ArepaAdmin(admin.ModelAdmin):
    list_display = ('name','price','is_active','created_at')
    list_filter = ('is_active',)
    search_fields = ('name','description')
    readonly_fields = ('created_at',)
