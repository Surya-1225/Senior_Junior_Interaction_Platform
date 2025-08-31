from django.shortcuts import render,redirect
from .models import userProfile,post,comments
from django.http import HttpResponseForbidden
# Create your views here.
def Home(request):
    username = request.session.get('username')
    posts = post.objects.all().order_by('-created_at')
    return render(request,'home.html',{'posts':posts,'username':username})

def SignupPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = userProfile(username = username, email = email, password = password)
        user.save()
        request.session['username'] = username

        return redirect('home')


    return render(request,'signup.html')

def LoginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = userProfile.objects.get(username=username, password=password)
            request.session['username'] = username
            return redirect('home')
        except userProfile.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def AddComment(request, post_id):
    if request.method == "POST":
        content = request.POST.get('content')
        username = request.session.get('username')
        comments.objects.create(post_id=post_id, content=content, author=username)
        return redirect('home')
    
def EditComment(request, comment_id):
    comment = comments.objects.get(id=comment_id)
    if comment.author != request.session.get('username'):
        return HttpResponseForbidden()

    if request.method == "POST":
        comment.content = request.POST.get('content')
        comment.save()
        return redirect('home')

    return render(request, 'edit_comment.html', {'comment': comment})

def DeleteComment(request, comment_id):
    comment = comments.objects.get(id=comment_id)
    if comment.author == request.session.get('username'):
        comment.delete()
    return redirect('home')

def CreatePost(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        author = request.session.get('username')
        post.objects.create(title=title, description=description, author=author)
        return redirect('home')
    return render(request, 'create_post.html')