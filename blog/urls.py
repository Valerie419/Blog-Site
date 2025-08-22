from django.urls import path

from . import views

from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('home/', views.home, name="home"),
    path('signin/', views.signin, name="signin"),
    path('signup/', views.signup, name="signup"),
    path('signout/', views.signout, name="signout"),
    path('single_post/<int:id>/', views.single_post, name="single_post"),

    path('user/', views.user_home, name="user_home"),
    path('create_post/', views.create_post, name="create_post"),
    path('delete/<int:id>/', views.delete_post, name="delete_post"),
    path('update/<int:id>/', views.update_post, name="update_post")
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
