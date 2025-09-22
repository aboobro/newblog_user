from django import forms 
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields  =['comment']
        widgets = {
            'tetx':  forms.Textarea(attrs={'rows': 3, 'placeholder': 'ozph qoldiring'}),
        }