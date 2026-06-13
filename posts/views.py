from rest_framework.permissions import IsAuthenticated
from django.urls import reverse
from posts.forms import PostForm, CommentForm
from django.shortcuts import redirect, render
from rest_framework.views import APIView
from .models import NEW, VERIFIED, Post, WORLD, UZ, SPORT, EDU, PostComment
from django.contrib import messages
from django.db.models import Q
from django.db.models import F



class CreatePostView(APIView):


    def get(self, request):
        form=PostForm()
        if request.user.is_authenticated:
            return render(request, 'posts/create_post.html', {'form': form})
        else:
            print("authentifikatsiyadann utmagan")
            return redirect( 'landing_page')

    def post(self, request, *args, **kwargs):
        post_form = PostForm(request.POST, request.FILES)

        if post_form.is_valid():
            post = post_form.save(commit=False)
            post.author = request.user
            post.type = NEW
            post.save()

            print("Malumot saqlandi")
            messages.success(request, "Post saqlandi")
            return redirect('landing_page')

        print("Malumot saqlanmadi")
        return render(request, 'posts/create_post.html', {'form': post_form})


class UsersPostsView(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            posts=Post.objects.filter(author=request.user)
            return render(request, 'posts/users_post.html', {'posts': posts})
        else:
            print("authentifikatsiyadann utmagan")
            messages.danger(request, "Login qilmagansiz ")
            return redirect('landing_page')


class DetailPostView(APIView):
    def get(self, request, id):
        comment = CommentForm()
        post = Post.objects.get(id=id)
        if post.type == NEW and post.author == request.user:
            return render(request, 'posts/post_detail.html', {'post': post})
        if post.type == NEW and post.author != request.user:
            return redirect( 'landing_page')
        if post.type == VERIFIED:
            post.view_counts = F('view_counts') + 1
            post.save()
            comment_count = PostComment.objects.filter(post=post).count()
            return render(request, 'posts/post_detail.html', {'post': post, 'comment_count': comment_count, 'comment': comment})

        return redirect( 'landing_page')

class HomePostsView(APIView):
    def get(self, request):
        posts = Post.objects.filter(type=VERIFIED).order_by('-created_at')
        return render(request, 'posts/home.html', {'posts': posts})


class UzPostsView(APIView):
    def get(self, request):
        posts = Post.objects.filter(Q(category = UZ) & Q(type=VERIFIED)).order_by('-created_at')
        return render(request, 'posts/uz.html', {'posts': posts})

class WorldPostsView(APIView):
    def get(self, request):
        posts = Post.objects.filter(Q(category = WORLD) & Q(type=VERIFIED)).order_by('-created_at')
        return render(request, 'posts/world.html', {'posts': posts})

class SportPostsView(APIView):
    def get(self, request):
        posts = Post.objects.filter(Q(category = SPORT) & Q(type=VERIFIED)).order_by('-created_at')
        return render(request, 'posts/sport.html', {'posts': posts})

class EduPostsView(APIView):
    def get(self, request):
        posts = Post.objects.filter(Q(category = EDU) & Q(type=VERIFIED)).order_by('-created_at')
        return render(request, 'posts/edu.html', {'posts': posts})

class AddComment(APIView):

    def post(self, request, id):
        post = Post.objects.get(id=id)
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            PostComment.objects.create(comment=comment_form.cleaned_data['comment'], post=post, user=request.user)
            return redirect( reverse('posts:detail-post', kwargs={'id': post.id}) )
        return redirect( reverse('posts:detail-post', kwargs={'id': post.id}) )