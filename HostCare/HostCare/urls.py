from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('gestion_users.urls')),
    path('consultations/', include('gestion_consultation.urls')),
]
