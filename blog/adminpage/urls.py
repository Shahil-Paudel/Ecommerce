from django.urls import path

from .views import *


urlpatterns = [
path('main/', dashboard_main,name="dashboard_main"),
#category routs
path('category/list/',list_category ,name="list_category"),
path('category/add/',add_category ,name="add_category"),
path('category/update/<int:cat_id>/',update_category ,name="update_category"),
 path('category/delete/<int:cat_id>/',delete_category ,name="delete_category"),
#post routs
path('post/list/',list_post,name="list_post"),
path('post/add/',add_post ,name="add_post"),
path('post/update/<int:post_id>/',update_post ,name="update_post"),
 path('category/delete/<int:cat_id>/',delete_post ,name="delete_post"),

]