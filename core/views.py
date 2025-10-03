from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Announcement   


def hello(request):
    return HttpResponse('HELLO EVSU!!')

def home(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'home.html', {
        'title': 'Home',
        'announcements': announcements
    })


def about_view(request):
    return render(request, 'about.html')

def announcement_list(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'announcements/list.html', {'announcements': announcements})

def announcement_detail(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    return render(request, 'announcements/detail.html', {'announcement': announcement})
