from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.urls import reverse


class RoleRequiredMixin(LoginRequiredMixin):
    """
    Mixin to limit views to specific Django groups (roles).
    Superusers are always allowed.
    """

    allowed_roles: list[str] | None = None
    redirect_url: str | None = None

    def has_role(self) -> bool:
        if not self.allowed_roles:
            return True
        user = self.request.user
        if user.is_superuser:
            return True
        return user.groups.filter(name__in=self.allowed_roles).exists()

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            if self.redirect_url:
                return redirect(reverse(self.redirect_url))
            raise PermissionDenied("You do not have access to this section.")
        return super().handle_no_permission()

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not self.has_role():
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)

