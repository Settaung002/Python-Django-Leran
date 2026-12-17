from django.contrib import admin
from app import models
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "created_at", "updated_at")


class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at", "updated_at")


class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "post", "author", "message", "created_at", "updated_at")


admin.site.register(models.PostModel, PostAdmin)
admin.site.register(models.CategoryModel, CategoryAdmin)
admin.site.register(models.CommentModel, CommentAdmin)