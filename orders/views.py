from django.shortcuts import render

# Create your views here.
def about(request):
    return render(request, 'about.html')
def home(request):
    return render(request, 'home.html')
def payment(request):
    return render(request, 'payments.html')
def signup(request):
    return render(request, 'signup.html')
