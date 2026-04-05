from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('books/', views.user_book_list, name='user_book_list'),
    path('book/<int:pk>/', views.user_book_detail, name='user_book_detail'),
    path('register/', views.user_register, name='user_register'),
    path('login/', views.user_login, name='user_login'),
    path('my-books/', views.my_books, name='my_books'),
    path('profile/', views.profile_view, name='profile'),

    path('admin-login/', views.admin_login, name='admin_login'),
    path('logout/', views.logout_view, name='logout'),

    path('password-reset/',
         auth_views.PasswordResetView.as_view(
             template_name='library_app/password_reset_form.html',
             email_template_name='library_app/password_reset_email.html',
             subject_template_name='library_app/password_reset_subject.txt'
         ),
         name='password_reset'),

    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='library_app/password_reset_done.html'
         ),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='library_app/password_reset_confirm.html'
         ),
         name='password_reset_confirm'),

    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='library_app/password_reset_complete.html'
         ),
         name='password_reset_complete'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),
    path('categories/edit/<int:pk>/', views.category_edit, name='category_edit'),
    path('categories/delete/<int:pk>/', views.category_delete, name='category_delete'),

    path('manage-books/', views.book_list, name='book_list'),
    path('manage-books/add/', views.book_create, name='book_create'),
    path('manage-books/edit/<int:pk>/', views.book_edit, name='book_edit'),
    path('manage-books/delete/<int:pk>/', views.book_delete, name='book_delete'),

    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_create, name='student_create'),
    path('students/edit/<int:pk>/', views.student_edit, name='student_edit'),
    path('students/delete/<int:pk>/', views.student_delete, name='student_delete'),

    path('issues/', views.issue_list, name='issue_list'),
    path('issues/add/', views.issue_book, name='issue_book'),
    path('issues/return/<int:pk>/', views.return_book, name='return_book'),
]