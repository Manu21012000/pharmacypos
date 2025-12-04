from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy, reverse
from django.views.generic import TemplateView

from .mixins import RoleRequiredMixin


class UserLoginView(LoginView):
    template_name = "auth/login.html"

    def get_success_url(self):
        user = self.request.user
        if user.groups.filter(name="Cashier").exists():
            return reverse("pos-screen")
        return super().get_success_url()


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("login")


class DashboardView(RoleRequiredMixin, TemplateView):
    template_name = "dashboard.html"
    allowed_roles = ["Admin", "Manager"]
    redirect_url = "pos-screen"
