from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('api/search/', views.search_events, name='search_events'),
    path('api/register/<int:event_id>/', views.register_event, name='register_event'),
    path('api/leaderboard/<int:event_id>/', views.event_leaderboard, name='event_leaderboard'),
]