from django.shortcuts import render


def home(request):
    context = {
        "name": "John Doe",
        "title": "Full Stack Developer",
        "bio": "I build scalable web apps with Django & React. Passionate about clean code.",
        "email": "john@example.com"
    }
    return render(request, "profile.html", context)

# Create your views here.
