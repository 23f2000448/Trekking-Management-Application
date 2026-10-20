from functools import wraps

from flask import g, jsonify
from flask_jwt_extended import (
    get_jwt,
    get_jwt_identity,
    verify_jwt_in_request,
)


def role_required(role, *, store_identity=False): #argument after * must be passed using its parameter name.

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()

            if get_jwt().get("role") != role:
                return jsonify({
                    "error": f"{role.capitalize()} access required."
                }), 403

            if store_identity:
                g.current_user_id = get_jwt_identity()

            return fn(*args, **kwargs)

        return wrapper

    return decorator


admin_required = role_required("admin")
staff_required = role_required("staff", store_identity=True)
trekker_required = role_required("trekker", store_identity=True)


"""

Architectural note: Authentication vs business logic

Why keep business operations out of this decorator?

This module is responsible for authentication concerns,
such as verifying the JWT and making the authenticated identity available to protected routes.

I considered loading the full Staff model here so every protected route could access the staff profile automatically.
That would be convenient,
but it would also mix the authentication layer to a specific business model and could cause database queries on endpoints that only need the authenticated identity.

Alternatives considered:

Load Staff in the decorator:

Convenient, but mixing authentication infrastructure to the Staff model and may load data unnecessarily.

Load Staff in every route:

Simple and explicit initially, but can duplicate queries, error handling, and business rules across endpoints.

Load Staff through a service:

Provides a reusable place for staff-related operations and business rules.
Routes remain focused on HTTP concerns, while decorators remain focused on authentication.

Decision: Keep authentication and business operations separate.
The decorator provides the authenticated identity; routes call the appropriate service when they need staff data or staff-related business logic.

Trade-off: The service layer introduces an extra abstraction and function call,
so it should be used where it provides a meaningful boundary, reuse, or testability rather than merely wrapping every database query.

Revisit this decision if the application becomes small enough that the extra abstraction no longer provides a clear benefit,
or if a deliberately shared authenticated-user context becomes necessary.

"""