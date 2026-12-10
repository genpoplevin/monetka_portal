from django.contrib import admin
from django.urls import path, include
from core.auth_views import login_view, logout_view, dashboard_view


urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('', dashboard_view, name='dashboard'),
    path('cabinet/', include('cabinet.urls')),
    path('knowledge/', include('knowledge.urls')),
    path('structure/', include('structure.urls')),
]
