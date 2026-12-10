from django.urls import path
from .views import knowledge_list, knowledge_detail, knowledge_manage

urlpatterns = [
    path('', knowledge_list, name='knowledge_list'),
    path('<int:pk>/', knowledge_detail, name='knowledge_detail'),
    path('manage/', knowledge_manage, name='knowledge_manage'),
]
