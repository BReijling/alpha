from importlib.metadata import version
from typing import Any

from alpha.adapters.rest_api_unit_of_work import RestApiUnitOfWork
from alpha.adapters.sqla_unit_of_work import SqlAlchemyUnitOfWork
from alpha.domain.models.base_model import (
    BaseDomainModel,
    DomainModel,
    DomainModelContravariant,
    DomainModelCovariant,
)
from alpha.domain.models.group import Group, GroupWithObjects
from alpha.domain.models.life_cycle_base import LifeCycleBase
from alpha.domain.models.permission import Permission
from alpha.domain.models.role import Role
from alpha.domain.models.user import (
    User,
    UserWithGroupObjects,
    UserWithObjects,
)
from alpha.encoder import JSONEncoder
from alpha.factories.jwt_factory import JWTFactory
from alpha.factories.logging_handler_factory import LoggingHandlerFactory
from alpha.factories.model_class_factory import ModelClassFactory
from alpha.factories.password_factory import PasswordFactory
from alpha.infra.connectors.oidc_connector import (
    KeyCloakOIDCConnector,
    OIDCConnector,
)
from alpha.infra.connectors.sql_alchemy import SqlAlchemyDatabase
from alpha.infra.email.smtp_email_sender import SMTPEmailSender
from alpha.infra.models.filter_operators import And, FilterOperator, Or
from alpha.infra.models.json_patch import JsonPatch, PatchDict, PatchOp
from alpha.infra.models.message_recipients import MessageRecipients
from alpha.infra.models.order_by import Order, OrderBy
from alpha.infra.models.search_filter import Operator, SearchFilter
from alpha.interfaces.api_repository import ApiRepository
from alpha.interfaces.attrs_instance import AttrsInstance
from alpha.interfaces.dataclass_instance import DataclassInstance
from alpha.interfaces.email_sender import EmailSender
from alpha.interfaces.http_client import HTTPClient, HTTPResponse
from alpha.interfaces.openapi_model import OpenAPIModel
from alpha.interfaces.patchable import Patchable
from alpha.interfaces.providers import (
    IdentityProvider,
    PasswordAuthenticator,
    PasswordChanger,
    TokenIssuer,
    TokenValidator,
    UserDirectory,
)
from alpha.interfaces.pydantic_instance import PydanticInstance
from alpha.interfaces.sql_database import SqlDatabase
from alpha.interfaces.sql_mapper import SqlMapper
from alpha.interfaces.sql_repository import SqlRepository
from alpha.interfaces.token_factory import TokenFactory
from alpha.interfaces.unit_of_work import UnitOfWork
from alpha.interfaces.updatable import Updatable
from alpha.mixins.group_lifecycle import GroupLifecycleMixin
from alpha.mixins.jwt_provider import JWTProviderMixin
from alpha.mixins.models.from_dict import FromDictMixin
from alpha.mixins.models.patchable import PatchableMixin
from alpha.mixins.models.updatable import UpdatableMixin
from alpha.mixins.permission_lifecycle import PermissionLifecycleMixin
from alpha.mixins.user_lifecycle import UserLifecycleMixin
from alpha.providers.database_provider import DatabaseProvider
from alpha.providers.models.credentials import (
    PasswordCredentials,
    PasswordCredentialsUpdate,
)
from alpha.providers.models.identity import (
    AD_SEARCH_ATTRIBUTES,
    DEFAULT_AD_MAPPINGS,
    DEFAULT_LDAP_MAPPINGS,
    Identity,
)
from alpha.providers.models.token import Token
from alpha.providers.oidc_provider import (
    DEFAULT_KEYCLOAK_MAPPINGS,
    DEFAULT_OIDC_MAPPINGS,
    KeyCloakProvider,
    OIDCProvider,
)
from alpha.providers.static_provider import StaticConfigProvider
from alpha.repositories.models.repository_model import RepositoryModel
from alpha.repositories.refresh.cache_repository import (
    CacheRefreshRepository,
)
from alpha.repositories.refresh.database_repository import (
    DatabaseRefreshRepository,
)
from alpha.repositories.refresh.file_repository import (
    FileRefreshRepository,
)
from alpha.repositories.refresh.memory_repository import (
    MemoryRefreshRepository,
)
from alpha.repositories.rest_api_repository import RestApiRepository
from alpha.repositories.sql_alchemy_repository import SqlAlchemyRepository
from alpha.services.authentication_service import AuthenticationService
from alpha.services.user_lifecycle_management import UserLifecycleManagement
from alpha.utils.is_attrs import is_attrs
from alpha.utils.is_pydantic import is_pydantic
from alpha.utils.logging_configurator import (
    GunicornLogger,
    LoggingConfigurator,
)
from alpha.utils.logging_level_checker import logging_level_checker
from alpha.utils.request_headers import Headers
from alpha.utils.response_object import create_response_object
from alpha.utils.verify_identity import verify_identity
from alpha.utils.version_checker import minor_version_gte

# Optional LDAP support - only import if ldap3 is available
try:
    from alpha.infra.connectors.ldap_connector import (
        LDAPConnector,  # noqa: F401
    )
    from alpha.providers.ldap_provider import (
        ADProvider,  # noqa: F401
        LDAPProvider,  # noqa: F401
    )

    _LDAP_AVAILABLE = True
except ImportError:
    _LDAP_AVAILABLE = False  # type: ignore


__version__ = version("alpha-python")

__all__ = [
    "RestApiUnitOfWork",
    "SqlAlchemyUnitOfWork",
    "JWTFactory",
    "LoggingHandlerFactory",
    "ModelClassFactory",
    "PasswordFactory",
    "BaseDomainModel",
    "DomainModel",
    "DomainModelCovariant",
    "DomainModelContravariant",
    "LifeCycleBase",
    "User",
    "UserWithGroupObjects",
    "UserWithObjects",
    "Group",
    "GroupWithObjects",
    "Permission",
    "Role",
    "OIDCConnector",
    "KeyCloakOIDCConnector",
    "SqlAlchemyDatabase",
    "And",
    "Or",
    "FilterOperator",
    "JsonPatch",
    "PatchDict",
    "PatchOp",
    "OrderBy",
    "Order",
    "SearchFilter",
    "Operator",
    "AttrsInstance",
    "DataclassInstance",
    "PydanticInstance",
    "OpenAPIModel",
    "Updatable",
    "Patchable",
    "HTTPClient",
    "HTTPResponse",
    "ApiRepository",
    "SqlRepository",
    "SqlMapper",
    "SqlDatabase",
    "UnitOfWork",
    "IdentityProvider",
    "PasswordAuthenticator",
    "TokenValidator",
    "UserDirectory",
    "PasswordChanger",
    "TokenIssuer",
    "TokenFactory",
    "JWTProviderMixin",
    "UserLifecycleMixin",
    "GroupLifecycleMixin",
    "PermissionLifecycleMixin",
    "UpdatableMixin",
    "FromDictMixin",
    "PatchableMixin",
    "Identity",
    "DEFAULT_LDAP_MAPPINGS",
    "DEFAULT_AD_MAPPINGS",
    "AD_SEARCH_ATTRIBUTES",
    "PasswordCredentials",
    "PasswordCredentialsUpdate",
    "Token",
    "OIDCProvider",
    "KeyCloakProvider",
    "DEFAULT_OIDC_MAPPINGS",
    "DEFAULT_KEYCLOAK_MAPPINGS",
    "DatabaseProvider",
    "StaticConfigProvider",
    "RepositoryModel",
    "RestApiRepository",
    "SqlAlchemyRepository",
    "CacheRefreshRepository",
    "DatabaseRefreshRepository",
    "FileRefreshRepository",
    "MemoryRefreshRepository",
    "AuthenticationService",
    "UserLifecycleManagement",
    "is_attrs",
    "is_pydantic",
    "LoggingConfigurator",
    "GunicornLogger",
    "logging_level_checker",
    "Headers",
    "create_response_object",
    "verify_identity",
    "minor_version_gte",
    "JSONEncoder",
    "EmailSender",
    "SMTPEmailSender",
    "MessageRecipients",
]


# Conditionally add LDAP-related exports if available
if _LDAP_AVAILABLE:
    __all__.extend(
        [
            "LDAPConnector",
            "LDAPProvider",
            "ADProvider",
        ]
    )


def _ensure_ast_str_compat() -> None:
    """Provide ast.Str compatibility for Python 3.14+.

    Older Werkzeug versions (used by Flask 1.x) still instantiate ast.Str.
    Python 3.14 removed that alias, so we recreate it with ast.Constant.
    """
    if hasattr(ast, "Str"):
        return

    class _StrCompat(ast.Constant):
        def __new__(cls, s: str = "", **kwargs: Any):  # type: ignore # noqa: N804
            return ast.Constant(value=s, **kwargs)

    setattr(ast, "Str", _StrCompat)


try:
    import ast

    _ensure_ast_str_compat()
except ImportError:
    pass
