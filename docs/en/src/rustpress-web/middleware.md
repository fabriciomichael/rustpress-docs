

# Middleware

Middleware allows you to execute logic before a handler. It is useful for logging HTTP requests, checking authentication, controlling permissions, validating CSRF tokens, and applying other rules shared across routes.

RustPress Web provides two ways to register middleware:

- **Simple middleware:** returns `None` to continue or `Some(Response)` to stop execution.
- **Advanced middleware:** uses `MiddlewareResult` to continue, return a response, or forward an error.

## 1. Simple Middleware

Use `App::use_middleware` to register global middleware.

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();

app.use_middleware(|request: &Request| {
    println!("{} {}", request.method(), request.path());

    None
});
```

The middleware receives a reference to the HTTP request (`&Request`).

The return value determines what happens:

| Return value | Behavior |
|---|---|
| `None` | Continues execution. |
| `Some(response)` | Returns the response and stops processing. |

### Blocking a request

```rust
app.use_middleware(|request: &Request| {
    if request.path() == "/blocked" {
        return Some(Response::error(
            403,
            "Access denied.",
        ));
    }

    None
});
```

In this example, requests to `/blocked` receive an HTTP 403 response.

## 2. Advanced Middleware

For greater control over execution, use `App::use_middleware_advanced`.

This method accepts a function that returns `MiddlewareResult`.

The enum provides three variants:

| Variant | Description |
|---|---|
| `MiddlewareResult::Next` | Continues the middleware chain. |
| `MiddlewareResult::Respond(response)` | Immediately returns a response. |
| `MiddlewareResult::Error(error)` | Forwards an error to centralized error handling. |

### Example

```rust
use rustpress_web::{
    App,
    MiddlewareResult,
    Request,
    Response,
};

let mut app = App::new();

app.use_middleware_advanced(|request: &Request| {
    println!(
        "[RustPress] {} {}",
        request.method(),
        request.path()
    );

    MiddlewareResult::Next
});
```

### Returning a response

```rust
app.use_middleware_advanced(|request: &Request| {
    if request.path() == "/private" {
        return MiddlewareResult::Respond(
            Response::error(403, "Access forbidden.")
        );
    }

    MiddlewareResult::Next
});
```

### Forwarding an error

```rust
use rustpress_web::{
    App,
    HandlerError,
    MiddlewareResult,
    Request,
};

let mut app = App::new();

app.use_middleware_advanced(|_request: &Request| {
    MiddlewareResult::Error(
        HandlerError::new("An error occurred during processing.")
    )
});
```

Forwarded errors are handled by the RustPress Web error-handling mechanism. You can configure a global handler using `App::set_error_handler`.

See the [Handlers and Responses](handlers-responses.md) chapter for more information.

## 3. Global Middleware

Global middleware is registered directly on the `App` instance and applies to requests processed by the application.

```rust
let mut app = App::new();

app.use_middleware(|request: &Request| {
    println!("Request received: {}", request.path());

    None
});
```

You can register multiple global middleware functions. They are executed in the order in which they were added.

## 4. Middleware in Route Groups

You can also apply middleware only to the routes within a group by using `RouteGroup`.

```rust
let mut app = App::new();

app.group("/admin", |group| {
    group.use_middleware(|request: &Request| {
        println!("Administration area: {}", request.path());

        None
    });

    group.get("/", |_request, response| {
        Ok(response.html("<h1>Administration</h1>"))
    })?;

    group.get("/users", |_request, response| {
        Ok(response.html("<h1>Users</h1>"))
    })?;

    Ok(())
})?;
```

In this example, the middleware applies to the routes registered in the `/admin` group.

### Advanced Middleware in Groups

You can also use `use_middleware_advanced`:

```rust
app.group("/api", |group| {
    group.use_middleware_advanced(|_request: &Request| {
        MiddlewareResult::Next
    });

    group.get("/status", |_request, response| {
        Ok(response.json(
            r#"{"status":"ok"}"#
        ))
    })?;

    Ok(())
})?;
```

### Nested Groups

Groups can contain other groups. Middleware from outer groups executes before middleware from inner groups.

```rust
app.group("/admin", |admin| {
    admin.use_middleware(|_request| {
        println!("Administration middleware");

        None
    });

    admin.group("/users", |users| {
        users.use_middleware(|_request| {
            println!("User middleware");

            None
        });

        users.get("/", |_request, response| {
            Ok(response.send("User list"))
        })?;

        Ok(())
    })?;

    Ok(())
})?;
```

### Execution Order

In general, execution follows this order:

1. Global middleware.
2. Outer group middleware.
3. Inner group middleware.
4. Route handler.

Middleware that returns a response or an error interrupts the normal execution chain.

## 5. Authentication Middleware

RustPress Web provides `AuthMiddleware` to check whether a request belongs to an authenticated user.

The middleware receives a verification function:

```rust
use rustpress_web::{
    App,
    AuthMiddleware,
    MiddlewareResult,
    Request,
    Response,
};

let mut app = App::new();

let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
});
```

The function returns:

- `Ok(true)` when the user is authenticated.
- `Ok(false)` when the user is not authenticated.
- `Err(error)` when an error occurs during verification.

To integrate the result into the middleware chain, use `handle`:

```rust
let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
});

app.use_middleware_advanced(move |request: &Request| {
    auth.handle(request)
});
```

By default, an unauthenticated user receives an HTTP 401 response.

### Customizing the Response

You can customize the response returned when authentication fails:

```rust
let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
})
.unauthorized_response(|| {
    Response::redirect("/login")
});

app.use_middleware_advanced(move |request: &Request| {
    auth.handle(request)
});
```

In this case, unauthenticated users are redirected to `/login`.

> **Note:** `AuthMiddleware` does not implement a login system by itself. The function provided to `AuthMiddleware::new` defines how the application verifies the user's identity.

## 6. Role-Based Access Control Middleware (RBAC)

`RoleMiddleware` allows you to restrict access based on user roles.

This middleware uses session data and expects to find:

- `user_id`: a user identifier of type `u64`, greater than zero.
- `role`: the user's role, stored as a `String`.

### Allowing a Single Role

```rust
use rustpress_web::{
    App,
    MiddlewareResult,
    Request,
    RoleMiddleware,
};

let mut app = App::new();

let admin = RoleMiddleware::new("admin");

app.use_middleware_advanced(move |request: &Request| {
    admin.handle(request)
});
```

### Allowing Multiple Roles

Use `RoleMiddleware::any_of` to allow any of the specified roles:

```rust
let access = RoleMiddleware::any_of([
    "admin",
    "teacher",
]);

app.use_middleware_advanced(move |request: &Request| {
    access.handle(request)
});
```

### Authorization Responses

The default behavior is:

| Situation | HTTP response |
|---|---:|
| Missing session or unidentified user | 401 Unauthorized |
| User without a role or with a disallowed role | 403 Forbidden |
| Allowed role | Continues execution |

You can customize the responses using:

- `unauthorized_response(...)`
- `forbidden_response(...)`

For example:

```rust
let admin = RoleMiddleware::new("admin")
    .unauthorized_response(|| {
        Response::redirect("/login")
    })
    .forbidden_response(|| {
        Response::error(403, "Administrators only.")
    });
```

**Important:** `RoleMiddleware` checks session data, but it does not create users, sessions, or roles. The application is responsible for storing this data correctly.

## 7. CSRF Protection

RustPress Web provides `CsrfMiddleware` to protect requests against Cross-Site Request Forgery (CSRF) attacks.

The middleware uses the session to store a CSRF token.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    Request,
};

let mut app = App::new();

let csrf = CsrfMiddleware::new();

app.use_middleware_advanced(move |request: &Request| {
    csrf.handle(request)
});
```

The application must have sessions enabled to use this protection:

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

app.use_sessions(SessionConfig::default())?;
```

The application should handle any error returned when configuring sessions.

### How It Works

The middleware distinguishes between safe HTTP methods and other methods.

| Methods | Behavior |
|---|---|
| GET, HEAD, OPTIONS, TRACE | Do not require token validation. |
| POST, PUT, PATCH, DELETE, and other methods | Require a valid CSRF token. |

When a safe request is received and a session exists, the middleware generates a token if one does not already exist.

For requests that require validation, it looks for the token in the following order:

1. HTTP header `X-CSRF-Token`.
2. Form field `_csrf`, if the header is not present.

The token is compared with the value stored in the session. If it is missing or invalid, the middleware returns HTTP 403.

### Retrieving the Token

Use `CsrfMiddleware::token` to retrieve the token associated with a request:

```rust
let csrf = CsrfMiddleware::new();

let token = csrf.token(&request)?;
```

The method returns `Result<Option<String>, HandlerError>`:

- `Some(token)` when a token exists in the session.
- `None` when there is no session or token.
- An error when a failure occurs while accessing the session.

**Important:** `token()` only retrieves an existing token. The CSRF middleware must first process a safe request with an active session to generate the token when necessary.

The application can make this token available to an HTML form or client-side code.

### Sending the Token in a Header

For requests sent using JavaScript, use the `X-CSRF-Token` header:

```javascript
fetch("/profile", {
    method: "POST",
    headers: {
        "Content-Type": "application/json",
        "X-CSRF-Token": csrfToken
    },
    body: JSON.stringify({
        nome: "Maria"
    })
});
```

`csrfToken` represents the token retrieved from the session and made available to the client by the application.

### Sending the Token in a Form

For HTML forms, use the `_csrf` field:

```html
<form action="/profile" method="POST">
    <input
        type="hidden"
        name="_csrf"
        value="{{ csrf_token }}"
    >

    <button type="submit">Save</button>
</form>
```

In this example, `csrf_token` is an illustrative variable that the application must provide to the form.

### Customizing the Response

```rust
let csrf = CsrfMiddleware::new()
    .forbidden_response(|| {
        Response::error(
            403,
            "Security validation failed."
        )
    });
```

**Important:** CSRF protection depends on correctly configured sessions. Do not disable validation for requests that modify data just to work around token errors.

## 8. Best Practices

When developing middleware, consider the following recommendations:

- Keep middleware small and focused on a single responsibility.
- Use global middleware for rules shared across the entire application.
- Use group middleware to protect specific areas.
- Forward internal errors through `MiddlewareResult::Error`.
- Do not expose confidential information in HTTP responses.
- Enable sessions before using middleware that depends on them.
- Use CSRF protection for requests that modify data.
- Check permissions on the server, even when the interface already restricts certain features.

## 9. Next Steps

Continue exploring RustPress Web features:

- [App and Routing](app-routing.md)
- [Handlers and Responses](handlers-responses.md)
- [Configuration](configuration.md)
- [Sessions](sessions.md)
- [CSRF Protection](csrf.md)
- [Authentication and Authorization](auth.md)
