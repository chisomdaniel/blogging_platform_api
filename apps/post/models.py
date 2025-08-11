from django.db import models
from django.utils import timezone


class Tag(models.Model):
    '''Post tags'''
    name = models.CharField(max_length=250, unique=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)


class Post(models.Model):
    '''The post model'''
    title = models.CharField(max_length=250)
    content = models.TextField()
    category = models.CharField(max_length=250)
    tags = models.ManyToManyField(Tag, related_name="posts")
    createdAt = models.DateTimeField(default=timezone.now)
    updatedAt = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        ordering = ["-createdAt"]

    def __str__(self):
        return f'Post: {self.title}'