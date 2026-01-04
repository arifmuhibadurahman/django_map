from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Place
import json

def map_view(request):
    # Mengambil semua data dari database postgresql
    places = Place.objects.all()
    
    # Mapping data untuk dikirim ke Leaflet (JavaScript)
    places_list = [
        {
            "name": p.name,
            "latitude": p.latitude,
            "longitude": p.longitude
        } for p in places
    ]
    
    context = {
        'places_json': json.dumps(places_list)
    }
    return render(request, 'index.html', context)