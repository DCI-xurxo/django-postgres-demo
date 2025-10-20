from django.http import HttpResponse
from .models import Note

def home(request):
    count = Note.objects.count()
    return HttpResponse(f"Hello from Django + Postgres. Note count: {count}")
