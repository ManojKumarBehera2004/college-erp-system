from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import user_passes_test

def role_required(allowed_roles):
    """
    Decorator for views that checks whether a user has a particular role,
    raising PermissionDenied (403) if they do not.
    allowed_roles should be a list of strings, e.g., ['ADMIN', 'SUPER_ADMIN']
    """
    def check_role(user):
        if not user.is_authenticated:
            return False
        if user.role in allowed_roles or user.is_superuser:
            return True
        raise PermissionDenied
    return user_passes_test(check_role, login_url='login')