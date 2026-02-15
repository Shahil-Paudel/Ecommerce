from django.urls import path
from .views import blog_lists, blog_detail


urlpatterns = [

path('blogs/',blog_lists,name='blog_lists'),
path("blog/<int:post_id>",blog_detail,name="blog_detail")

]