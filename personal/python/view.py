from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .forms import CustomLoginForm

class CustomLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = CustomLoginForm
    redirect_authenticated_user = True  
    
    def get_success_url(self):
        return reverse_lazy('dashboard')

@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')
