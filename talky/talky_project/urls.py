from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),          

    path("", include("core.urls")),            
    path("", include("forum.urls")),            
    path("auth/", include("Auth.urls")),        
    path("profile/", include("UserProfile.urls")),  
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
