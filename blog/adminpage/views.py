from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from posts.models import Category,Post
from .forms import CategoryForm, PostForm
from django.contrib import messages
# Create your views here.
@login_required
@staff_member_required
def dashboard_main(request):
    return render(request,'main.html')

#category list
@login_required
@staff_member_required
def list_category(request):
    categories = Category.objects.all()
    context = {
        "categories" : categories
    }
    return render(request,'category/category_list.html',context)

#add category form
@login_required
@staff_member_required
def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)#get data from form
        if form.is_valid():#check if form data is valid or not
            form.save()#if valid data , save from data to database
            messages.success(request,"Category added successfully")
            return redirect("list_category")#redirect to category list page
        else:
            messages.success(request,"Error adding cayegory")

    else:
        form = CategoryForm()  
        return render(request,'category/category_form.html', {"form" : form})
#update category
@login_required
@staff_member_required
def update_category(request,cat_id):
    category = Category.objects.get(id = cat_id)
    if request.method == "POST":
        form = CategoryForm(request.POST,instance=category)
        if form.is_valid():
            form.save()
            messages.success(request,"Category updated Successfully")
            return redirect("list_category")
        else:
            messages.error(request,"Error updating category.")
    else:
        form = CategoryForm(instance=category)
    return render(request,'category/category_form.html', {"form" : form})

#delete category
def delete_category(request,cat_id):
   category = Category.objects.get(id = cat_id)
   category.delete()
   messages.success(request,"Category deleted successfully.")
   return redirect("list_category")


#post list
def list_post(request):
    posts = Post.objects.all()
    context = {
        'posts' : posts
    }
    return render(request,'post/post_list.html',context)

#add postform
@login_required
@staff_member_required
def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST,request.FILES)#get data from form
        if form.is_valid():#check if form data is valid or not
            form.save()#if valid data , save from data to database
            messages.success(request,"Post added successfully")
            return redirect("list_post")#redirect to category list page
        else:
            messages.success(request,"Error adding post")

    else:
        form = PostForm()  
        return render(request,'post/post_form.html', {"form" : form})
#update category
def update_post(request,post_id):
     post = Post.objects.get(id = post_id)#get single post

     if request.method == "POST":
        form = PostForm(request.POST,request.FILES,instance=post)#get data from form
        if form.is_valid():#check if form data is valid or not
            form.save()#if valid data , save from data to database
            messages.success(request,"Post updated successfully")
            return redirect("list_post")#redirect to category list page
        else:
            messages.error(request,"Error updating post")
     else:
         form = PostForm(instance=post)  
     return render(request,'post/post_form.html', {"form" : form})
   
 #delete post
def delete_post(request,post_id):
     post = Post.objects.get(id = post_id)#get single post
     post.delete()
     messages.success(request,"Poost deleted successfully")
     return redirect("list_post")
