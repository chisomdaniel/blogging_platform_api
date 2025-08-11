from rest_framework import serializers

from .models import Post, Tag


class TagSerializer(serializers.ModelSerializer):
    """Serializer for the tag model"""

    class Meta:
        model = Tag
        fields = ["name"]


class PostSerializer(serializers.ModelSerializer):
    """Serializer for the post model"""
    tags = serializers.SlugRelatedField(
        many=True, slug_field='name', queryset=Tag.objects.all()
    )

    class Meta:
        model = Post
        fields = ["id", "title", "content", "category", "tags", "createdAt", "updatedAt"]
        read_only_fields = ["id", "createdAt", "updatedAt"]

