from django.db import models
from django.utils import timezone
from users.models import User


NEW, VERIFIED=['new', 'verified']
WORLD, UZ, SPORT, EDU = ['world', 'uz', 'sport', 'edu']




class Post(models.Model):

    TYPE_ChOISE=(
        (NEW,NEW),
        (VERIFIED,VERIFIED)
    )

    TYPE_CATEGORY=(
        (WORLD,WORLD),
        (UZ,UZ),
        (SPORT,SPORT),
        (EDU,EDU),
    )

    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to='post_images/', default='default_post.jpg')
    category=models.CharField(max_length=15, choices=TYPE_CATEGORY, default=UZ)
    type = models.CharField(default=NEW, choices=TYPE_ChOISE)
    created_at = models.DateTimeField(default=timezone.now)
    view_counts = models.IntegerField(default=0)


    def __str__(self):
        return self.title

class PostComment(models.Model):
    comment = models.TextField()
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username}'s comment on {self.post.title}"

