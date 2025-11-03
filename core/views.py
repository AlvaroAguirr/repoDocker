from django.shortcuts import render
from .models import Item

def index(request):
    items = Item.objects.all().order_by('-created')
    return render(request, 'core/index.html', {'items': items})
