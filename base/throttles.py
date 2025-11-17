from rest_framework.throttling import AnonRateThrottle as BaseAnonRateThrottle, UserRateThrottle as BaseUserRateThrottle, ScopedRateThrottle


class AnonRateThrottle(BaseAnonRateThrottle):
    scope = 'anon'

class UserRateThrottle(BaseUserRateThrottle):
    scope = 'user'

class CreateNoteScopedThrottle(ScopedRateThrottle):
    scope = 'create_note'
