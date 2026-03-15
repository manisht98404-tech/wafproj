from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .forms import EventCreateForm
from .models import Event, Category


def event_list(request):
    events = Event.objects.filter(is_approved=True).select_related("category").order_by("start_datetime")
    return render(request, "event_list.html", {"events": events})


def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id, is_approved=True)
    return render(request, "event_detail.html", {"event": event})


def event_create(request):
    if request.method == "POST":
        form = EventCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your event is pending approval.")
            return redirect("event_list")
    else:
        form = EventCreateForm()

    return render(request, "event_create.html", {"form": form})


def category_list(request):
    categories = Category.objects.all().order_by("name")
    return render(request, "category_list.html", {"categories": categories})


def category_events(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    events = Event.objects.filter(category=category, is_approved=True).order_by("start_datetime")
    return render(request, "category_events.html", {"category": category, "events": events})