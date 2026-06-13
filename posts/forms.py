from django import forms

from posts.models import Post, PostComment


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'image', 'category')


class CommentForm(forms.ModelForm):
    class Meta:
        model = PostComment
        fields = ('comment',)