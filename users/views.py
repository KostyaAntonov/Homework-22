from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings
from .forms import UserRegisterForm, UserLoginForm


class UserRegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        self.object = user
        # Отправка приветственного письма
        send_mail(
            subject='Добро пожаловать в Skystore!',
            message=f'Здравствуйте, {user.username}!\n\nСпасибо за регистрацию в нашем магазине.',
            from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings,
                                                              'DEFAULT_FROM_EMAIL') else 'noreply@skystore.ru',
            recipient_list=[user.email],
            fail_silently=False,
        )
        return redirect(self.get_success_url())


class UserLoginView(LoginView):
    form_class = UserLoginForm
    template_name = 'users/login.html'


def user_logout(request):
    logout(request)
    return redirect('catalog:home')
