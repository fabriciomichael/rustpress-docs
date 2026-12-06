# WebSockets

O RustPress Web suporta WebSockets para permitir comunicação bidirecional em tempo real entre o servidor e os clientes.

Ao contrário dos pedidos HTTP tradicionais, uma ligação WebSocket permanece aberta, permitindo que ambas as partes enviem e recebam mensagens através da mesma conexão.

Esta funcionalidade é útil para aplicações de chat, notificações em tempo real, dashboards e outras funcionalidades interativas.

## 1. Criar uma rota WebSocket

Para registar uma rota WebSocket, utiliza `App::ws()`.

```rust
use rustpress_web::{App, Request, WebSocket};

let mut app = App::new();

app.ws(
    "/ws",
    |_request: Request, websocket: WebSocket| async move {
        // Comunicação WebSocket.
    },
)?;
```

O método recebe:

- O caminho da rota.
- Uma função que recebe o pedido HTTP e a ligação WebSocket.

O handler é assíncrono e é executado depois de a ligação WebSocket ser estabelecida.

## 2. Receber mensagens

O método `WebSocket::recv()` permite receber a próxima mensagem enviada pelo cliente.

```rust
use rustpress_web::{App, Message, Request, WebSocket};

let mut app = App::new();

app.ws(
    "/ws",
    |_request: Request, mut websocket: WebSocket| async move {
        loop {
            match websocket.recv().await {
                Ok(Some(Message::Text(text))) => {
                    println!("Mensagem recebida: {text}");
                }

                Ok(Some(Message::Close)) => {
                    break;
                }

                Ok(None) => {
                    break;
                }

                Ok(Some(_)) => {}

                Err(error) => {
                    eprintln!("Erro WebSocket: {error}");
                    break;
                }
            }
        }
    },
)?;
```

`recv()` devolve um `Result<Option<Message>, WebSocketError>`:

- `Ok(Some(message))`: uma mensagem foi recebida.
- `Ok(None)`: a ligação foi encerrada.
- `Err(error)`: ocorreu um erro durante a comunicação.

## 3. Enviar mensagens

Utiliza `WebSocket::send()` para enviar mensagens ao cliente.

```rust
websocket
    .send(Message::Text("Olá do RustPress!".to_string()))
    .await?;
```

O método recebe uma variante de `Message` e devolve um resultado assíncrono.

## 4. Tipos de mensagens

O RustPress Web disponibiliza o enum `Message` com os seguintes tipos:

| Variante | Descrição |
|---|---|
| `Message::Text(String)` | Mensagem de texto UTF-8. |
| `Message::Binary(Vec<u8>)` | Mensagem binária. |
| `Message::Ping(Vec<u8>)` | Mensagem de controlo Ping. |
| `Message::Pong(Vec<u8>)` | Mensagem de controlo Pong. |
| `Message::Close` | Encerramento da ligação. |

Estes tipos permitem trabalhar com mensagens de texto, dados binários e mensagens de controlo do protocolo WebSocket.

## 5. Exemplo prático: servidor Echo

Um servidor Echo recebe uma mensagem e devolve o mesmo conteúdo ao cliente.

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
                            eprintln!("Erro ao encerrar WebSocket: {error}");
                        }

                        break;
                    }

                    Ok(None) => {
                        break;
                    }

                    Ok(Some(_)) => {}

                    Err(error) => {
                        eprintln!("Erro WebSocket: {error}");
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

Neste exemplo:

1. A aplicação regista a rota `/ws`.
2. O servidor recebe mensagens de texto.
3. Cada mensagem recebida é enviada novamente ao cliente.
4. A ligação é encerrada quando o cliente envia uma mensagem de fecho ou quando ocorre um erro.

Guarda este exemplo em `examples/websocket.rs` para o manter separado do código principal da aplicação.

## 6. Encerrar uma ligação

O método `WebSocket::close()` permite encerrar a ligação de forma controlada.

```rust
if let Err(error) = websocket.close().await {
    eprintln!("Erro ao encerrar ligação: {error}");
}
```

O método devolve `Result<(), WebSocketError>`.

Também podes identificar uma mensagem de encerramento através de `Message::Close` quando recebes mensagens com `recv()`.

## 7. Tratamento de erros

As operações WebSocket podem falhar durante o envio, a receção ou o encerramento da ligação.

O tipo `WebSocketError` representa os erros da comunicação WebSocket.

É recomendável tratar estes erros para evitar que problemas numa ligação interrompam o funcionamento da aplicação.

```rust
match websocket.recv().await {
    Ok(Some(message)) => {
        println!("Mensagem recebida: {message:?}");
    }

    Ok(None) => {
        println!("Ligação encerrada.");
    }

    Err(error) => {
        eprintln!("Erro de comunicação: {error}");
    }
}
```

## 8. Utilizar WebSockets no cliente

No navegador, podes estabelecer uma ligação ao servidor utilizando a API JavaScript `WebSocket`.

```javascript
const socket = new WebSocket("ws://127.0.0.1:3000/ws");

socket.addEventListener("open", () => {
    console.log("Ligação estabelecida.");

    socket.send("Olá do navegador!");
});

socket.addEventListener("message", (event) => {
    console.log("Mensagem recebida:", event.data);
});

socket.addEventListener("close", () => {
    console.log("Ligação encerrada.");
});

socket.addEventListener("error", (error) => {
    console.error("Erro WebSocket:", error);
});
```

Quando a aplicação utiliza HTTPS, deve utilizar-se `wss://` para estabelecer uma ligação WebSocket segura.

## Resumo

| API | Descrição |
|---|---|
| `App::ws()` | Regista uma rota WebSocket. |
| `WebSocket` | Representa uma ligação ativa. |
| `WebSocket::recv()` | Recebe a próxima mensagem. |
| `WebSocket::send()` | Envia uma mensagem. |
| `WebSocket::close()` | Encerra a ligação. |
| `Message` | Representa os tipos de mensagens. |
| `WebSocketError` | Representa erros de comunicação. |

Com o suporte WebSocket, o RustPress Web permite desenvolver aplicações que necessitam de comunicação bidirecional e funcionalidades em tempo real.