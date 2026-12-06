# Sessions

RustPress Web provides an integrated HTTP session management system.

Sessions allow you to maintain data associated with a user across different HTTP requests, making it possible to implement features such as authentication, preferences, and temporary application state.

The system provides:

- Automatic session lifecycle management.
- Random session identifiers.
- In-memory storage.
- Persistent file storage.
- Session regeneration and destruction.
- Session cookie configuration.
- Custom storage support through `SessionStore`.

## 1. Enabling Sessions

To use sessions, you must enable the feature in your application through `App::use_sessions()`.

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

app.use_sessions(SessionConfig::default())?;
```

By default, RustPress Web uses in-memory storage.

The system automatically manages session creation, reading, and data persistence during request processing.

## 2. Accessing Session Data

The `Request` object provides the `session()` method, which allows you to retrieve the session associated with a request.

The method returns `Option<Arc<Mutex<Session>>>`:

- `Some(session)`: a session is available.
- `None`: session management is not enabled.

### Storing Data

To insert data, use `Session::insert()`:

```rust
app.post("/login", |req, res| {
    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Unable to access the session."
                )
            })?;

        session.insert("user_id", 42_u64)?;
        session.insert("username", "admin")?;
    }

    Ok(res.send("Authentication successful."))
})?;
```

Values are serialized through `serde`, so types compatible with `serde::Serialize` can be used.

### Reading Data

To retrieve a value, use `Session::get()`:

```rust
app.get("/profile", |req, res| {
    let Some(session) = req.session() else {
        return Ok(res.status(401).send("Session unavailable."));
    };

    let session = session
        .lock()
        .map_err(|_| {
            rustpress_web::HandlerError::new(
                "Unable to access the session."
            )
        })?;

    let username = session
        .get::<String>("username")
        .unwrap_or_else(|| "Guest".to_string());

    Ok(res.send(format!("Welcome, {username}!")))
})?;
```

The `get<T>()` method attempts to convert the stored value into the requested type.

If the key does not exist or the conversion fails, it returns `None`.

### Checking and Removing Data

The session also provides methods to check whether a key exists and remove values:

```rust
session.contains("user_id");

session.remove("user_id");
```

To remove all stored data:

```rust
session.clear();
```

These operations update the session's internal state when necessary.

## 3. Destroying a Session

To end a session and remove its associated data, use `Session::destroy()`:

```rust
app.post("/logout", |req, res| {
    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Unable to access the session."
                )
            })?;

        session.destroy();
    }

    Ok(res.send("Session ended."))
})?;
```

The destruction is processed by the session management system during the request lifecycle.

The destroyed identifier is revoked, preventing it from continuing to be used to store data.

## 4. Regenerating the Session Identifier

After a successful authentication, it is recommended to regenerate the session identifier.

The `Request::regenerate_session()` method allows you to perform this operation:

```rust
app.post("/login", |req, res| {
    // Validate the user's credentials.

    if !req.regenerate_session()? {
        return Ok(
            res.status(500).send("Session management unavailable.")
        );
    }

    if let Some(session) = req.session() {
        let mut session = session
            .lock()
            .map_err(|_| {
                rustpress_web::HandlerError::new(
                    "Unable to access the session."
                )
            })?;

        session.insert("user_id", 42_u64)?;
        session.insert("role", "admin")?;
    }

    Ok(res.send("Authentication successful."))
})?;
```

Regeneration:

- Creates a new random identifier.
- Preserves existing data.
- Revokes the previous identifier.
- Marks the new session for persistence.

The method returns `false` when session management is not enabled or no session is available.

## 5. Configuring Session Cookies

`SessionConfig` allows you to customize the cookie used to identify sessions.

The main properties are:

| Property | Description |
|---|---|
| `cookie_name` | Cookie name. |
| `path` | Path for which the cookie is valid. |
| `domain` | Domain associated with the cookie. |
| `max_age` | Cookie lifetime, in seconds. |
| `http_only` | Prevents JavaScript from accessing the cookie. |
| `secure` | Requires an HTTPS connection to send the cookie. |
| `same_site` | Defines the cross-site cookie policy. |

### Custom Configuration

```rust
use rustpress_web::{
    App,
    session::{SameSite, SessionConfig},
};

let mut app = App::new();

let config = SessionConfig {
    cookie_name: "my_app_session".to_string(),
    path: "/".to_string(),
    domain: None,
    max_age: 7200,
    http_only: true,
    secure: true,
    same_site: SameSite::Lax,
};

app.use_sessions(config)?;
```

This example configures a cookie with a two-hour lifetime and the `HttpOnly` and `Secure` attributes.

The `Secure` attribute should be used in environments with HTTPS.

### SameSite Policy

The `SameSite` enum provides three options:

| Value | Behavior |
|---|---|
| `SameSite::Strict` | Restricts cookie sending to requests from the same site. |
| `SameSite::Lax` | Allows certain types of cross-site navigation. |
| `SameSite::None` | Allows cross-site sending and requires `Secure`. |

The configuration is validated before being applied to the application.

## 6. Session Storage

RustPress Web provides different options for storing session data.

### MemoryStore

`MemoryStore` keeps session data in the process memory.

It is the default option used through `App::use_sessions()`.

It can also be configured explicitly:

```rust
use rustpress_web::session::{
    MemoryStore,
    SessionConfig,
};

let mut app = App::new();

let store = MemoryStore::new();

app.use_session_store(
    SessionConfig::default(),
    store,
)?;
```

This storage is suitable for development and applications that do not require persistence after the process restarts.

### FileStore

`FileStore` allows session data to be stored in a JSON file.

```rust
use rustpress_web::session::{
    FileStore,
    SessionConfig,
};

let mut app = App::new();

let store = FileStore::new("storage/sessions.json")?;

app.use_session_store(
    SessionConfig::default(),
    store,
)?;
```

File storage allows session data to be maintained across application restarts.

`FileStore` also implements protection and recovery mechanisms during data persistence.

### SessionStore

The `SessionStore` trait defines the interface used by the system to store and retrieve sessions.

It provides operations for:

- `get`: retrieve session data.
- `set`: store or update data.
- `set_with_ttl`: store data with a limited lifetime.
- `remove`: remove a session.
- `revoke`: revoke an identifier.
- `revoke_with_ttl`: revoke an identifier with a configurable lifetime.

You can implement this trait to integrate other storage systems, such as databases or external services.

## 7. Session Lifetime

`SessionConfig::max_age` defines the session cookie lifetime in seconds.

For custom storage, `SessionManager::with_ttl()` also allows you to configure the lifetime of stored data:

```rust
use std::time::Duration;

use rustpress_web::session::{
    MemoryStore,
    SessionManager,
};

let manager = SessionManager::with_ttl(
    MemoryStore::new(),
    Duration::from_secs(7200),
);
```

The storage lifetime and cookie lifetime are separate settings. When necessary, they should be adjusted to match the application's expiration policy.

## 8. Security Best Practices

When working with sessions, consider the following recommendations:

- Use HTTPS in production.
- Keep `http_only` enabled to prevent JavaScript from accessing the cookie.
- Configure `secure` when the application uses HTTPS.
- Choose an appropriate `SameSite` policy.
- Regenerate the identifier after successful authentication.
- Destroy the session when the user logs out.
- Avoid storing passwords or other sensitive data directly in the session.
- Set appropriate lifetimes for cookies and storage.
- Protect requests that modify data against CSRF attacks.

## 9. Complete Session Setup Example

The following example brings together session configuration, authentication, profile access, logout, and request inspection.

It also demonstrates several methods provided by `Request`, including `method()`, `path()`, `param()`, `query()`, `header()`, `cookie()`, and `text()`.

```rust
use rustpress_web::{
    App,
    HandlerError,
    session::SessionConfig,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let mut app = App::new();

    // Enable session management.
    app.use_sessions(SessionConfig::default())?;

    // Home route.
    app.get("/", |req, res| {
        Ok(res.send(format!(
            "Method: {}, Path: {}",
            req.method(),
            req.path()
        )))
    })?;

    // Login route.
    app.post("/login", |req, res| {
        // Read the submitted form data.
        let form = req.form();

        let username = form
            .iter()
            .find(|(key, _)| key == "username")
            .map(|(_, value)| value.as_str())
            .unwrap_or("guest");

        // Validate credentials here.

        if !req.regenerate_session()
            .map_err(HandlerError::from_error)?
        {
            return Ok(
                res.status(500).send("Session management unavailable.")
            );
        }

        if let Some(session) = req.session() {
            let mut session = session
                .lock()
                .map_err(|_| {
                    HandlerError::new("Unable to access the session.")
                })?;

            session
                .insert("username", username)
                .map_err(HandlerError::from_error)?;

            session
                .insert("user_id", 42_u64)
                .map_err(HandlerError::from_error)?;
        }

        Ok(res.send("Authentication successful."))
    })?;

    // Profile route.
    app.get("/profile", |req, res| {
        let Some(session) = req.session() else {
            return Ok(res.status(401).send("Session unavailable."));
        };

        let session = session
            .lock()
            .map_err(|_| {
                HandlerError::new("Unable to access the session.")
            })?;

        let username = session
            .get::<String>("username")
            .unwrap_or_else(|| "Guest".to_string());

        Ok(res.send(format!("Welcome, {username}!")))
    })?;

    // Logout route.
    app.post("/logout", |req, res| {
        if let Some(session) = req.session() {
            let mut session = session
                .lock()
                .map_err(|_| {
                    HandlerError::new("Unable to access the session.")
                })?;

            session.destroy();
        }

        Ok(res.send("Session ended."))
    })?;

    // Inspect request information.
    app.get("/request-info/:id", |req, res| {
        let method = req.method().to_string();
        let path = req.path();

        let id = req.param("id").unwrap_or("unknown");
        let page = req.query("page").unwrap_or("not specified");

        let user_agent = req
            .header("user-agent")
            .and_then(|value| value.to_str().ok())
            .unwrap_or("unknown");

        let theme = req
            .cookie("theme")
            .map_err(HandlerError::from_error)?
            .unwrap_or_else(|| "default".to_string());

        Ok(res.send(format!(
            "Method: {method}\n\
             Path: {path}\n\
             Route ID: {id}\n\
             Query page: {page}\n\
             User-Agent: {user_agent}\n\
             Theme cookie: {theme}"
        )))
    })?;

    // Read a plain-text request body.
    app.post("/echo", |req, res| {
        let body = req
            .text()
            .map_err(HandlerError::from_error)?;

        Ok(res.send(format!("Received: {body}")))
    })?;

    // Start the server.
    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

### Request Methods Demonstrated

The `/request-info/:id` route demonstrates how to access request information:

| Method | Purpose |
|---|---|
| `req.method()` | Retrieves the HTTP method, such as `GET` or `POST`. |
| `req.path()` | Retrieves the request path without the query string. |
| `req.param("id")` | Retrieves a route parameter. |
| `req.query("page")` | Retrieves a query string parameter. |
| `req.header("user-agent")` | Retrieves an HTTP header. |
| `req.cookie("theme")` | Retrieves a cookie by name. |
| `req.form()` | Reads submitted form fields. |
| `req.text()` | Reads the request body as UTF-8 text. |

For example, a request to `/request-info/42?page=2` makes the route parameter `id` available as `42` and the query parameter `page` available as `2`.

The `/echo` route demonstrates reading a plain-text request body. For JSON payloads, you can use `req.json::<T>()` with a type that implements `serde::de::DeserializeOwned`.

The example is intended to demonstrate the API. Credential validation, CSRF protection, and production-specific cookie settings must be implemented according to the application's security requirements.

## Conclusion

RustPress Web's session system provides a simple API for managing user-associated data.

With `Session`, `SessionConfig`, `MemoryStore`, `FileStore`, and `SessionStore`, you can implement everything from basic authentication mechanisms to solutions with custom and persistent storage.