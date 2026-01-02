from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import SignUpForm # Import your form

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Automatically log the user in after signup
            return redirect('frontpage')
    else:
        form = SignUpForm()
    
    return render(request, 'signup.html', {'form': form})


def frontpage(request):
    return render(request, 'frontpage.html')


def logout_view(request):
    if request.method == 'POST' or request.method == 'GET':
        logout(request)
        return redirect('frontpage')
    return redirect('frontpage')