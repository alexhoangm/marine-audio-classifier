"""audio URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app.views import register_user
from django.contrib.auth.views import LogoutView, LoginView
from django.conf import settings
from django.conf.urls.static import static


from app import views

urlpatterns = [

    # Admin sitre
    path('admin/', admin.site.urls),

    

    # Authentication site
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('register/', register_user, name="register"),
    path("logout/", LogoutView.as_view(template_name='index.html'), name="logout"),

    # Redirect to front page
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),

    # Redirect to ...dashboard/
    path('dashboard/', views.dashboard, name='dashboard'),
    # path('dashboard.html/', views.dashboard, name='dashboard'),

    # Redirect to ...upload/
    path('upload/', views.Document_save_upload),
    path('upload/', views.upload, name='upload'),

    # path('upload.html/', views.dashboard, name='upload'),

    # Redirect to ...map/
    # path('map/', views.dashboard, name='map'),
    # path('map.html/', views.dashboard, name='map'),
    path('history/', views.history, name='history'),

    path('labelstudio/', views.labelstudio, name='labelstudio'),
    # Redirect to ...index/ (logout)
    path('logout/', views.logout_view, name='logout'),

    # Redirect to .../demo
    path('demo/', views.Document_save),
    path('demo/', views.demo, name='demo'),

    path('labelstudio/', views.labelstudio_view, name='labelstudio'),

    
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
