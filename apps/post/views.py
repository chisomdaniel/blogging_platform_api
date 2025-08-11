from rest_framework import status, generics, filters
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Post, Tag
from .serializers import PostSerializer, TagSerializer


class PostListView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'content', 'category']

class PostCreateAndListView(APIView):
    """View to list all post"""

    # def get(self, request, *args, **kwargs):
    #     """Get a list of all the post available in the blog"""
    #     try:
    #         posts = Post.objects.all().order_by('createdAt')
    #         serializer = PostSerializer(posts, many=True)
    #         return Response(serializer.data, status.HTTP_200_OK)
    #     except Exception as e:
    #         print(e)
    #         return Response({
    #             'error': 'Internal server error while fetching posts'
    #         }, status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request, *args, **kwargs):
        """Create a new blog post"""
        try:
            data = request.data
            tags = data['tags']

            for i in tags:
                tag_serializer = TagSerializer(data={'name':i})
                if tag_serializer.is_valid():
                    tag_serializer.save()
            serializer = PostSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status.HTTP_201_CREATED)
            return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(e)
            return Response({
                'error': 'Internal server error while creating new post'
            }, status.HTTP_500_INTERNAL_SERVER_ERROR)

class PostRetrieveUpdateAndDeleteView(APIView):
    """Retrieve a post, delete and update a post"""

    def get(self, request, id, *args, **kwargs):
        try:
            post = Post.objects.get(id=id)
            serializer = PostSerializer(post)
            return Response(serializer.data, status.HTTP_200_OK)
        except Post.DoesNotExist:
            return Response({
                'error': 'Post not found'
            }, status.HTTP_404_NOT_FOUND)
        except Exception as e:
            print(e)
            return Response({
                'error': 'Server error while fetching post'
            }, status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def put(self, request, id, *args, **kwargs):
        try:
            data = request.data
            if not data:
                return Response({
                    'error': 'No data provided'
                }, status.HTTP_400_BAD_REQUEST)
            
            post = Post.objects.get(id=id)
            serializer = PostSerializer(post, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status.HTTP_200_OK)
            return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)
        except Post.DoesNotExist:
            return Response({
                'error': 'Post not found'
            }, status.HTTP_404_NOT_FOUND)
        except Exception as e:
            print(e)
            return Response({
                'error': 'Internal server error while updating post'
            }, status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, id, *args, **kwargs):
        try:
            post = Post.objects.get(id=id)
            post.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Post.DoesNotExist:
            return Response({
                'error': 'Post not found'
            }, status.HTTP_404_NOT_FOUND)
        except Exception as e:
            print(e)
            return Response({
                'error': 'Error while deleting post'
            }, status.HTTP_500_INTERNAL_SERVER_ERROR)

