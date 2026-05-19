from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tasks.urls')),  # Directs home traffic to your app
    
    # CRITICAL: This line registers 'login', 'logout', etc. into the system!
    path('accounts/', include('django.contrib.auth.urls')), 
]