import uuid
from django.db import models
from Accounts.models import CustomUser

class Post(models.Model):
    post_id = models.UUIDField(editable=False, default=uuid.uuid4, primary_key=True)
    view = models.IntegerField(default=0)
    caption = models.TextField(blank=True, null=True)
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField()
    metadata = models.JSONField(default=dict, blank=True)

    slug = models.SlugField(unique=True)
    tags = models.ManyToManyField("Tags", blank=True)

    file = models.FileField(upload_to='post_media/')

    published_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    likes = models.ManyToManyField(CustomUser, blank=True, related_name='post_likes')

    def __str__(self):
        return f"Post by {self.author.email} at {self.published_at}"


class Tags(models.Model):
    tag = models.CharField(max_length=90, unique=True)
    def __str__(self):
        return self.tag


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    content = models.TextField()
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
