# CSRF Protection

RustPress Web includes middleware to protect applications against **Cross-Site Request Forgery (CSRF)** attacks.

A CSRF attack occurs when an authenticated user is tricked into performing an unwanted action in an application where they already have an active session.

`CsrfMiddleware` protects operations that modify data by validating a token associated with the user's session.

## 1. Configuration

CSRF protection depends on the session system. Therefore, enable sessions in your application first.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    session::SessionConfig,
};

let mut app = App::new();

// Enable sessions.
app.use_sessions(SessionConfig::default())?;

// Create the CSRF middleware.
let csrf = CsrfMiddleware::new();

// Register the protection globally.
app.use_middleware_advanced(move |request| {
    csrf.handle(request)
});
```

The middleware can be registered globally in the application or within a route group.

## 2. How It Works

`CsrfMiddleware` distinguishes between safe HTTP methods and methods that require validation.

### Safe Methods

The following methods do not require a token to be submitted:

- `GET`
- `HEAD`
- `OPTIONS`
- `TRACE`

When a session exists, the middleware automatically generates a CSRF token if one is not already associated with the session.

### Methods That Require Validation

All other methods, including `POST`, `PUT`, `PATCH`, and `DELETE`, require a valid token.

The middleware looks for the token in the following order:

1. The `X-CSRF-Token` HTTP header.
2. The `_csrf` form field, if the header is not present.

If the session does not exist, the token is missing, or the token is invalid, the middleware returns an HTTP `403 Forbidden` response.

Token comparison is performed in constant time to reduce the possibility of attacks based on measuring comparison timing.

## 3. Getting the CSRF Token

The `CsrfMiddleware` class provides the `token()` method to retrieve the token associated with the current session.

```rust
use rustpress_web::{
    CsrfMiddleware,
    HandlerError,
    Request,
    Response,
};

fn show_form(request: &Request) -> Result<Response, HandlerError> {
    let csrf = CsrfMiddleware::new();

    let token = csrf
        .token(request)?
        .ok_or_else(|| {
            HandlerError::with_status(
                500,
                "Unable to retrieve the CSRF token."
            )
        })?;

    let html = format!(
        r#"
        <form method="POST" action="/profile">
            <input
                type="hidden"
                name="_csrf"
                value="{token}"
            >

            <button type="submit">
                Save changes
            </button>
        </form>
        "#
    );

    Ok(Response::html(html))
}
```

The `token()` method returns `Result<Option<String>, HandlerError>`:

- `Some(token)` when a token is associated with the session.
- `None` when there is no session or associated token.
- `Err(error)` when an error occurs while accessing the session.

**Note:** the `token()` method only retrieves an existing token. It does not generate one. For the token to be generated automatically, the middleware must first process a safe request, such as `GET`, with an active session.

In this example, the form includes the token in a hidden field named `_csrf`.

## 4. Sending the Token Through a Form

HTML forms should include the CSRF token in every operation that modifies data.

```html
<form method="POST" action="/profile">
    <input
        type="hidden"
        name="_csrf"
        value="CSRF_TOKEN"
    >

    <input
        type="text"
        name="username"
        placeholder="Username"
    >

    <button type="submit">
        Save
    </button>
</form>
```

Replace `CSRF_TOKEN` with the token obtained through `CsrfMiddleware::token()`.

The middleware automatically looks for the `_csrf` field in the form.

## 5. Sending the Token Through an HTTP Header

When using JavaScript to make HTTP requests, you can send the token through the `X-CSRF-Token` header.

```javascript
fetch("/profile", {
    method: "POST",
    headers: {
        "Content-Type": "application/json",
        "X-CSRF-Token": csrfToken
    },
    body: JSON.stringify({
        username: "new_user"
    })
});
```

The value of `csrfToken` must match the token associated with the user's session.

## 6. Customizing the Error Response

By default, when a token is missing or invalid, the middleware returns an HTTP `403 Forbidden` response.

You can customize this response using `forbidden_response()`.

```rust
use rustpress_web::{CsrfMiddleware, Response};

let csrf = CsrfMiddleware::new()
    .forbidden_response(|| {
        Response::error(
            403,
            "Security validation failed."
        )
    });
```

The provided function is executed whenever the middleware needs to return a forbidden response.

## 7. Registering Middleware in a Route Group

You can also limit CSRF protection to a specific route group.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    session::SessionConfig,
};

let mut app = App::new();

// Enable sessions before using the CSRF middleware.
app.use_sessions(SessionConfig::default())?;

app.group("/admin", |group| {
    let csrf = CsrfMiddleware::new();

    group.use_middleware_advanced(move |request| {
        csrf.handle(request)
    });

    Ok(())
})?;
```

In this example, CSRF protection is applied to the routes within the `/admin` group.

Sessions must be enabled in the application before using this middleware.

## 8. Best Practices

To use CSRF protection correctly:

- Enable sessions before registering the CSRF middleware.
- Protect all operations that modify data.
- Include the token in every form that submits unsafe requests.
- Send the token through `X-CSRF-Token` in JavaScript requests.
- Never place CSRF tokens in URLs.
- Do not share tokens between users or sessions.
- Keep session cookies properly configured, including `HttpOnly`, `Secure`, and `SameSite`, according to the deployment environment.

CSRF protection should be part of a broader security strategy, together with authentication, authorization, and proper session configuration.

## Summary

`CsrfMiddleware` provides the following features:

| Feature | Description |
|---|---|
| `CsrfMiddleware::new()` | Creates the CSRF middleware. |
| `token(request)` | Retrieves the token associated with the session. |
| `handle(request)` | Validates HTTP requests. |
| `forbidden_response()` | Customizes the HTTP 403 response. |

With this middleware, RustPress Web makes it easier to protect applications against unauthorized requests that attempt to use authenticated sessions.