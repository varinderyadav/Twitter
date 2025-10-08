from django.views.generic import *
from django.urls import reverse_lazy
from django.views import View 
from django.shortcuts import render,redirect
from .models import Tweet
from .forms import TweetForm,UserRegistrationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.


def index(request):
    return render(request, 'index.html')


# def tweet_list(request):
#     tweets = Tweet.objects.all().order_by('-created_at')
#     return render(request, 'tweet_list.html' , {'tweets':tweets})


class TweetListView(ListView):
    model = Tweet                         
    template_name = 'tweet_list.html'         
    context_object_name = 'tweets'         
    ordering = ['-created_at']    



# @login_required
# def tweet_create(request):
#     if request.method == "POST":
#         form = TweetForm(request.POST, request.FILES)
#         if form.is_valid():
#             tweet = form.save(commit=False)
#             tweet.user = request.user
#             tweet.save()
#             return redirect('tweet_list')
#     else:
#         form = TweetForm()

#     return render(request, 'tweet_form.html', {'form': form})


class TweetCreate(CreateView):
    model = Tweet
    form_class = TweetForm
    template_name =  'tweet_form.html'
    success_url = reverse_lazy('tweet_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    



# def tweet_edit(request , tweet_id):
#     tweet = get_object_or_404(Tweet , pk = tweet_id, user = request.user)
#     if request.method =="POST":
#         form = TweetForm(request.POST , request.FILES , instance=tweet)
#         if form.is_valid():
#             tweet = form.save(commit=False)
#             tweet.user = request.user
#             tweet.save()
#             return redirect('tweet_list')
#     else:
#         form = TweetForm(instance=tweet)
#         return render(request, 'tweet_form.html', {'form':form})


class TweetEditView(UpdateView):
    model = Tweet
    form_class = TweetForm
    template_name = 'tweet_form.html'
    success_url = reverse_lazy('tweet_list')


    def get_queryset(self):

        return Tweet.objects.filter(user=self.request.user)
    
    def form_valid(self, form):

        form.instance.user = self.request.user
        return super().form_valid(form)






# @login_required
# def tweet_delete(request , tweet_id):
#     tweet = get_object_or_404(Tweet , pk = tweet_id , user = request.user)
#     if request.method =="POST":
#         tweet.delete()
#         return redirect('tweet_list')
#     return render(request , 'tweet_confirm_delete.html' , {'tweet':tweet})


class TweetDeleteView(LoginRequiredMixin, DeleteView):
    model  = Tweet
    template_name = 'tweet_confirm_delete.html'
    success_url = reverse_lazy('tweet_list')
    
    def get_queryset(self ):
        return Tweet.objects.filter(user = self.request.user)







# @login_required
# def register(request):
#     if request.method == "POST":
#         form = UserRegistrationForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.set_password(form.cleaned_data['password1'])
#             user.save()
#             login(request,user)
#             return redirect('tweet_list')
    
    
#     else:
#         form = UserRegistrationForm()

#     return render(request , 'registration/register.html' , {'form':form})


class RegisterView(View):
    form_class = UserRegistrationForm
    template_name = 'registration/register.html'

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('tweet_list')
        return render(request, self.template_name, {'form': form})

    
 
def tweet_list(request):
    query = request.GET.get('q')  
    if query:
        tweets = Tweet.objects.filter(text__icontains=query).order_by('-created_at')
    else:
        tweets = Tweet.objects.all().order_by('-created_at')
    
    return render(request, 'tweet_list.html', {'tweets': tweets, 'query': query})


# class TweetCreate(Sea)