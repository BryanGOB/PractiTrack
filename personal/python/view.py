from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from .forms import CustomLoginForm

class CustomLoginView(LoginView):
    template_name = 'login.html'
    authentication_form = CustomLoginForm
    redirect_authenticated_user = True  # Redirige si el usuario ya inició sesión
    
    def get_success_url(self):
        return reverse_lazy('dashboard')  # Redirige al dashboard tras autenticarse
    
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    # La lógica original de tu vista de dashboard
    ...    