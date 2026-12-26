"""Все эндпоинты API в одном месте."""


class AuthEndpoints:
    # ==== AUTH ====
    AUTH_USER = "/auth/auth-user/"
    CONFIRM_ACCESS = "/auth/confirm-access"
    REFRESH_TOKEN = "/auth/refresh-token"
    LOGOUT = "/auth/logout"

    # ==== IDENTITIES (internal) ====
    INTERNAL_IDENTITIES = "/auth/internal/identities"
    INTERNAL_IDENTITY = "/auth/internal/identities/{user_uuid}"

    # ==== ROLES ====
    ROLES = "/v1/roles"
    ROLES_LIST = "/auth/roles"
    ROLE_BY_UUID = "/auth/roles/{role_uuid}"
    ROLE_HARD_DELETE = "/auth/roles/{role_uuid}/hard"
    INTERNAL_ROLE = "/auth/internal/roles/{role_uuid}"

    # ==== PERMS ====
    PERMS = "/v1/perms"
    PERM_BY_UUID = "/v1/perms/{perm_uuid}"
    PERM_HARD_DELETE = "/v1/perms/{perm_uuid}/hard"
    PERMS_BULK = "/v1/perms-bulk"

    # ==== SERVICES ====
    SERVICES = "/auth/services"
    SERVICE_BY_UUID = "/auth/services/{service_uuid}"
    SERVICE_HARD_DELETE = "/auth/services/{service_uuid}/hard"