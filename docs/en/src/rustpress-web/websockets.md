# WebSockets

RustPress Web supports WebSockets for real-time, bidirectional communication between the server and clients.

Unlike traditional HTTP requests, a WebSocket connection remains open, allowing both parties to send and receive messages through the same connection.

This feature is useful for chat applications, real-time notifications, dashboards, and other interactive features.

## 1. Creating a WebSocket route

To register a WebSocket route, use `App::ws()`.

```rust
use rustpress_web::{App, Request, WebSocket};

let mut app = App::new();

app.ws(
    "/ws",
    |_request: Request, websocket: WebSocket| async move {
        // WebSocket communication.
    },
)?;
```

The method accepts:

- The route path.
- A handler that receives the HTTP request and the WebSocket connection.

The handler is asynchronous and runs after the WebSocket connection has been established.

## 2. Receiving messages

The `WebSocket::recv()` method allows you to receive the next message sent by the client.

```rust
use rustpress_web::{App, Message, Request, WebSocket};

let mut app = App::new();

app.ws(
    "/ws",
    |_request: Request, mut websocket: WebSocket| async move {
        loop {
            match websocket.recv().await {
                Ok(Some(Message::Text(text))) => {
                    println!("Received message: {text}");
                }

                Ok(Some(Message::Close)) => {
                    break;
                }

                Ok(None) => {
                    break;
                }

                Ok(Some(_)) => {}

                Err(error) => {
                    eprintln!("WebSocket error: {error}");
                    break;
                }
            }
        }
    },
)?;
```

`recv()` returns a `Result<Option<Message>, WebSocketError>`:

- `Ok(Some(message))`: a message was received.
- `Ok(None)`: the connection was closed.
- `Err(error)`: an error occurred during communication.

## 3. Sending messages

Use `WebSocket::send()` to send messages to the client.

```rust
websocket
    .send(Message::Text("Hello from RustPress!".to_string()))
    .await?;
```

The method accepts a `Message` variant and returns an asynchronous result.

## 4. Message types

RustPress Web provides the `Message` enum with the following variants:

| Variant | Description |
|---|---|
| `Message::Text(String)` | UTF-8 text message. |
| `Message::Binary(Vec<u8>)` | Binary message. |
| `Message::Ping(Vec<u8>)` | Ping control message. |
| `Message::Pong(Vec<u8>)` | Pong control message. |
| `Message::Close` | Connection closure. |

These types allow you to work with text messages, binary data, and WebSocket protocol control messages.

## 5. Practical example: Echo server

An Echo server receives a message and sends the same content back to the client.

```rust
use rustpress_web::{App, Message, Request, WebSocket};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.ws(
        "/ws",
        |_request: Request, mut websocket: WebSocket| async move {
            loop {
                match websocket.recv().await {
                    Ok(Some(Message::Text(text))) => {
                        if websocket.send(Message::Text(text)).await.is_err() {
                            break;
                        }
                    }

                    Ok(Some(Message::Close)) => {
                        if let Err(error) = websocket.close().await {
                            eprintln!("Error closing WebSocket: {error}");
                        }

                        break;
                    }

                    Ok(None) => {
                        break;
                    }

                    Ok(Some(_)) => {}

                    Err(error) => {
                        eprintln!("WebSocket error: {error}");
                        break;
                    }
                }
            }
        },
    )?;

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

In this example:

1. The application registers the `/ws` route.
2. The server receives text messages.
3. Each received message is sent back to the client.
4. The connection is closed when the client sends a close message or an error occurs.

Save this example as `examples/websocket.rs` to keep it separate from the application's main code.

## 6. Closing a connection

The `WebSocket::close()` method allows you to close a connection gracefully.

```rust
if let Err(error) = websocket.close().await {
    eprintln!("Error closing connection: {error}");
}
```

The method returns `Result<(), WebSocketError>`.

You can also identify a close message through `Message::Close` when receiving messages with `recv()`.

## 7. Error handling

WebSocket operations can fail while sending, receiving, or closing a connection.

The `WebSocketError` type represents WebSocket communication errors.

It is recommended to handle these errors to prevent problems with one connection from disrupting the application's operation.

```rust
match websocket.recv().await {
    Ok(Some(message)) => {
        println!("Received message: {message:?}");
    }

    Ok(None) => {
        println!("Connection closed.");
    }

    Err(error) => {
        eprintln!("Communication error: {error}");
    }
}
```

## 8. Using WebSockets on the client

In the browser, you can establish a connection to the server using the JavaScript `WebSocket` API.

```javascript
const socket = new WebSocket("ws://127.0.0.1:3000/ws");

socket.addEventListener("open", () => {
    console.log("Connection established.");

    socket.send("Hello from the browser!");
});

socket.addEventListener("message", (event) => {
    console.log("Received message:", event.data);
});

socket.addEventListener("close", () => {
    console.log("Connection closed.");
});

socket.addEventListener("error", (error) => {
    console.error("WebSocket error:", error);
});
```

When the application uses HTTPS, use `wss://` to establish a secure WebSocket connection.

## Summary

| API | Description |
|---|---|
| `App::ws()` | Registers a WebSocket route. |
| `WebSocket` | Represents an active connection. |
| `WebSocket::recv()` | Receives the next message. |
| `WebSocket::send()` | Sends a message. |
| `WebSocket::close()` | Closes the connection. |
| `Message` | Represents message types. |
| `WebSocketError` | Represents communication errors. |

With WebSocket support, RustPress Web enables the development of applications that require bidirectional communication and real-time features.