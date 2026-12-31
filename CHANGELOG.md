# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.9.0] - 2026-12-31

### Added

- A new `get_class_fields` utility function has been added to retrieve the list of patchable fields from a class instance.
- A `SMTPEmailSender` class has been added to provide functionality for sending emails via an SMTP server. This class supports sending both text and HTML emails, handling attachments, and managing recipients including To, Cc, and Bcc fields.
- A `MessageRecipients` class has been added to encapsulate the recipients of an email message, including To, Cc, Bcc, and Reply-To fields.

### Changed

- The `PatchableMixin` now contains a working `__patch_fields__` property that specifies which fields are allowed to be patched. The fields are determined by the `get_class_fields` utility function, which considers all non-private, non-lifecycle, and non-callable attributes of the instance.
- The `UpdatableMixin` now contains a working `__update_fields__` property that specifies which fields are allowed to be updated. The fields are determined by the `get_class_fields` utility function, which considers all non-private, non-lifecycle, and non-callable attributes of the instance.
- The `DatabaseProvider` now raises a `UserNotActiveException` when attempting to authenticate or retrieve a user who is not active.

## [0.8.5] - 2026-12-11

### Added

- Support for python 3.15 has been added.

### Fixed

- The `JsonPatch` model now correctly parses boolean values from string representations.

### Changed

- Updated `openapi-generator-cli` dependency to version 7.26.0
- Bump the minimum required version for `pyjwt` to `>=2.15.1` to patch CVE-2026-102268.
- Bump the minimum required version for `requests` to `>=2.34.2` to patch CVE-2026-25645.
- Bump the minimum required version for `cryptography` to `>=51.0.1` to patch CVE-2026-69247.
- Bump the minimum required version for `flask-cors` to `>=6.0.5` to patch CVE-2024-6221.

## [0.8.4] - 2026-11-26

### Fixed

- Removed a trailing backslash from the OpenAPI generator command in the code generation script.

## [0.8.3] - 2026-11-05

### Fixed

- Set replacement for file response types in OpenAPI specifications.

## [0.8.2] - 2026-10-29

### Added

- An additional implementation for the `IdentityProvider` interface has been added for the static user store. This `StaticConfigProvider` allows authentication and management of users based on a predefined set of static user data.

### Changed

- The `GenericTypeFactory` now correctly handles additional abstract base classes from the `collections.abc` module, mapping them to their concrete counterparts for type conversion.
- The Dockerfile template now generates a Dockerfile which builds the application image with the appropriate user and home directory setup. Therefore, the application runs with the correct non-root permissions.

## [0.8.1] - 2026-10-24

### Fixed

- The `UserLifecycleMixin` class now correctly handles the retrieval of group and permission objects by their name.
- The `GroupLifecycleMixin` class now correctly handles the retrieval of permission objects by their name.
- The `UserWithGroupObjects`, `UserWithObjects`, and `GroupWithObjects` classes now correctly create their associated objects from the provided data when using the `from_dict` class method.

## [0.8.0] - 2026-10-23

### Added

- Introduced the `PermissionLifecycleMixin` class to manage the lifecycle of `Permission` objects, including adding, retrieving, updating, and removing permissions.
- The `Group` and `User` models now have `add_permission` and `remove_permission` methods to manage their associated permissions.
- The `User` model now has `add_group` and `remove_group` methods to manage their associated groups.
- The `UserWithGroupObjects` and `UserWithObjects` classes have been introduced to provide enhanced representations of `User` objects with their associated groups and other related objects.
- The `GroupWithObjects` class has been introduced to provide an enhanced representation of `Group` objects with their associated objects.
- The `FromDictMixin` has been introduced to allow models to be instantiated from dictionaries.
- The `ToDictMixin` has been introduced to allow models to be converted to dictionaries.
- The `UpdatableMixin` has been introduced to allow models to be updated with new attribute values.
- The `PatchableMixin` has been introduced to allow models to be partially updated with new attribute values.
- `to_date` and `to_datetime` utility functions have been introduced to safely convert values to `date` and `datetime` objects, respectively.

### Changed

- The `BaseDomainModel` class has been updated to serve as a neutral base class for various types of models, without imposing dataclass behavior. The `to_dict` method has been moved to a separate mixin class, allowing it to be reused across different model types.
- The `Group`, `User` and `Permission` models now use the `UpdatableMixin`, `PatchableMixin`, and `FromDictMixin` to provide update, patch, and from-dict functionality for their attributes.
- Upgraded the `GroupLifecycleMixin` and `UserLifecycleMixin` to provide enhanced lifecycle management for `Group` and `User` objects, including adding, retrieving, updating, patching, and removing groups and users. This includes improved handling of associated permissions and group memberships for these models when applicable.
- The `DatabaseProvider` now updates the `laast_login` attribute of `User` objects whenever they successfully authenticate.
- The `UserLifecycleManagement` now includes the management of `Permission` objects.
- The `UserLifecycleManagement` now has been upgraded to provide enhanced lifecycle management for `User` objects, including handling associated permissions and group memberships.
- The `PasswordCredentialsUpdate` model has been introduced to handle updates to password credentials, including the new password.
- The `AuthenticationService` class now includes an `update_password` method that accepts a `PasswordCredentialsUpdate` instance to update a user's password.
- The `AuthenticationService` class now uses the `static_users` parameter instead of the deprecated `static_user` parameter. The `static_users` parameter accepts a list of static user instances, allowing multiple static users to be configured. The `static_user` parameter will be removed in a future release.
- The `User` model creation from dictionaries using the newly introduced `FromDictMixin`.
- The `Group` model creation from dictionaries has also been improved using the newly introduced `FromDictMixin`.
- The `JsonPatch` model now parses date and datetime values correctly, ensuring that patch operations involving these types are handled appropriately.

## [0.7.12] - 2026-10-14

### Fixed

- If an Identity has admin privileges, it will automatically have all permissions, regardless of the specific permissions assigned to it. Verification will be skipped for admin identities.

## [0.7.11] - 2026-10-11

### Fixed

- Removed the dataclass decorator from the BaseDomainModel class. It should be a neutral class so it can be used as a base for various types of models without imposing dataclass behavior. This was done to ensure compatibility with native, attrs, and pydantic data classes as well as other potential model types.

## [0.7.10] - 2026-10-10

### Fixed

- Corrected the handling of Swagger UI requests to properly identify requests to the `/ui` endpoint, ensuring that response headers are correctly applied. This fixed an issue where a white screen would appear when accessing the Swagger UI when using a non-root path for the API.

## [0.7.9] - 2026-09-28

### Changed

- The `display_name` and `email` attributes of an `Identity` model takes precedence over the attributes of the same name in a `User` model. Therefore, when `Identity.display_name` or `Identity.email` is set, it will override `User.display_name` or `User.email`. An `Identity` instance is derived from a provider, which is considered the source of truth for identity-related information.

## [0.7.8] - 2026-09-19

### Added

- Add support for additional CORS configuration. This allows for more fine-grained control over which origins, methods, and headers are allowed when making cross-origin requests to the API. This improves compatibility and security for cross-origin requests. CORS configuration can take place through the container configuration. With this enhancement it is now possible to use the correct response headers when handling credentials in cross-origin requests, which is required when connecting with the axios library when using the `withCredentials` option.

### Fixed

- When using the `x-alpha-request-factory` parameter in combination with a service method which used an attrs or pydantic data class in its signature, the request factory did not correctly process the request. The API model was not properly converted to the expected data class instance. This has been fixed to ensure proper handling of attrs and pydantic data classes when using the request factory. Additional integration tests have been added to verify the correct behavior of the request factory and response factory in combination with attrs and pydantic data classes.

## [0.7.7] - 2026-09-10

### Fixed

- The `Permission` model now allows the `name` attribute to be optional by setting it to `None` by default.

## [0.7.6] - 2026-09-10

### Added

- The `Permission` model has been added to represent permissions within the system. The model can be used to define and manage various permissions that can be assigned to users or groups.
- The `User` model now has methods to get a string representation of the user, including `__str__` and `__repr__` methods.
- The `Group` model now has methods to get a string representation of the group, including `__str__` and `__repr__` methods.

### Changed

- The `to_dict` method of the `User` model has been updated to provide better handling of the `permissions` and `groups` attributes.
- The `to_dict` method of the `Group` model has been updated to provide better handling of the `permissions` attribute.
- The `Identity` class has been updated to include better handling of the `groups` and `permissions` attributes.
- The `AuthenticationService` class has been updated to allow the use of a customized identity model. The `identity_model` parameter can now be specified to use a custom identity class instead of the default `Identity` class.

### Fixed

- The `requires-python` metadata in the project configuration has been fixed to correctly specify the minimum required Python version. An upper bound for the Python version has been removed because it restricts compatibility with newer Python versions and caused unnecessary dependency issues.

## [0.7.5] - 2026-07-27

### Added

- The `Identity` class now has a `flatten_single_value_claims` method which can be used to flatten single-value lists in the claims dictionary to their contained value. This allows for more flexibility in how the claims are represented in the Identity object, depending on the needs of the application.
- The `Identity.from_ldap_dict` method now has an additional `flatten_claims` parameter which can be used to control whether single-value lists in the claims dictionary should be flattened to their contained value. This allows for more flexibility in how the claims are represented in the Identity object, depending on the needs of the application.
- The `LDAPProvider`, `ADProvider`, `OIDCProvider`, and `KeyCloakProvider` classes now have an additional `flatten_claims` parameter which can be used to control whether single-value lists in the claims dictionary should be flattened to their contained value. This allows for more flexibility in how the claims are represented in the Identity object, depending on the needs of the application.

### Fixed

- The `__exit__` method of the `SqlAlchemyUnitOfWork` now correctly rolls back the transaction if an exception occurred during the unit of work. This ensures that any changes made to the database during the unit of work are not persisted if an error occurs, maintaining data integrity.

## [0.7.4] - 2026-07-23

### Added

- `ApiRepository` interface now includes a `request` method which allows for making custom HTTP requests to the API. This method takes parameters for the HTTP method, endpoint, request body, headers, cookies, and query parameters. This addition provides more flexibility in interacting with the API beyond the standard CRUD operations defined in the `ApiRepository` interface.
- `Headers` class now includes a `cookies` property which returns a dictionary of cookies extracted from the request headers. This allows for easier access to cookies in the API controller template.

### Fixed

- When using `x-alpha-service-additional-parameters` vendor extension of the `identity` parameter in combination with the `x-alpha-request-factory` parameter an error occurred because the Identity object is not of the OpenAPIModel type. This has been fixed by bypassing the object because it is already a valid object and does not need to be converted to a dataclass type. The Identity object is now passed as-is to the service method when using the `x-alpha-service-additional-parameters` vendor extension.
- The User type in the UserLifecycleMixin has been fixed to correctly reference the User domain model.
- The `permissions` and `groups` attributes of the User and Group domain model have been changed from `Sequence` to `list` types. Using Sequence caused issues when using a sqlalchemy ORM.

## [0.7.3] - 2026-07-21

### Changed

- Updated `openapi-generator-cli` dependency to version 7.24.0

## [0.7.2] - 2026-07-20

### Changed

- Updated `openapi-generator-cli` dependency to version 7.23.0

## [0.7.1] - 2026-06-11

### Added

- `HTTPResponse` protocol to represent HTTP responses in the API repository. This protocol defines common attributes (e.g., status code, headers, content) and methods (e.g., `json()`, `raise_for_status()`) to standardize response handling across HTTP clients.

### Changed

- Updated `RestApiRepository` and the `HTTPClient` protocol typing to use the new `HTTPResponse` abstraction for HTTP client return values, enabling more consistent response processing regardless of the underlying HTTP client implementation.

## [0.7.0] - 2026-06-06

### Added

- Implementations of a new `RefreshRepository` interface for handling refresh token operations in the AuthenticationService. This includes methods for creating, retrieving, and deleting refresh tokens. Implementations for file-based, in-memory, and database-based refresh token storage are provided.
- An interface called `HTTPClient` for the `client` and `session` parameters of the `RestApiRepository` class. This allows for more flexible handling of HTTP requests and responses in the API repository, and allows for customized HTTP clients.

### Changed

- The `AuthenticationService` class has been updated to use the new `RefreshRepository` interface for managing refresh tokens. This includes changes to the login, logout, and token refresh methods to utilize the refresh token storage and retrieval functionality provided by the `RefreshRepository` implementations. This change allows for more flexible management of refresh tokens in the authentication flow and a more modular design.
- Deprecated the `session` parameter of the `RestApiRepository` class in favor of the new `client` parameter. The `client` parameter is now the preferred way to handle HTTP requests and responses in the API repository, and allows for more flexible handling of HTTP interactions. The `session` parameter is still supported for backward compatibility, but it is recommended to switch to using the `client` parameter for new code and to update existing code to use the `client` parameter.

### Removed

- The `refresh_token_storage`, `refresh_token_repository_name`, `refresh_token_storage_file_path`, and `refresh_token_length` configuration options have been removed in favor of the new `RefreshRepository` implementations. This creates a break in backward compatibility. Following the semantic versioning guidelines, this change should be considered a major change, but since the library is still in development and has not yet reached a stable 1.0 release, this change is included in a minor release. This allows for more flexibility in making changes to the library during the development phase while still following semantic versioning principles.

## [0.6.3] - 2026-05-28

### Added

- Added support for Attrs and Pydantic models to the JSONEncoder class. This allows for easier serialization of Attrs and Pydantic models to JSON format.
- Added additional parameters to the `LDAPConnector` class to allow for more flexible configuration of LDAP connection and server parameters. This allows for better compatibility with different LDAP servers and use cases.

### Changed

- Updated typing of the `ResponseFactory.process` to allow for more flexible parameter types.
- The Accept header is now forwarded to the response-builder function with a `accept_header` parameter in the API controller template. This allows for better handling of different response formats based on the Accept header sent by the client. This behavior can be used for example to return a different response format than the default JSON format based on the Accept header sent by the client. It can be overruled by using the `x-content-type` vendor extension to specify a specific content type. Keep in mind that the default response builder function does not use the `accept_header` parameter, so you will need to implement your own custom response builder function if you want to use this feature. The custom response builder function can be specified in the OpenAPI spec using the `x-alpha-custom-response-builder` vendor extension and should be imported using the `x-alpha-import` vendor extension as introduced in version 0.6.1.
- All specified response types are now being forwarded with a `supported_accept_headers` parameter to the response-builder function, which can be used to specify a list of supported response formats for the endpoint.

### Fixed

- Applied a fix for the identity variable in the generated API controller code, which was not of the correct type. This caused issues when using the identity variable as a service parameter or when parsing it by the ResponseFactory, as it was not recognized as an Identity object. The fix ensures that the identity variable is of the correct type and can be used properly in several functions.

## [0.6.2] - 2026-05-08

### Changed

- FilterOperator class now supports recursive nesting of filter operators. This allows for more complex search queries by combining multiple filter operators together. For example, you can now create a filter operator that combines an AND operator with an OR operator to create a more complex search query.

### Fixed

- When using multiple security schemes in the OpenAPI spec, the generated API code added multiple `@inject` decorators to the controller functions, which caused issues when running the API. This has been fixed by only adding one `@inject` decorator to the controller functions, regardless of the number of security schemes defined in the OpenAPI spec.

## [0.6.1] - 2026-05-01

### Added

- Added a `custom_response_builder` function to the OpenAPI python-flask controller template which can be used to build a custom response object. This can be used for example to return a different response format than the default JSON format or to set custom headers in the response. The function can be specified in the OpenAPI spec using the `x-alpha-custom-response-builder` vendor extension and should be imported using the `x-alpha-import` vendor extension.

### Changed

- Use a default value of `["*"]` for the CORS origins if not configured in the container. This allows for easier development and testing of the generated API without having to configure CORS origins in the container.
- Using default response headers when not configured in the container. This ensures secure defaults for the response headers and allows for easier development and testing of the generated API without having to configure response headers in the container.

### Fixed

- When refreshing an authentication token using the refresh token, the Identity object was not merged with the user and group information from the database, which caused issues when using group-based permissions. This has been fixed by merging the Identity object with the user and group information from the database after refreshing the token. This was only an issue when the `refresh_identity_on_refresh` parameter of the AuthenticationService was set to True.
- When using the `x-alpha-custom-function` vendor extension in the OpenAPI spec, it whas not possible to use quotes in the value of the vendor extension because it was not properly escaped in the generated code. This has been fixed by properly escaping the value of the `x-alpha-custom-function` vendor extension in the generated code.

## [0.6.0] - 2026-04-28

### Added

- `to_dict` method to Group model for easier serialization of Group objects.
- `to_dict` method to User model for easier serialization of User objects.
- Compatibility for Sequence and Mapping types to the GenericTypeFactory class to allow for more flexible type handling in the factories.
- OpenAPI python-flask controller template:
    - Support for file uploads by using the `x-alpha-filelist` parameter in the requestBody of the OpenAPI spec.
    - Support for debug logging of the request parameters and body when the logging level is set to DEBUG.
    - Support for debug logging of the response body when the logging level is set to DEBUG and `x-alpha-debug-response` parameter is set to `true` in the OpenAPI spec.
    - Support for a custom function by using the `x-alpha-custom-function` parameter. Only when not using the `x-alpha-service-name` parameter.
    - Support for using `x-alpha-cookie-support` when not returning data (204 status code). In this case, the response object will be created with the `create_response_object` function which supports setting and deleting cookies in the response. This can be used for example for a logout endpoint which needs to delete the authentication cookies.
    - Extended exception handling to also catch 405, 501, 502, 503 and 504 status codes and return a proper response with the correct status code and error message.
- Additional unit and integration tests for the API templates and the generated code.
- Support for python 3.14 by patching an issue with the `ast` library. This allows the generated API code to be compatible with python 3.14.
- `JWTFactory` class now has a `lifetime_seconds` parameter which can be used to set the lifetime of the generated JWT tokens. This allows for better control over the token expiration and can be useful in different use cases (e.g. short-lived tokens for sensitive operations, long-lived tokens for less sensitive operations). The parameter takes precedence over the `lifetime_hours` parameter if both are provided.
- Documentation for all relevant classes and functions in the codebase.

### Changed

- controller template only adds inject decorator if there are actually dependencies to inject.
- Removed dependencies for the generated API library. The dependencies are managed separately by the alpha library by specifying the `flask` extra for the `python-flask` generator.
- `logout` method of the AuthenticationService class now also deletes the refresh token cookie if it exists.
- The tests run for each supported python version with tox instead of only one version. This allows for better testing of the compatibility of the library with different python versions.
- `JWTFactory` now defaults to a token lifetime of 900 seconds (15 minutes) instead of 12 hours. This is a more secure default value for the token lifetime, as it reduces the window of opportunity for an attacker to use a stolen token.

### Fixed

- OpenAPI python-flask model template created models which were unable to be instantiated without passing all parameters as arguments. This has been fixed by renaming the class variables to have a leading underscore.
- `update_user` & `update_group` methods in the UserLifecycleManagement service were not correctly updating the user and group objects in the database. The update logic has been fixed and now properly updates the user and group objects in the database.



## [0.5.1] - 2026-04-16

### Added

- Added the Headers class to handle HTTP request headers, including support for authorization tokens, refresh tokens, and API keys.
- Added support for extracting tokens from cookies in the Headers class in the API controller template.
- Added support for setting and deleting cookies in the API response handling when using the `x-alpha-cookie-support` vendor extension.
- Added support for defining additional service method parameters when using the `x-alpha-service-additional-parameters` vendor extension. This can be used to pass additional parameters to the service methods, such as the Identity object or authentication tokens.
- Added a UserLifecycleManagement service for managing user lifecycle operations such as creating, updating, and deleting users and groups. This service uses a SqlRepository for database interactions.
- Added a Role model to the domain models, which can be used to define roles for users.

### Fixed

- The `get_payload` method of the JWTFactory class did not have an option to disable validation of the token, which is necessary in some cases (e.g. when you want to extract the payload without validating the token). This has been fixed by adding a `validate` parameter to the method which is `False` by default.

## [0.5.0] - 2026-04-02

Implements a repository for REST API's, refresh-token based authentication flows (with cookie support), introduces group-based permission merging alongside new unit/integration tests and dependencies.

### Added

- Add an ApiRepository interface, a RestApiRepository implementation for domain model lifecycle management and a RestApiUnitOfWork for API session management.
- Add support for Cookies to the `create_response_object` function, which is used by the generated API code to set or delete cookies in the response.
- Add support for Cookies to the AuthenticationService class, so it can generate cookies after login or remove them on logout.
- Add support for Refresh tokens and cookies to the AuthenticationService class.
- Add option to AuthenticationService to authenticate with a statically configured user. This option can be used in development and testing environments.
- Add option to AuthenticationService to merge permissions from database Group objects with the Identity.
- Add refresh token creation/storage/refresh flow to AuthenticationService (file/memory/database backends) and group merging support.
- Add centralized HTTP response handling in RestApiRepository plus tests (including an httpx-backed client test).
- Introduce new domain/model utilities (Group, Token enhancements, generate_secret) and expand integration test fixtures.

### Changed

- Updated the response handling of the RestApiRepository for better error handling. A specific exception will now be raised for each 4xx or 5xx status code.

## [0.4.0] - 2026-02-23

### Added

- Added PasswordFactory class which can be used for password hashing. It contains methods for hashing and verification of a password. By default it uses the argon2.PasswordHasher class with a salt length of 16, but this can by overruled during initialization.
- Added DatabaseProvider class which is an implementation of IdentityProvider. This provider uses a database to store user information and credentials, and provides methods for authenticating users, retrieving user information, and changing passwords.

### Fixed

- Added FLASK_ENV=production to Dockerfile mustache template so the API runs in the proper mode.

### Changed

- Loosened up the version dependency of the dependency-injector library and excluded version 4.48.3 because of a PydanticImportError. https://github.com/ets-labs/python-dependency-injector/issues/942.

## [0.3.3] - 2026-01-28

### Added

- Added support for having a `pyproject.toml` file that only contains metadata in the `[tool.poetry]` section instead of a `[project]` section.

## [0.3.2] - 2026-01-27

### Fixed

- Fixed a bug that alpha cannot be imported when the ldap extra is not installed. The classes that depend on the ldap3 library will now not be imported in __init__.py modules when ldap3 is not installed.

### Changed

- When using the `alpha api gen` command the presents of the `openapi-generator-cli` package is checked first.

## [0.3.1] - 2026-01-20

### Fixed

- Fixed a bug in the `AuthenticationService` when the `merge_with_database_users` parameter is True. Identity object was not updated correctly by the User object from the database.

## [0.3.0] - 2026-01-19

### Added

- Adds OIDCConnector and KeyCloakOIDCConnector classes for OAuth2/OIDC protocol operations
- Implements OIDCProvider and KeyCloakProvider classes for identity management via OIDC

### Changed

- Refactors LDAP provider to add configurable connection parameters and improve error handling
- Updates TLS configuration in LDAP connector from deprecated PROTOCOL_TLSv1_2 to PROTOCOL_TLS_CLIENT

## [0.2.6] - 2026-01-16

### Fixed

- `controller` template for python-flask api generator contains trailing comma's for authorization variables which is incorrect syntax.

### Changed

- Improved logic for parsing ldap/AD groups by the Identify class

## [0.2.5] - 2026-01-15

### Added

- `ADProvider` class for AD identity providers. The class extends the `LDAPProvider` class and overrides the default parameter values.
- `AD_SEARCH_ATTRIBUTES` constant which are used by default by the ADProvider class.
- Imports of all classes and functions at root module level.

### Fixed

- Unable to merge attributes of a User object to an Identity object due to a wrong parameter name.

## [0.2.4] - 2026-01-13

### Fixed

- Previously, the base image in the `Dockerfile.mustache` template was hardcoded, which made it impossible to use a base image other than the default base image `python:3.13`. Now, it is possible to pass a different base image as a build argument

## [0.2.3] - 2026-01-12

### Fixed

- missing imports in `__main__.mustache` template.

## [0.2.2] - 2026-01-12

### Fixed

- When the api cli is being used from a folder which does not contain a `src` folder the guessed input options contain `None`. The `_guess_current_package_name` function now looks for a `pyproject.toml` file from which the package name is fetched. If the file is not present, it scans the subfolders for a python project. The current folder name is used as a fallback

## [0.2.1] - 2026-01-12

### Fixed

- Shell scripts for api code generation are not packaged.

## [0.2.0] - 2026-01-11

Minor release with added features. An identity provider for LDAP and a cli interface for generating and running API code by using mustache templates.

### Added

- Interfaces for identity providers
- JWTFactory
- JWTProvider mixin
- LDAPConnector
- LDAPProvider
- AuthenticationService
- ApiGenerateHandler
- ApiRunHandler

## [0.1.0] - 2026-01-10 [YANKED]

Initial release

### Added

- adapters
- domain.models
- factories
- factories.models
- infra.databases
- infra.models
- interfaces
- repositories
- repositories.models
- utils
- encoder.py
- exceptions.py
