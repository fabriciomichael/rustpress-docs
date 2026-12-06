# Primeiros passos

Neste guia vamos criar uma aplicação HTTP simples com **RustPress Web**.

No final, teremos um servidor capaz de responder a pedidos HTTP e disponibilizar diferentes rotas.

## 1. Preparar as dependências

No ficheiro `Cargo.toml`, adiciona:

```toml
[dependencies]
rustpress-web = "0.3.1"
tokio = { version = "1", features = ["macros", "rt-multi-thread", "net"] }
```

O RustPress Web utiliza Hyper para o processamento HTTP e Tokio como runtime assíncrono.

## 2. Criar a aplicação

Abre o ficheiro `src/main.rs` e adiciona:

```rust
use rustpress_web::{App, HandlerError, Request, Response};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    app.get("/", |_req: Request, res: Response| -> Result<Response, HandlerError> {
        Ok(res.html("<h1>Bem-vindo ao RustPress!</h1>"))
    })?;

    app.get("/sobre", |_req: Request, res: Response| -> Result<Response, HandlerError> {
        Ok(res.html("<h1>Sobre o RustPress</h1>"))
    })?;

    println!("Servidor disponível em http://127.0.0.1:3000");

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

## 3. Compreender o código

- `App::new()` cria uma nova aplicação.
- `app.get()` regista uma rota HTTP GET.
- `Request` representa o pedido recebido.
- `Response` permite construir a resposta HTTP.
- `HandlerError` representa um erro produzido durante o processamento de um pedido.
- `res.html()` cria uma resposta com conteúdo HTML.
- `app.listen()` inicia o servidor no endereço indicado.
- `?` permite propagar erros durante o registo das rotas e a execução do servidor.

Os handlers GET recebem um `Request` e um `Response`, devolvendo `Result<Response, HandlerError>`.

## 4. Executar a aplicação

No terminal, executa:

```bash
cargo run
```

O servidor ficará disponível em:

```text
http://127.0.0.1:3000
```

Abre o endereço no navegador para visualizar a página inicial.

Também podes testar a segunda rota:

```text
http://127.0.0.1:3000/sobre
```

O endereço `127.0.0.1` permite aceder ao servidor localmente, enquanto `3000` identifica a porta utilizada pela aplicação.

## 5. Verificar o projeto

Para verificar se o projeto compila corretamente:

```bash
cargo check
```

## Próximos passos

Agora que tens uma aplicação básica, podes explorar:

- [App e Routing](app-routing.md)
- [Handlers e Responses](handlers-responses.md)
- [Middleware](middleware.md)
- [Templates](templates.md)