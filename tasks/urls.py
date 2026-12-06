from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.task_list, name='task_list'),

    # Baaki existing URLs...
    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Profile
    path('profile/', views.profile_view, name='profile'),

    # Tasks
    path('task/create/', views.task_create, name='task_create'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('task/<int:pk>/edit/', views.task_update, name='task_update'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'),

    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('categories/<int:pk>/', views.category_detail, name='category_detail'),
    path('categories/<int:pk>/edit/', views.category_update, name='category_update'),

    # Calendar and Reports
    path('reports/', views.report_view, name='reports'),
    path('calendar/', views.calendar_view, name='calendar'),

    # Settings
    path('settings/', views.settings_view, name='settings'),
    path(
        'settings/password/',
        auth_views.PasswordChangeView.as_view(
            template_name='registration/password_change_form.html',
            success_url='/settings/'
        ),
        name='password_change'
    ),
]