from alpha.infra.connectors.oidc_connector import (
    KeyCloakOIDCConnector,
    OIDCConnector,
)
from alpha.infra.connectors.sql_alchemy import SqlAlchemyDatabase
from alpha.infra.email.smtp_email_sender import SMTPEmailSender
from alpha.infra.models.filter_operators import And, FilterOperator, Or
from alpha.infra.models.json_patch import JsonPatch
from alpha.infra.models.message_recipients import MessageRecipients
from alpha.infra.models.order_by import Order, OrderBy
from alpha.infra.models.search_filter import Operator, SearchFilter

# Optional LDAP support - only import if ldap3 is available
try:
    from alpha.infra.connectors.ldap_connector import (
        LDAPConnector,  # noqa: F401
    )

    _LDAP_AVAILABLE = True
except ImportError:
    _LDAP_AVAILABLE = False  # type: ignore

__all__ = [
    "OIDCConnector",
    "KeyCloakOIDCConnector",
    "SqlAlchemyDatabase",
    "And",
    "Or",
    "FilterOperator",
    "JsonPatch",
    "OrderBy",
    "Order",
    "SearchFilter",
    "Operator",
    "MessageRecipients",
    "SMTPEmailSender",
]

# Conditionally add LDAP-related exports if available
if _LDAP_AVAILABLE:
    __all__.extend(
        [
            "LDAPConnector",
        ]
    )
