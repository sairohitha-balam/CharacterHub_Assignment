from django.contrib import admin
from django.urls import path, include
from rest_framework import routers


router = routers.DefaultRouter()

urlpatterns = [
    path('', include(router.urls)),
    path('api/', include('apps.demo.urls')),
    path('admin/', admin.site.urls),
]

