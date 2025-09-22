from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CustomUserCreationForm
from django.contrib import messages

# Create your views here.

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

    def form_valid(self, form):
            user = form.save()  
            messages.success(self.request, f"tabriklayman {user.username}, saytdan muvoffaqiyatli ro'yxatdan o'tdingiz")
            return super().form_valid(form)