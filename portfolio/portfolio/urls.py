from django.contrib import admin
from django.urls import path, include
from portfolio_app import views

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin panel URL
    path('', views.home, name='home'),  # Home page URL
    path('blog/', include('portfolio_app.urls')),  # Blog section URLs
]
