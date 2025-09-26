from multiprocessing import context
from django.shortcuts import render , get_object_or_404 , redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView
from django.views.generic.edit import UpdateView, DeleteView, CreateView
from  django.urls import reverse, reverse_lazy
from .models import Article
from django.shortcuts import render, get_object_or_404, redirect
from .forms import CommentForm
from django.http import HttpResponseRedirect
from django.contrib import messages
from django.shortcuts import redirect


# Create your views here.

def LikeView(request, pk):
    post = get_object_or_404(Article, id=pk)

    if request.user in post.likes.all():
        post.likes.add(request.user)

    else:
        post.likes.remove(request.user)

    return redirect(request.META.get("HTTP_REFERER","article_list"))
    

class ArticleListView(ListView):
    model = Article
    template_name = 'article_list.html' 


class ArticleDetailView(DetailView):
    model = Article
    template_name = 'article_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Like sonini qo‘shish
        stuff = get_object_or_404(Article, id=self.kwargs['pk'])
        total_likes = stuff.total_likes()
        context["total_likes"] = total_likes        
        # Comment form qo‘shish
        context['comment_form'] = CommentForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = self.object
            comment.author = request.user  # login qilgan userdan oladi
            comment.save()
            return redirect('article_detail', pk=self.object.pk)
        context = self.get_context_data(object=self.object)
        context['comment_form'] = form
        return self.render_to_response(context)



class ArticleUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Article
    fields = ("title", "summary", "body", "photo", )
    template_name = "article_update.html"

    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user  

class ArticleDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Article
    template_name = "article_delete.html"
    success_url = reverse_lazy('article_list')

    def test_func(self):
        obj = self.get_object()
        return obj.author == self.request.user
    
class ArticleCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Article
    template_name = 'article_new.html'
    fields = ("title", "summary", "body", "photo",)

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    
    def test_func(self):
        return  self.request.user.is_superuser
    

