from django.shortcuts import render

# Create your views here.

def home(request):
    # featured = Property.objects.filter(available=True, featured=True)[:6]
    # latest = Property.objects.filter(available=True)[:6]
    # return render(request, "properties/home.html", {"featured": featured, "latest": latest})
    return render(request, "home.html")

def home2(request):
    return render(request, "home2.html")


def home3(request):
    return render(request, "home3.html")
