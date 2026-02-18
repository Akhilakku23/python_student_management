from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    #  Shows selected columns in admin list view
    list_display = ('id', 'name', 'email', 'phone', 'joined_date')

    # Adds search bar (works for text fields)
    search_fields = ('name', 'email', 'phone')

    # Adds sidebar filter (good for date)
    list_filter = ('joined_date',)

    # Orders the list alphabetically by name
    ordering = ('name',)
    
# from django.contrib import admin
# from .models import Student

# admin.site.register(Student)
