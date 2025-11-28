from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'blog'

urlpatterns = [
    path('', views.index, name='index'),
    path('posts/', views.post_list, name='post-list'),
    path('posts/<str:category>', views.post_list, name='post-list-category'),
    path('posts/<int:pk>/', views.post_detail, name='post-detail'),
    path('ticket/', views.ticket, name='ticket'),
    path('posts/<int:id>/comment', views.post_comment, name='post-comment'),
    path('create_post/', views.create_post, name="create-post"),
    path('search/', views.post_search, name='search'),
    path('profile/', views.profile, name='profile'),
    path('profile/delete-post/<int:post_id>', views.delete_post, name='delete-post'),
    path('profile/edit-post/<int:post_id>', views.edit_post, name='edit-post'),
    path('profile/delete-image/<int:image_id>', views.delete_image, name='delete-image'),
    # path('login/', views.user_login, name='login'),
    # path('logout/', views.user_logout, name='logout'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('password-change/', auth_views.PasswordChangeView.as_view(success_url='done'), name='password-change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(), name='password-change-done'),

    path('password-reset/', auth_views.PasswordResetView.as_view(success_url='done'), name='password-reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password-reset-done'),
    path('password-reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(success_url='/blog/password-reset/complete'),
         name="password-reset-confirm"),
    path('password-reset/complete/',
         auth_views.PasswordResetCompleteView.as_view(),
         name="password_reset_complete"),
    path('register/', views.register, name='register'),
    path('account/edit', views.edit_account,name='edit-account')
]
