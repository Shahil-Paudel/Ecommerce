from django import forms
from posts.models import Category,Post

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
        
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = "__all__"