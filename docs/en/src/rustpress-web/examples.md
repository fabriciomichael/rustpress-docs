

# Practical Examples

This chapter presents practical examples to help you learn how to use RustPress Web in real-world applications.

The examples are based on files available in the official repository and demonstrate some of the framework's main features.

## 1. Setting Up the Environment

Start by cloning the repository:

```bash
git clone https://github.com/fabriciomichael/rustpress-web.git
cd rustpress-web
```

Build the project:

```bash
cargo build
```

To run the examples, use `cargo run --example`, followed by the example name.

> **Important:** run the commands from the repository root directory. Some examples depend on HTML, CSS, or other resource files available in the project.

## 2. Basic Server

The `basic` example demonstrates how to create a server, register routes, and serve static files.

Run:

```bash
cargo run --example basic
```

The server will be available at:

```text
http://127.0.0.1:3000
```

Available routes:

| Route | Description |
|---|---|
| `/` | Displays an HTML page loaded from a file. |
| `/sobre` | Returns an HTML response. |
| `/assets/css/style.css` | Serves the CSS file. |

The example uses:

- `App::new()` to create the application;
- `static_files()` to serve static files;
- `get()` to register GET routes;
- `render_file()` to load an HTML page;
- `listen()` to start the server.

The required files include:

```text
views/index.html
public/css/style.css
```

The `public` directory is associated with the `/assets` prefix, allowing its files to be accessed through that path.

## 3. Global Error Handling

RustPress Web allows you to define global error handling through `set_error_handler()`.

Run:

```bash
cargo run --example error_handler
```

The server will be available at:

```text
http://127.0.0.1:3001
```

Visit the following route to test error handling:

```text
http://127.0.0.1:3001/erro
```

The example intentionally triggers an error and demonstrates how the framework can:

- Log error details to the terminal;
- Retrieve the HTTP status code through `HandlerError::status()`;
- Access the request method and path through `RequestContext`;
- Return a custom response to the client.

The configuration uses `App::set_error_handler()` and `HandlerError`.

## 4. Logging System

RustPress Web provides a logging system with different message levels.

Run:

```bash
cargo run --example logger
```

The example demonstrates the following levels:

| Level | Purpose |
|---|---|
| `Level::Debug` | Diagnostic information. |
| `Level::Info` | General information. |
| `Level::Warn` | Warnings. |
| `Level::Error` | Errors. |

It also demonstrates how to change the minimum message level through `Logger::set_level()`.

The application's logging level can be configured using `App::set_log_level()`.

This example does not start an HTTP server. It creates an `App` instance to demonstrate application logging configuration and uses a separate `Logger` instance to display messages. It then terminates.

## 5. Middleware and JSON Responses

The `middleware_logging` example demonstrates how to use advanced middleware to monitor incoming server requests.

Run:

```bash
cargo run --example middleware_logging
```

The server will be available at:

```text
http://127.0.0.1:3000
```

Available routes:

| Route | Description |
|---|---|
| `/` | Returns an HTML page. |
| `/produtos` | Returns a JSON response containing a list of products. |

The middleware uses `MiddlewareResult::Next` to allow request processing to continue.

The example also demonstrates how to build JSON responses using `serde_json::json!()` and convert the data into text with `.to_string()` before sending it through `Response::json()`.

## 6. Sessions with Persistent Storage

The `file_store` example demonstrates how to use `FileStore` to store session data in a JSON file.

Run:

```bash
cargo run --example file_store
```

The server will be available at:

```text
http://127.0.0.1:3001
```

Available routes:

| Route | Description |
|---|---|
| `/login` | Stores the user's name in the session. |
| `/perfil` | Retrieves data stored in the session. |

The example uses:

- `FileStore::new()` to create the storage backend;
- `App::use_session_store()` to enable sessions with custom storage;
- `Request::session()` to access the session;
- `Session::insert()` to store data;
- `Session::get()` to retrieve data;
- `render_template()` to display HTML pages containing session data.

The data is stored in:

```text
storage/sessions.json
```

The templates used by the example are located in:

```text
examples/templates/
├── login.html
└── perfil.html
```

`FileStore` allows session data to be preserved across application restarts using file-based storage.

## 7. WebSocket Communication

The `websocket` example demonstrates how to implement a WebSocket server for real-time, bidirectional communication.

Run:

```bash
cargo run --example websocket
```

The server will be available at:

```text
127.0.0.1:3000
```

The WebSocket endpoint is:

```text
ws://127.0.0.1:3000/ws
```

The example implements an Echo server: every text message received is sent back to the client.

The following APIs are used:

- `App::ws()` to register a WebSocket route;
- `WebSocket::recv()` to receive messages;
- `WebSocket::send()` to send messages;
- `Message::Text` for text messages;
- `Message::Close` to handle connection closure.

## 8. Available Examples

All examples can be run individually:

| Example | Command |
|---|---|
| Basic server | `cargo run --example basic` |
| Error handling | `cargo run --example error_handler` |
| Logging | `cargo run --example logger` |
| Middleware | `cargo run --example middleware_logging` |
| Persistent sessions | `cargo run --example file_store` |
| WebSocket | `cargo run --example websocket` |

**Note:** some examples use the same port. Stop the previous server before running another example that uses that port.

## 9. Verifying the Examples

To check whether the examples compile, run:

```bash
cargo check --examples
```

To run the project's tests:

```bash
cargo test
```

It is recommended to verify the examples and run the tests before integrating RustPress Web features into your own application.

## Conclusion

The examples presented demonstrate how to use the fundamental features of RustPress Web.

We recommend starting with the basic server and gradually moving on to middleware, error handling, sessions, logging, and WebSockets.

To learn about all available features, refer to the previous chapters of this documentation and the public RustPress Web API.

