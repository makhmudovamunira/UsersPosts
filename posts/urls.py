from django.urls import path
from .views import CreatePostView, UsersPostsView, DetailPostView, HomePostsView,\
    UzPostsView, WorldPostsView, EduPostsView, SportPostsView, AddComment

from posts import views
app_name = 'posts'
urlpatterns = [
    path('create/', CreatePostView.as_view(), name='create'),
    path('user_post/', UsersPostsView.as_view(), name='users-post'),
    path('<int:id>/post', DetailPostView.as_view(), name='detail-post'),
    path('', HomePostsView.as_view(), name='home'),

    path('uz/', UzPostsView.as_view(), name='uz'),
    path('world/', WorldPostsView.as_view(), name='world'),
    path('edu/', EduPostsView.as_view(), name='edu'),
    path('sport/', SportPostsView.as_view(), name='sport'),
    path('<int:id>/comments/', AddComment.as_view(), name='comments'),
]