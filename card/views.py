from django.shortcuts import render

# Home page
def home(request):
    return render(request, "base.html")   # view name is home, not base

# Profile page
def profile(request):
    context = {
        "name": "John Doe",
        "title": "Full Stack Developer",
        "email": "john@example.com"
    }
    return render(request, "profile.html", context)
