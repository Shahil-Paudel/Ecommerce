from django.shortcuts import render
from .models import Post
# Create your views here.


#getting all posts
def blog_lists(request):
    posts = Post.objects.all()#yo chai fetch matra gareko
     
     #aaba render garna ko lagi

    context = {
        "posts" : posts
    }

    return render(request,'blog_lists.html',context)#last ma context chai render garna ko lagi

#get single post
def blog_detail(request,post_id):
    post = Post.objects.get(id = post_id)

    context = {
        'post' : post
    }


    return render(request,'blog_detail.html',context)