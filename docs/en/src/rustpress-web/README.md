# RustPress Web

**RustPress Web** is an asynchronous web framework for Rust, built on **Hyper 1** and **Tokio**.

Its goal is to simplify web application development by providing an organized API for handling HTTP requests, responses, routes, middleware, and common features of modern applications.

## Main Features

- **Routing:** defining HTTP routes, dynamic parameters, query strings, and route groups.
- **Handlers and Responses:** handling HTTP requests and creating responses.
- **Middleware:** executing logic during request processing, allowing the application to continue the request flow, return responses, or forward errors.
- **Templates:** rendering HTML pages using the built-in template engine, with support for layouts and partials. **Tera** can also be integrated for more advanced template rendering features.
- **Authentication and Authorization:** user authentication and role-based access control.
- **Sessions:** creating, reading, updating, and destroying sessions, with in-memory storage or custom storage backends.
- **CSRF Protection:** protection against Cross-Site Request Forgery attacks.
- **Uploads:** receiving and processing files submitted through multipart forms.
- **WebSockets:** real-time bidirectional communication.
- **Static Files:** serving resources such as CSS, JavaScript, images, and other files.
- **Error Handling:** centralized error management and HTTP responses.

## Main Technologies

| Technology | Purpose |
|---|---|
| Rust | Programming language |
| Hyper 1 | HTTP implementation |
| Tokio | Asynchronous runtime |

## Installation

To use RustPress Web in a Rust project, add the dependency to your `Cargo.toml` file:

```toml
[dependencies]
rustpress-web = "0.3.1"
```

See the [Installation](installation.md) page for more information.