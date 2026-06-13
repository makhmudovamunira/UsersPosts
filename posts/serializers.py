from rest_framework import serializers
from users.models import User
from posts.models import Post


# class PostSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Post
#         fields = ('id', 'title', 'content', 'author', 'image', 'type', 'category' ,'verified', 'created_at')
#         search_fields = ('title', 'content','author.username')

