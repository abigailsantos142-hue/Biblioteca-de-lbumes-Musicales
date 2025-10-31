# albums/views.py

from django.shortcuts import render, redirect 
from django.views.generic import ListView, CreateView 
from django.urls import reverse_lazy 
from .models import Album
from .forms import AlbumForm 

# 1. READ (Lectura/Listado de Álbumes)
class AlbumListView(ListView):
    model = Album
    template_name = 'albums/lista.html' 
    context_object_name = 'albumes' 
    
# 2. CREATE (Creación de Nuevo Álbum)
class AlbumCreateView(CreateView):
    model = Album
    form_class = AlbumForm 
    template_name = 'albums/formulario.html' 
    success_url = reverse_lazy('lista_albumes')

# albums/views.py

from django.shortcuts import render, redirect 
from django.views.generic import ListView, CreateView, UpdateView, DeleteView 
from django.urls import reverse_lazy 
from .models import Album
from .forms import AlbumForm



# 3. UPDATE (Edición)
class AlbumUpdateView(UpdateView):
    model = Album
    form_class = AlbumForm 
    template_name = 'albums/formulario.html' 
    success_url = reverse_lazy('lista_albumes') 

# 4. DELETE (Eliminación)
class AlbumDeleteView(DeleteView):
    model = Album
    template_name = 'albums/confirmar_eliminar.html' 
    success_url = reverse_lazy('lista_albumes') 

