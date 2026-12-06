# Getting Started

In this guide, we will create a simple HTTP application using **RustPress Web**.

By the end, we will have a server capable of handling HTTP requests and serving different routes.

## 1. Set Up Dependencies

In your `Cargo.toml` file, add:

```toml
[dependencies]
rustpress-web = "0.3.1"
tokio = { version = "1", features = ["macros", "rt-multi-thread", "net"] }
```

RustPress Web uses Hyper for HTTP processing and Tokio as its asynchronous runtime.

## 2. Create the Application

Open `src/main.rs` and add:

```rust
use rustpress_web::{App, HandlerError, Request, Response};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.get("/", |_req: Request, res: Response| -> Result<Response, HandlerError> {
        Ok(res.html("<h1>Welcome to RustPress!</h1>"))
    })?;

    app.get("/about", |_req: Request, res: Response| -> Result<Response, HandlerError> {
        Ok(res.html("<h1>About RustPress</h1>"))
    })?;

    println!("Server available at http://127.0.0.1:3000");

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

## 3. Understand the Code

- `App::new()` creates a new application.
- `app.get()` registers an HTTP GET route.
- `Request` represents the incoming request.
- `Response` allows you to construct the HTTP response.
- `HandlerError` represents an error produced while processing a request.
- `res.html()` creates a response containing HTML content.
- `app.listen()` starts the server on the specified address.
- `?` propagates errors during route registration and server execution.

GET handlers receive a `Request` and a `Response`, returning `Result<Response, HandlerError>`.

## 4. Run the Application

In your terminal, run:

```bash
cargo run
```

The server will be available at:

```text
http://127.0.0.1:3000
```

Open the address in your browser to view the home page.

You can also test the second route:

```text
http://127.0.0.1:3000/about
```

The address `127.0.0.1` allows local access to the server, while `3000` identifies the port used by the application.

## 5. Verify the Project

To check whether the project compiles successfully, run:

```bash
cargo check
```

## Next Steps

Now that you have a basic application, explore:

- [App and Routing](app-routing.md)
- [Handlers and Responses](handlers-responses.md)
- [Middleware](middleware.md)
- [Templates](templates.md)