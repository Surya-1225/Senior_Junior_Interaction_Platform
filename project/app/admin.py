from django.contrib import admin
from .models import userProfile, post, comments

admin.site.register(userProfile)
admin.site.register(post)
admin.site.register(comments)
