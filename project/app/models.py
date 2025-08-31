from django.db import models

# Create your models here.
class userProfile(models.Model):
    username = models.CharField(max_length=10,unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=20)

    def __str__(self):
        return self.username


class post(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500)
    author = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

class comments(models.Model):
    post = models.ForeignKey(post, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    author = models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)


   
