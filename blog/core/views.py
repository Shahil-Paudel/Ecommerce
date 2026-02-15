from django.shortcuts import render
from posts.models import Post
# Create your views here.
def home(request):
    posts = Post.objects.all().order_by('-created_at')[:3]# [:4] is for limit

    
    context = {
        "posts" : posts
    }
    return render(request,'home.html',context)



def about(request):
    return render(request,'about.html')


