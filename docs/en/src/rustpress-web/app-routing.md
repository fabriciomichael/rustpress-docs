# App and Routing

RustPress Web provides an HTTP routing system that allows you to register routes, associate handlers, and organize endpoints using route groups.

The main entry point for configuring an application is the `App` structure.

## Creating an application

To get started, import `App`, `Request`, and `Response`:

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();
```

`App::new()` creates a new application, ready to receive routes and middleware.

## Registering routes

A route associates an HTTP method and a path with a handler function.

RustPress Web supports five HTTP methods:

| Method | Purpose |
|---|---|
| GET | Retrieve resources. |
| POST | Create or submit resources. |
| PUT | Replace a resource. |
| PATCH | Partially update a resource. |
| DELETE | Remove a resource. |

### GET route

```rust
app.get("/", |_req: Request, res: Response| {
    Ok(res.html("<h1>Home page</h1>"))
})?;
```

### POST route

```rust
app.post("/users", |_req: Request, res: Response| {
    Ok(res.json(r#"{"message":"User created"}"#))
})?;
```

### PUT route

```rust
app.put("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("unknown");

    Ok(Response::new().send(format!("User {id} updated")))
})?;
```

### PATCH route

```rust
app.patch("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("unknown");

    Ok(Response::new().send(format!(
        "User {id} partially updated"
    )))
})?;
```

### DELETE route

```rust
app.delete("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("unknown");

    Ok(Response::new().send(format!("User {id} removed")))
})?;
```

All route registration methods accept handlers that return:

```rust
Result<Response, HandlerError>
```

This allows you to return a normal response using `Ok()` or propagate an error using `Err()`.

For example:

```rust
use rustpress_web::HandlerError;

app.get("/private", |_req, _res| {
    Err(HandlerError::with_status(
        403,
        "You are not authorized to access this resource.",
    ))
})?;
```

Errors returned by handlers are forwarded to the application's error handling mechanism.

## Dynamic route parameters

Routes can contain dynamic segments identified by the `:` prefix.

For example:

```rust
app.get("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("unknown");

    Ok(Response::new().send(format!("User ID: {id}")))
})?;
```

When a request reaches `/users/42`, the `id` parameter contains the value `42`.

To retrieve the parameter, use:

```rust
req.param("id")
```

The method returns `Option<&str>`:

- `Some(value)` when the parameter exists;
- `None` when it does not exist.

### Multiple parameters

You can also use multiple parameters in the same route:

```rust
app.get(
    "/users/:user_id/posts/:post_id",
    |req: Request, _res: Response| {
        let user_id = req.param("user_id").unwrap_or("");
        let post_id = req.param("post_id").unwrap_or("");

        Ok(Response::new().send(format!(
            "User: {user_id}, Post: {post_id}"
        )))
    },
)?;
```

Parameter names must be unique within the same route.

## Query string parameters

To retrieve values sent through the query string, use `Request::query()`.

```rust
app.get("/products", |req: Request, _res: Response| {
    let page = req.query("page").unwrap_or("1");
    let limit = req.query("limit").unwrap_or("10");

    Ok(Response::new().send(format!(
        "Page: {page}, Limit: {limit}"
    )))
})?;
```

Example request:

```text
GET /products?page=2&limit=20
```

Result:

```text
Page: 2, Limit: 20
```

`query()` returns `Option<&str>`:

- `Some(value)` when the parameter is found;
- `None` when the parameter does not exist or is not present in the query string.

**Note:** The method looks for an exact parameter name and returns the first matching value. Values are returned without automatic percent-encoding decoding.

## Route priority

When multiple routes match a path, the router prioritizes static segments over dynamic segments.

For example:

```rust
app.get("/products/:id", |_req, _res| {
    Ok(Response::new().send("Dynamic product"))
})?;

app.get("/products/new", |_req, _res| {
    Ok(Response::new().send("New product"))
})?;
```

A request to `/products/new` matches the static route, even though the dynamic route could also match it.

This priority allows you to define specific endpoints without having them interpreted as dynamic parameter values.

## Route groups

The `App::group()` method allows you to organize related routes under a common prefix.

This is especially useful for APIs and application areas such as users, products, and administration.

```rust
app.group("/users", |users| {
    users.get("/", |_req, _res| {
        Ok(Response::new().json(
            r#"{"message":"User list"}"#
        ))
    })?;

    users.get("/:id", |req, _res| {
        let id = req.param("id").unwrap_or("unknown");

        Ok(Response::new().json(
            format!(r#"{{"user":"{}"}}"#, id)
        ))
    })?;

    users.post("/", |_req, _res| {
        Ok(Response::new().json(
            r#"{"message":"User created"}"#
        ))
    })?;

    Ok(())
})?;
```

The registered routes become available at:

| Method | Final path |
|---|---|
| GET | `/users/` |
| GET | `/users/:id` |
| POST | `/users/` |

The group prefix is automatically combined with each route path.

### HTTP methods in route groups

A `RouteGroup` supports GET, POST, PUT, PATCH, and DELETE.

```rust
app.group("/api/products", |products| {
    products.get("/", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"method":"GET"}"#))
    })?;

    products.post("/", |_req, _res| {
        Ok(Response::new()
            .status(201)
            .json(r#"{"method":"POST"}"#))
    })?;

    products.put("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"method":"PUT"}"#))
    })?;

    products.patch("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"method":"PATCH"}"#))
    })?;

    products.delete("/:id", |_req, _res| {
        Ok(Response::new()
            .status(200)
            .json(r#"{"method":"DELETE"}"#))
    })?;

    Ok(())
})?;
```

### Nested route groups

You can create groups inside other groups.

```rust
app.group("/admin", |admin| {
    admin.group("/users", |users| {
        users.get("/", |_req, _res| {
            Ok(Response::new()
                .status(200)
                .json(r#"{"area":"admin/users"}"#))
        })?;

        users.get("/:id", |req, _res| {
            let id = req.param("id").unwrap_or("unknown");

            Ok(Response::new().send(format!("User: {id}")))
        })?;

        Ok(())
    })?;

    Ok(())
})?;
```

In this example, the final paths are:

- `/admin/users/`
- `/admin/users/:id`

The group prefixes are automatically combined.

## Middleware in route groups

Groups also allow you to attach middleware to all their routes.

```rust
app.group("/admin", |admin| {
    admin.use_middleware(|req| {
        if req.header("x-admin-token")
            .and_then(|value| value.to_str().ok())
            == Some("example-token")
        {
            None
        } else {
            Some(
                Response::new()
                    .status(401)
                    .send("Unauthorized")
            )
        }
    });

    admin.get("/dashboard", |_req, res| {
        Ok(res.html("<h1>Admin Dashboard</h1>"))
    })?;

    Ok(())
})?;
```

Simple middleware returns:

- `None`: allows request processing to continue;
- `Some(Response)`: stops processing and returns the response.

For additional control, use `use_middleware_advanced()`, which allows you to return:

- `MiddlewareResult::Next`: continues processing;
- `MiddlewareResult::Respond(response)`: stops processing and returns a response;
- `MiddlewareResult::Error(error)`: forwards an error to the global error handling mechanism.

**Note:** The fixed token in this example is only intended to demonstrate middleware behavior. In a real application, use appropriate authentication and authorization mechanisms.

### Execution order

Middleware is executed in the following order:

1. Application-wide middleware.
2. Outer group middleware.
3. Inner group middleware.
4. Route handler.

Group middleware applies to all routes within that group, regardless of whether it was declared before or after the routes in the group configuration.

## Path validation

RustPress validates route paths before registration.

The following cases are rejected:

- Empty paths.
- Empty segments caused by `//`.
- Dynamic parameters without a name.
- Repeated parameter names within the same route.

Example of a valid path:

```rust
"/users/:id/posts/:post_id"
```

Invalid examples:

```text
""
"/users//posts"
"/users/:"
"/users/:id/:id"
```

Route registration methods return `Result<(), String>`, allowing you to handle errors with `?` or through `match`.

Route groups also validate their paths before adding routes to the application. If group configuration or validation fails, the routes from that group are not added.

## Handling unmatched routes

When the requested path does not match any registered route, RustPress Web returns an HTTP `404 Not Found` response.

When the path exists but no route is registered for the requested HTTP method, it returns `405 Method Not Allowed`.

The router also allows a GET route to handle HEAD requests when no explicit HEAD route exists. If a specific HEAD route exists, it takes priority. In both cases, the response body is removed for HEAD requests.

Error responses use the framework's error handling mechanism and can use the HTML error pages available in the application.

## Starting the server

After registering your routes, start the application using `listen()`:

```rust
use rustpress_web::{App, Request, Response};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.get("/", |_req: Request, res: Response| {
        Ok(res.html("<h1>RustPress Web</h1>"))
    })?;

    app.get("/about", |_req: Request, res: Response| {
        Ok(res.html("<h1>About</h1>"))
    })?;

    println!("Server available at http://127.0.0.1:3000");

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

You can also use `serve_listener()` when you already have a configured `tokio::net::TcpListener`.

```rust
let listener = tokio::net::TcpListener::bind("127.0.0.1:3000").await?;

app.serve_listener(listener).await?;
```

This alternative allows you to configure the listener before handing control of the server to RustPress Web.

## Best practices

- Group related routes using `App::group()`.
- Use clear and unique names for dynamic parameters.
- Choose the appropriate HTTP method for each operation.
- Keep business logic organized in handlers or their corresponding modules.
- Use middleware for cross-cutting concerns such as authentication, authorization, and request validation.
- Avoid placing complex business logic directly inside handlers.
- Return appropriate HTTP status codes for each operation's result.
- Use `HandlerError` to forward errors to the centralized error handling mechanism.
- Do not hardcode tokens, passwords, or other secrets in source code.