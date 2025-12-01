from django.contrib import admin
from .models import Author, Category, Post, PostCategory, Comment

class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'post_type', 'created_at', 'rating']
    list_filter = ['post_type', 'created_at', 'rating']
    search_fields = ['title', 'content']

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

class AuthorAdmin(admin.ModelAdmin):
    list_display = ['user', 'rating']
    search_fields = ['user__username']

class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'created_at', 'rating']
    list_filter = ['created_at', 'rating']
    search_fields = ['text', 'user__username']

admin.site.register(Author, AuthorAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Post, PostAdmin)
admin.site.register(PostCategory)
admin.site.register(Comment, CommentAdmin)