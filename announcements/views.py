from django.shortcuts import render, get_object_or_404,redirect
from .models import Announcement
from .forms import AnnouncementForm

def home(request):
    return render(request, "home.html")

def announcement_list(request):
    announcements = Announcement.objects.order_by('-created_at')
    return render(request, "announcements/list.html", {"announcements": announcements})

def announcement_detail(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    return render(request, "announcements/detail.html", {"announcement": announcement})

def announcement_create(request):
    if request.method == "POST":
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("announcement_list")
    else:
        form = AnnouncementForm()
    
    return render(request, "announcements/form.html", {"form": form})
