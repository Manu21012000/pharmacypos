from django.views.generic import TemplateView

from users.mixins import RoleRequiredMixin


class PosScreenView(RoleRequiredMixin, TemplateView):
    template_name = "pos/pos.html"
    allowed_roles = ["Cashier", "Manager", "Admin"]
    redirect_url = "dashboard"
