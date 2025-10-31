# albums/urls.py

from django.urls import path
from .views import AlbumListView, AlbumCreateView, AlbumUpdateView, AlbumDeleteView 

urlpatterns = [
    path('', AlbumListView.as_view(), name='lista_albumes'), 
    path('nuevo/', AlbumCreateView.as_view(), name='crear_album'), 
    
    
    path('editar/<int:pk>/', AlbumUpdateView.as_view(), name='editar_album'),
    path('eliminar/<int:pk>/', AlbumDeleteView.as_view(), name='eliminar_album'),
    
]