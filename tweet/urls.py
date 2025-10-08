from . import views
from django.urls import path

urlpatterns = [
    path('', views.TweetListView.as_view() , name="tweet_list"),
    path('create/', views.TweetCreate.as_view(), name="tweet_create"),
    path('<int:pk>/edit/', views.TweetEditView.as_view(), name="tweet_edit"),
    path('<int:pk>/delete/', views.TweetDeleteView.as_view(), name="tweet_delete"),
    path('register/', views.RegisterView.as_view(), name="register"),





]


