# Authentication and Authorization

RustPress Web provides middleware tools for implementing authentication and authorization mechanisms in applications.

Authentication verifies a user's identity. Authorization determines which resources that user is allowed to access.

The framework provides two main components:

- `AuthMiddleware`: verifies authentication.
- `RoleMiddleware`: controls access based on user roles.

## 1. Authentication

`AuthMiddleware` allows you to define a function responsible for checking whether a request belongs to an authenticated user.

The verification function receives a reference to the `Request` object and returns:

- `Ok(true)`: the user is authenticated.
- `Ok(false)`: the user is not authenticated.
- `Err(error)`: an error occurred during verification.

### Creating an Authentication Middleware

```rust
use rustpress_web::{
    App,
    AuthMiddleware,
    HandlerError,
};

let mut app = App::new();

let auth = AuthMiddleware::new(|request| {
    let Some(session) = request.session() else {
        return Ok(false);
    };

    let session = session
        .lock()
        .map_err(|_| {
            HandlerError::new("Unable to access the session.")
        })?;

    Ok(session
        .get::<u64>("user_id")
        .is_some_and(|id| id > 0))
});

app.use_middleware_advanced(move |request| {
    auth.handle(request)
});
```

In this example, authentication is verified using the user identifier stored in the session.

The verification function can be adapted to the authentication system used by the application, including databases or external services.

### Customizing the Authentication Response

By default, an unauthenticated request receives an HTTP `401 Unauthorized` response.

You can customize this response:

```rust
use rustpress_web::Response;

let auth = AuthMiddleware::new(|request| {
    // Implement the authentication check.
    Ok(false)
})
.unauthorized_response(|| {
    Response::redirect("/login")
});
```

In this example, unauthenticated users are redirected to `/login`.

## 2. Role-Based Access Control (RBAC)

`RoleMiddleware` allows you to restrict access to specific resources according to the user's role.

For example, an application can define the following roles:

- `admin`: administrator.
- `editor`: editor.
- `user`: regular user.

The middleware uses session data to identify the user and verify their role.

### Requiring a Specific Role

```rust
use rustpress_web::{
    App,
    RoleMiddleware,
};

let mut app = App::new();

let admin = RoleMiddleware::new("admin");

app.use_middleware_advanced(move |request| {
    admin.handle(request)
});
```

In this example, only authenticated users with the `admin` role can continue execution.

For the verification to work, the session must contain:

- `user_id`: the user's numeric identifier (`u64`), greater than zero.
- `role`: the user's role, stored as a `String`.

### Allowing Multiple Roles

You can also allow access to users with different roles through `RoleMiddleware::any_of()`.

```rust
let access = RoleMiddleware::any_of([
    "admin",
    "editor",
]);

app.use_middleware_advanced(move |request| {
    access.handle(request)
});
```

In this example, users with either the `admin` or `editor` role can access the protected resources.

### Customizing Authorization Responses

`RoleMiddleware` distinguishes between two situations:

| Situation | HTTP Response |
|---|---|
| Unauthenticated user or session without a valid `user_id` | `401 Unauthorized` |
| Authenticated user without an allowed role | `403 Forbidden` |

You can customize these responses:

```rust
let admin = RoleMiddleware::new("admin")
    .unauthorized_response(|| {
        Response::redirect("/login")
    })
    .forbidden_response(|| {
        Response::error(
            403,
            "You do not have permission to access this page.",
        )
    });
```

## 3. Advanced Middleware

RustPress Web provides `MiddlewareResult` to control the behavior of middleware.

This enum has three variants:

| Variant | Behavior |
|---|---|
| `Next` | Continues execution through the middleware chain. |
| `Respond(Response)` | Stops execution and returns an HTTP response. |
| `Error(HandlerError)` | Forwards the error to the central error-handling mechanism. |

The `AuthMiddleware` and `RoleMiddleware` components use this mechanism.

You can also create your own advanced middleware:

```rust
use rustpress_web::{
    MiddlewareResult,
    Request,
    Response,
};

fn custom_auth(request: &Request) -> MiddlewareResult {
    if request.header("Authorization").is_some() {
        MiddlewareResult::Next
    } else {
        MiddlewareResult::Respond(
            Response::error(401, "Authentication required.")
        )
    }
}
```

Register it in the application:

```rust
app.use_middleware_advanced(custom_auth);
```

This example only checks whether the `Authorization` header is present. A real application must properly validate the credentials or token received.

## 4. Session Integration

Authentication and authorization can use the RustPress Web session system.

To enable session management:

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

app.use_sessions(SessionConfig::default())?;
```

After authenticating a user, the application can store the necessary data in the session.

`RoleMiddleware` expects to find the `user_id` and `role` fields, as described earlier.

The `Request` object also provides `regenerate_session()`, which allows you to regenerate the session identifier while preserving existing data. This operation is particularly useful after a successful authentication.

For more information about session configuration, storage, and lifecycle, see the [Sessions](sessions.md) chapter.

## 5. CSRF Protection

RustPress Web also provides `CsrfMiddleware` to protect applications against Cross-Site Request Forgery (CSRF) attacks.

This middleware uses sessions to store and validate CSRF tokens.

The implementation and use of these tokens are covered in the [CSRF Protection](csrf.md) chapter.

## 6. Security Best Practices

When implementing authentication and authorization, consider the following recommendations:

- Never trust data sent by the client alone.
- Validate credentials on the server.
- Use sessions to maintain authentication state.
- Regenerate the session identifier after successful authentication.
- Check permissions before performing protected operations.
- Use `RoleMiddleware` to restrict resources by role.
- Protect appropriate forms and requests against CSRF.
- Do not expose internal information or sensitive details in error responses.
- Use HTTPS in production environments.

## Conclusion

RustPress Web provides reusable components for implementing authentication and authorization through middleware.

With `AuthMiddleware`, `RoleMiddleware`, and `MiddlewareResult`, you can protect routes, control permissions, and integrate security mechanisms with your application's session system.