from django.contrib import admin
from .models import Post,Category


# Register your models here.
# admin.site.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title","author", "category", "date_posted", "content", "image") 
    search_fields = ("title", "content")
    list_filter =("category",)

admin.site.register(Post, PostAdmin)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)
    list_filter= ("name",)

admin.site.register(Category, CategoryAdmin)
