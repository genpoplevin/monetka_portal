from django.urls import path
from .views import structure_tree

urlpatterns = [
    path('', structure_tree, name='structure_tree'),
]
