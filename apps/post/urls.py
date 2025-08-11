from django.urls import path

from .views import PostCreateAndListView, PostRetrieveUpdateAndDeleteView, PostListView

urlpatterns = [
    path("", PostListView.as_view(), name='Post-list-view'),
    path("", PostCreateAndListView.as_view(), name="post-view-and-create"),
    path("<id>/", PostRetrieveUpdateAndDeleteView.as_view(), name="post-retrieve-update-delete")
]

