# Handlers and Responses

In RustPress Web, handlers are functions responsible for processing HTTP requests and generating responses for clients.

The framework provides two main structures for this purpose:

- `Request`: allows you to access data received by the server.
- `Response`: allows you to build the HTTP response sent to the client.

Handlers can also return `HandlerError` to report failures during processing.

## Handlers

A handler is a function associated with a route. It receives a `Request` object and a `Response` object.

Example:

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();

app.get("/", |_req: Request, res: Response| {
    Ok(res.html("<h1>RustPress Web</h1>"))
})?;
```

In this example:

- `Request` represents the incoming request.
- `Response` allows you to build the response.
- `Ok()` indicates that processing completed with a valid response.

Route handlers return:

```rust
Result<Response, HandlerError>
```

This approach separates normal responses from HTTP errors.

## The Request structure

The `Request` structure provides methods for accessing information about an HTTP request.

### HTTP method

Use `method()` to retrieve the HTTP method:

```rust
app.get("/information", |req: Request, _res: Response| {
    let method = req.method();

    Ok(Response::new().send(format!("Method: {method}")))
})?;
```

The method returns a reference to the HTTP method used, such as GET, POST, PUT, PATCH, or DELETE.

### Request path

Use `path()` to retrieve the requested path:

```rust
app.get("/information", |req: Request, _res: Response| {
    Ok(Response::new().send(format!(
        "Path: {}",
        req.path()
    )))
})?;
```

For example, for a request to `/products/42?page=2`, `path()` returns `/products/42`, without the query string.

### HTTP headers

The `header()` method allows you to retrieve a specific header:

```rust
app.get("/headers", |req: Request, _res: Response| {
    let user_agent = req
        .header("user-agent")
        .and_then(|value| value.to_str().ok())
        .unwrap_or("Unknown");

    Ok(Response::new().send(format!(
        "User-Agent: {user_agent}"
    )))
})?;
```

The method returns `Option<&HeaderValue>`. If the header does not exist, it returns `None`.

### Route parameters

To retrieve dynamic route parameters, use `param()`:

```rust
app.get("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id").unwrap_or("unknown");

    Ok(Response::new().send(format!(
        "User: {id}"
    )))
})?;
```

### Query string

The `query()` method allows you to retrieve parameters sent through the URL:

```rust
app.get("/search", |req: Request, _res: Response| {
    let term = req.query("q").unwrap_or("");

    Ok(Response::new().send(format!(
        "Search: {term}"
    )))
})?;
```

Example request:

```text
GET /search?q=Rust
```

The result will be:

```text
Search: Rust
```

`query()` returns `Option<&str>`. The value is retrieved directly from the query string; you should not assume that percent-encoded characters have already been decoded.

### Request body

The `body()` method allows you to access the request body as bytes:

```rust
app.post("/data", |req: Request, _res: Response| {
    let size = req.body().len();

    Ok(Response::new().send(format!(
        "Body size: {size} bytes"
    )))
})?;
```

The body is exposed by reference without copying the data.

### Reading text

To interpret the body as UTF-8 text, use `text()`:

```rust
app.post("/mensagens", |req: Request, _res: Response| {
    let mensagem = match req.text() {
        Ok(mensagem) => mensagem.to_owned(),
        Err(error) => format!("Erro ao ler mensagem: {error}"),
    };

    Ok(Response::new().send(format!("Mensagem recebida: {mensagem}")))
})?;
```

`text()` returns `Result<&str, std::str::Utf8Error>`. If the body is not valid UTF-8 text, it returns an error.

### Reading JSON

The `json()` method allows you to deserialize the JSON body directly into a Rust structure.

The target type must implement `serde::de::DeserializeOwned`.
Add `serde = { version = "1.0", features = ["derive"] }` in `Cargo.toml` file.

```rust
use rustpress_web::{App, Request, Response};
use serde::Deserialize; // Cargo -> serde = { version = "1.0", features = ["derive"] }

#[derive(Deserialize)]
struct User {
    nome: String,
    email: String,
}

let mut app = App::new();

app.post("/users", |req: Request, _res: Response| {
    let user: User = match req.json() {
        Ok(user) => user,
        Err(error) => {
            return Ok(Response::new().send(format!("Invalid JSON: {error}")));
        }
    };

    Ok(Response::new().send(format!(
        "Received user: {} ({})",
        user.nome, user.email
    )))
})?;
```

The method returns `Result<T, serde_json::Error>`. Invalid JSON or JSON that does not match the expected structure produces an error.

### Reading forms

The `form()` method converts the request body into a list of field pairs:

```rust
app.post("/contact", |req: Request, _res: Response| {
    let fields = req.form();

    let name = fields
        .iter()
        .find(|(key, _)| key == "name")
        .map(|(_, value)| value.as_str())
        .unwrap_or("Visitor");

    Ok(Response::new().send(format!(
        "Hello, {name}!"
    )))
})?;
```

The method:

- Decodes percent-encoded characters.
- Properly converts spaces.
- Preserves the original field order.
- Preserves fields with duplicate names.

When the request uses `multipart/form-data` and upload processing is enabled, `form()` also returns the processed text fields.

### Incoming cookies

`cookies()` allows you to retrieve all incoming cookies:

```rust
app.get("/cookies", |req: Request, _res: Response| {
    let cookies = req.cookies().unwrap_or_default();

    Ok(Response::new().send(format!(
        "Received cookies: {}",
        cookies.len()
    )))
})?;
```

To retrieve a cookie by name, use `cookie()`:

```rust
app.get("/preferences", |req: Request, _res: Response| {
    let theme = req.cookie("theme").unwrap_or_default();

    let theme = theme.unwrap_or_else(|| "light".to_string());

    Ok(Response::new().send(format!(
        "Theme: {theme}"
    )))
})?;
```

These methods return `Result`, allowing you to handle invalid or ambiguous cookie headers.

### Uploaded files

When multipart processing is enabled through `App::use_uploads()`, you can access received files.

Use `files()` to retrieve all files or `file()` to find the first file associated with a specific field:

```rust
app.post("/upload", |req: Request, res: Response| {
    let file = req.file("document");

    match file {
        Some(file) => Ok(res.send(format!(
            "Received file: {}",
            file.original_name().unwrap_or("<unnamed>".into())
        ))),

        None => Ok(res.status(400).send("No file was uploaded")),
    }
})?;
```

Upload limits and file storage are explained in the [Uploads](uploads.md) chapter.

## The Response structure

The `Response` structure centralizes the construction of HTTP responses.

Its builder methods normally consume `self` and return a new `Response` instance, allowing method chaining.

### Creating a response

Use `Response::new()`:

```rust
let response = Response::new();
```

By default, the response has:

- HTTP status `200 OK`.
- An empty body.
- Content type `text/plain; charset=utf-8`.

### Text response

Use `send()` to set the body as plain text:

```rust
app.get("/message", |_req: Request, _res: Response| {
    Ok(Response::new().send("Hello from RustPress!"))
})?;
```

### HTML response

Use `html()` to send HTML content:

```rust
app.get("/", |_req: Request, _res: Response| {
    Ok(Response::new().html(
        "<h1>Welcome to RustPress Web</h1>"
    ))
})?;
```

The method automatically sets the `Content-Type` header to UTF-8 HTML.

### JSON response

Use `json()` to send JSON content:

```rust
app.get("/api/status", |_req: Request, _res: Response| {
    Ok(Response::new().json(
        r#"{"status":"ok","framework":"RustPress"}"#
    ))
})?;
```

**Important:** `Response::json()` accepts text content. To convert a Rust structure into JSON, use `serde_json`:

```rust
use serde_json::json;

let data = json!({
    "status": "ok",
    "framework": "RustPress"
});

let response = Response::new().json(data.to_string());
```

The method automatically sets `Content-Type: application/json; charset=utf-8`.

### Setting the HTTP status

Use `status()` to set the status code:

```rust
app.post("/users", |_req: Request, _res: Response| {
    Ok(Response::new()
        .status(201)
        .json(r#"{"message":"Successfully created"}"#))
})?;
```

To retrieve the configured status code, use `status_code()`:

```rust
let response = Response::new().status(201);

let code = response.status_code();
```

The `status()` method accepts HTTP status codes between 100 and 599. A code outside this range is replaced with `500 Internal Server Error`.

### Custom headers

The `header()` method allows you to add or replace headers:

```rust
let response = Response::new()
    .header("X-Application", "RustPress")
    .header("Cache-Control", "no-store")
    .send("Custom response");
```

If the header name or value is invalid, the change is ignored.

When the header is `Content-Type`, the response's internal content type is also updated.

### Error responses

To create a plain-text error response, use `Response::error()`:

```rust
let response = Response::error(
    404,
    "Resource not found"
);
```

To create a JSON error response, use `Response::json_error()`:

```rust
let response = Response::json_error(
    404,
    "Resource not found"
);
```

The resulting JSON has the following structure:

```json
{
  "error": {
    "status": 404,
    "message": "Resource not found"
  }
}
```

`json_error()` accepts status codes between 400 and 599. Other codes are replaced with 500.

### Sending binary content

To send binary data, such as images, PDFs, or other resources, use `send_bytes()`:

```rust
let image = std::fs::read("public/image.png")?;

let response = Response::new().send_bytes(image);
```

The method accepts data that can be converted into `bytes::Bytes`.

To serve static files in an integrated and secure way, see the [Static Files](static-files.md) chapter.

## Redirects

RustPress Web provides two methods for creating redirects.

### Standard redirect

`Response::redirect()` creates an HTTP `302 Found` response:

```rust
app.get("/old", |_req: Request, _res: Response| {
    Ok(Response::redirect("/new"))
})?;
```

### Redirect with a custom status

`Response::redirect_with_status()` allows you to choose from the following status codes:

| Code | Meaning |
|---|---|
| 301 | Moved Permanently |
| 302 | Found |
| 303 | See Other |
| 307 | Temporary Redirect |
| 308 | Permanent Redirect |

Example:

```rust
app.get("/login", |_req: Request, _res: Response| {
    Ok(Response::redirect_with_status(
        303,
        "/dashboard"
    ))
})?;
```

The destination can be a relative path or a valid external URL.

Unsupported redirect status codes, empty destinations, or invalid destinations produce a `400 Bad Request` response.

## Response cookies

To add a cookie to a response, use `cookie()`.

This method accepts a `Cookie` and a `SessionConfig`, and modifies the response through a mutable reference:

```rust
use rustpress_web::{
    App,
    Request,
    Response,
    session::{Cookie, SessionConfig},
};

let mut app = App::new();

app.get("/cookie", |_req: Request, mut res: Response| {
    let cookie = Cookie::new("theme", "dark");
    let config = SessionConfig::default();

    let _ = res.cookie(&cookie, &config);

    Ok(res.send("Cookie set"))
})?;
```

To remove a client cookie, use `remove_cookie()`:

```rust
app.get("/logout", |_req: Request, mut res: Response| {
    let config = SessionConfig::default();

    let _ = res.remove_cookie("theme", &config); // Ou res.remove_cookie("theme", &config).expect("Error");

    Ok(res.send("Cookie removido"))
})?;
```

Removal is performed through a `Set-Cookie` header with `Max-Age=0`.

The `cookie()` method also allows you to add multiple cookies to the same response.

## HandlerError

`HandlerError` is the error type used by RustPress Web handlers and the middleware system.

It allows you to associate a public message with an HTTP status code and optionally store technical details and the original cause.

### Creating an internal error

`HandlerError::new()` creates an error with HTTP status 500:

```rust
use rustpress_web::HandlerError;

let error = HandlerError::new(
    "An internal error occurred"
);
```

### Creating an error with a custom status

Use `with_status()` to set a status code between 400 and 599:

```rust
let error = HandlerError::with_status(
    404,
    "User not found"
);
```

If the code is outside this range, status 500 is used.

### Adding technical details

`with_details()` allows you to separate the message shown to the user from technical details:

```rust
let error = HandlerError::with_details(
    "The operation could not be completed",
    "Database connection failed"
);
```

You can also combine a custom HTTP status with technical details using `with_status_and_details()`:

```rust
let error = HandlerError::with_status_and_details(
    503,
    "Service temporarily unavailable",
    "The database server did not respond"
);
```

### Attaching the original cause

The `with_source()` method allows you to store the original cause of an error:

```rust
let error = std::io::Error::other(
    "Failed to read file"
);

let handler_error = HandlerError::new(
    "Unable to process the file"
).with_source(error);
```

You can also convert external errors using `HandlerError::from_error`.

### Automatic error conversions

`HandlerError` implements `From` conversions for:

- `String`
- `&str`
- `std::io::Error`
- `Box<dyn Error + Send + Sync>`

This allows you to use `?` in several operations:

```rust
app.get("/file", |_req: Request, _res: Response| {
    let content = std::fs::read_to_string("datas.txt")
        .map_err(HandlerError::from_error)?;

    Ok(Response::new().send(content))
})?;
```

## Handling errors in handlers

A handler can return either a normal response or an error:

```rust
use rustpress_web::{
    App,
    HandlerError,
    Request,
    Response,
};

let mut app = App::new();

app.get("/users/:id", |req: Request, _res: Response| {
    let id = req.param("id")
        .ok_or_else(|| {
            HandlerError::with_status(
                400,
                "Invalid identifier"
            )
        })?;

    if id != "1" {
        return Err(HandlerError::with_status(
            404,
            "User not found"
        ));
    }

    Ok(Response::new().json(
        r#"{"id":1,"name":"User"}"#
    ))
})?;
```

This approach keeps handler code organized and allows you to report errors with appropriate HTTP status codes.

## Global error handler

The `App::set_error_handler()` method allows you to define a central function for handling errors returned by handlers and advanced middleware.

```rust
use rustpress_web::{
    App,
    HandlerError,
    Request,
    Response,
};

let mut app = App::new();

app.set_error_handler(|error: &HandlerError, context| {
    eprintln!(
        "Error {} at {} {}: {}",
        error.status(),
        context.method(),
        context.path(),
        error
    );

    Response::new()
        .status(error.status())
        .json_error(
            error.status(),
            "Unable to process the request"
        )
});
```

`RequestContext` provides information about the request during error handling, including:

- `method()`: HTTP method.
- `path()`: requested path.
- `param(name)`: dynamic route parameter.
- `query(name)`: query string parameter.
- `header(name)`: HTTP header.

Avoid exposing technical details, local paths, credentials, or internal information to clients. Store such information only in appropriate logs.

## Complete example

The following example combines handlers, parameter access, JSON responses, and error handling:
Add these to dependencies fields in Cargo.toml:
- `serde_json = "1.0.154"`
- `serde = { version = "1.0", features = ["derive"] }`

```rust
use rustpress_web::{
    App,
    HandlerError,
    Request,
    Response,
};
use serde::Deserialize;
use serde_json::json;

#[derive(Deserialize)]
struct User {
    name: String,
    email: String,
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.get("/", |_req: Request, _res: Response| {
        Ok(Response::new().html(
            "<h1>RustPress API</h1>"
        ))
    })?;

    app.get("/api/status", |_req: Request, _res: Response| {
        Ok(Response::new().json(
            json!({
                "status": "ok",
                "framework": "RustPress"
            }).to_string()
        ))
    })?;

    app.post("/api/users", |req: Request, _res: Response| {
        let user: User = req.json()
            .map_err(HandlerError::from_error)?;

        Ok(Response::new()
            .status(201)
            .json(json!({
                "message": "User received",
                "name": user.name,
                "email": user.email
            }).to_string()))
    })?;

    app.get("/api/users/:id", |req: Request, _res: Response| {
        let id = req.param("id")
            .ok_or_else(|| HandlerError::with_status(
                400,
                "Invalid identifier"
            ))?;

        if id != "1" {
            return Err(HandlerError::with_status(
                404,
                "User not found"
            ));
        }

        Ok(Response::new().json(
            r#"{"id":1,"name":"User"}"#
        ))
    })?;

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

To run the example, use:

```bash
cargo run
```

The server will be available at `http://127.0.0.1:3000`.

## Best practices

- Keep handlers focused on request processing.
- Use `Request` to access incoming data.
- Choose the appropriate response type: text, HTML, JSON, or binary content.
- Set appropriate HTTP status codes for each situation.
- Use `HandlerError` to propagate failures.
- Do not expose internal details in errors sent to clients.
- Use the global error handler to centralize error handling.
- Validate incoming data before using it.

## Next chapters

- [Middleware](middleware.md)
- [HTML Templates](templates.md)
- [Authentication and Authorization](auth.md)
- [Uploads](uploads.md)