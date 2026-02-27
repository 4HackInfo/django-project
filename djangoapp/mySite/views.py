from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import RegisterForm, FeedbackForm
from .models import Feedback

# REGISTER


def public(request):
    return render(request, 'public.html')
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# LOGIN
def login_view(request):
    invalid = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            invalid = "Invalid username or password"

    return render(request, 'login.html', {'invalid': invalid})


# DASHBOARD
@login_required(login_url='login')
def dashboard(request):
    feedbacks = Feedback.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'feedbacks': feedbacks})


# FEEDBACK FORM
@login_required(login_url='login')
def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            return redirect('dashboard')
    else:
        form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})


# IDOR-PROTECTED VIEW
@login_required(login_url='login')
def view_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)

    # 🔒 IDOR PREVENTION
    if feedback.user != request.user:
        return HttpResponseForbidden("Access Denied")

    return render(request, 'feedback.html', {'feedback': feedback})

def logout_session(request):

    if request.user.is_authenticated:
        logout(request)
    return redirect('login')