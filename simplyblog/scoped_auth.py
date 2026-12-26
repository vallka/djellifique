from rest_framework.authentication import TokenAuthentication
from rest_framework.exceptions import AuthenticationFailed

# API users whose token is visible on pages without a login: each may only call the listed paths
SCOPED_USERS = {
    'api-picking-status': ('/api/v1/prestashop/order/updatestatus/',),
}


class ScopedTokenAuthentication(TokenAuthentication):
    def authenticate(self, request):
        result = super().authenticate(request)
        if result:
            allowed = SCOPED_USERS.get(result[0].get_username())
            if allowed is not None and request.path not in allowed:
                raise AuthenticationFailed('Token not allowed here')
        return result
