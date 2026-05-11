from django.contrib import admin
from .models import Electronic

@admin.register(Electronic)
class ElectronicAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'description')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    ordering = ('name',)
    readonly_fields = ('id',)  # If you have an id field, but since it's auto, maybe not needed

    fieldsets = (
        (None, {
            'fields': ('name', 'category', 'price', 'description')
        }),
    )
