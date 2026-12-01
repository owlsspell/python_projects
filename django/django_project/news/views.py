from django.shortcuts import render, redirect
from .models import Articles
from .forms import ArticlesForm
from django.views.generic import DetailView, UpdateView, DeleteView

def news_home(request):
     news = Articles.objects.order_by("-id")
     return render(request, "news/index.html", {"news":news})


class NewsDetailView(DetailView):
     model = Articles
     template_name = 'news/details_view.html'
     context_object_name = 'article'


class NewsUpdateView(UpdateView):
     model = Articles
     template_name = 'news/create.html'

     # fields = ['title', 'anons', 'full_text', 'date']
     form_class = ArticlesForm


class NewsDeleteView(DeleteView):
     model = Articles
     template_name = 'news/delete.html'
     success_url = '/news'


def create(request):
     error = ''
     if request.method == 'POST':
          form = ArticlesForm(request.POST)
          if form.is_valid():
               form.save()
               return redirect('news_home')
          else:
               error = "Form is not valid"

     data = {
          'form': ArticlesForm(),
          'error': error
     }
     return render(request, "news/create.html", data)
