from django.contrib import admin
from django.forms import fields
from .models import Post, Tags, Comment


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('post_id', 'author', 'view', 'published_at')

    fieldsets = (
        ("create post",{
            "fields":("content","tags","file","author")
        }),
    )


admin.site.register(Tags)
