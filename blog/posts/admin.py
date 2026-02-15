from django.contrib import admin

# Register your models here.
from .models import Category,Post

#hamle models.py ma create garepachi admin.py ma register garnai parcha
# Register your models here.
admin.site.register(Category)
admin.site.register(Post)
