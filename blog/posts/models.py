from django.db import models

# Create your models here.

# for data base

class Category(models.Model):
    name = models.CharField(max_length=100,unique = True)#yo .charfield django lay nai deko ho
#unique = true means hamle same name ko category banauna na milni
    created_at = models.DateTimeField(auto_now_add=True)#auto now add means kaile pani change na huni
    updated_at = models.DateTimeField(auto_now= True)

    def __str__(self):
       return self.name

class Post(models.Model):
  category = models.ForeignKey(Category,on_delete=models.CASCADE)#foreign key use garerw mathi ko category sanga link garako
  name  = models.CharField(max_length=200)
  content = models.TextField()
  author = models.CharField(max_length=100)
  image = models.ImageField(upload_to="posts/")
  created_at = models.DateTimeField(auto_now_add=True)#auto now add means kaile pani change na huni
  updated_at = models.DateTimeField(auto_now= True)

  def __str__(self):
       return f"{self.name} by {self.author}"
  