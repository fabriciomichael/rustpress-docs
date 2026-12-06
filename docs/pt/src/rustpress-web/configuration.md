# Configuração

O RustPress Web permite configurar o comportamento da aplicação diretamente através da estrutura `App`. É possível definir o endereço do servidor, adicionar middleware, configurar sessões, ativar uploads, disponibilizar ficheiros estáticos, definir níveis de registo e personalizar o tratamento de erros.

## 1. Criar a aplicação

A configuração começa com `App::new()`:

```rust
use rustpress_web::App;

let mut app = App::new();
```

A partir desta instância, podemos registar rotas e configurar as funcionalidades da aplicação.

## 2. Configurar o endereço do servidor

O método `listen()` inicia o servidor HTTP no endereço indicado:

```rust
app.listen("127.0.0.1:3000").await?;
```

Neste exemplo:

- `127.0.0.1` disponibiliza o servidor apenas na interface local.
- `3000` é a porta utilizada.

Para disponibilizar o servidor noutras interfaces de rede, pode utilizar-se um endereço como `0.0.0.0:3000`, tendo em conta as configurações de rede e segurança do ambiente.

Também é possível iniciar a aplicação com um `TcpListener` previamente criado através de `serve_listener()`.

## 3. Configurar o nível de registo

O RustPress Web disponibiliza quatro níveis de registo:

| Nível | Descrição |
|---|---|
| `Debug` | Mensagens detalhadas para diagnóstico. |
| `Info` | Informações gerais da aplicação. |
| `Warn` | Situações inesperadas. |
| `Error` | Erros que exigem atenção. |

O nível mínimo pode ser definido com `set_log_level()`:

```rust
use rustpress_web::{App, Level};

let mut app = App::new();

app.set_log_level(Level::Debug);
```

Por predefinição, o nível é `Info`. Os níveis configurados permitem apresentar mensagens com a mesma prioridade ou superior.

## 4. Configurar sessões

As sessões podem ser ativadas através de `SessionConfig` e `App::use_sessions()`.

```rust
use rustpress_web::{App, session::SessionConfig};

let mut app = App::new();

let config = SessionConfig::default();

app.use_sessions(config)?;
```

A configuração predefinida inclui:

| Propriedade | Valor predefinido |
|---|---|
| `cookie_name` | `rustpress_session` |
| `path` | `/` |
| `domain` | `None` |
| `max_age` | `3600` segundos |
| `http_only` | `true` |
| `secure` | `false` |
| `same_site` | `Lax` |

Também podes personalizar as propriedades:

```rust
use rustpress_web::{
    App,
    session::{SameSite, SessionConfig},
};

let mut app = App::new();

let config = SessionConfig {
    cookie_name: "minha_sessao".to_string(),
    max_age: 7200,
    secure: true,
    same_site: SameSite::Lax,
    ..SessionConfig::default()
};

app.use_sessions(config)?;
```

**Importante:**

- Em produção, quando a aplicação utiliza HTTPS, ativa `secure: true`.
- A opção `SameSite::None` exige `secure: true`.
- A opção `http_only` impede que o JavaScript do navegador aceda diretamente ao cookie.

O RustPress Web utiliza armazenamento em memória por predefinição. Para utilizar um armazenamento personalizado, existe o método `use_session_store()`, que permite fornecer uma implementação de `SessionStore`.

## 5. Configurar uploads

O processamento de ficheiros `multipart/form-data` pode ser ativado com `UploadConfig`.

```rust
use rustpress_web::{App, upload::UploadConfig};

let mut app = App::new();

let config = UploadConfig::new("storage/uploads");

app.use_uploads(config)?;
```

É possível personalizar os limites:

```rust
let config = UploadConfig::new("storage/uploads")
    .with_max_total_size(50 * 1024 * 1024)
    .with_max_file_size(20 * 1024 * 1024)
    .with_max_files(10)
    .with_max_fields(40)
    .with_max_field_size(128 * 1024);

app.use_uploads(config)?;
```

Os valores utilizados no exemplo representam:

- Tamanho máximo do pedido: 50 MiB.
- Tamanho máximo de cada ficheiro: 20 MiB.
- Número máximo de ficheiros: 10.
- Número máximo de campos: 40.
- Tamanho máximo de cada campo de texto: 128 KiB.

### Limites predefinidos

| Opção | Valor |
|---|---:|
| Pedido completo | 25 MiB |
| Cada ficheiro | 10 MiB |
| Ficheiros por pedido | 5 |
| Campos por pedido | 32 |
| Cada campo de texto | 64 KiB |

Os ficheiros recebidos são guardados com nomes gerados pelo framework. Os nomes originais são disponibilizados apenas como metadados.

**Recomendações de segurança:**

- Não confies exclusivamente na extensão ou no tipo MIME enviado pelo cliente.
- Valida o conteúdo dos ficheiros recebidos.
- Define limites adequados ao tipo de aplicação.
- Evita disponibilizar publicamente ficheiros que contenham informação privada.

## 6. Disponibilizar ficheiros estáticos

O método `static_files()` permite disponibilizar ficheiros de um diretório através de um prefixo URL.

```rust
app.static_files("/public", "public");
```

Com esta configuração, os ficheiros existentes no diretório `public` ficam acessíveis através do prefixo `/public`.

Por exemplo:

```text
public/
├── css/
│   └── style.css
├── js/
│   └── app.js
└── images/
    └── logo.png
```

Os recursos podem ser solicitados através dos seguintes endereços:

```text
/public/css/style.css
/public/js/app.js
/public/images/logo.png
```

O RustPress Web suporta pedidos `GET` e `HEAD` para estes recursos e determina o tipo MIME com base na extensão do ficheiro.

O mecanismo também inclui verificações para impedir o acesso a ficheiros fora do diretório configurado, incluindo tentativas de path traversal.

## 7. Configurar middleware global

O método `use_middleware()` permite adicionar middleware à aplicação.

```rust
app.use_middleware(|request| {
    println!("Pedido recebido: {}", request.path());
    None
});
```

Este middleware devolve `None`, permitindo que o processamento continue normalmente.

Se devolver `Some(response)`, a resposta é enviada imediatamente e o processamento da rota é interrompido.

Para um controlo mais avançado, existe também `use_middleware_advanced()`, que utiliza `MiddlewareResult`.

Esta enumeração disponibiliza três resultados:

| Resultado | Comportamento |
|---|---|
| `Next` | Continua o processamento. |
| `Respond(response)` | Interrompe o processamento e devolve uma resposta. |
| `Error(error)` | Encaminha o erro para o mecanismo central de tratamento de erros. |

## 8. Personalizar o tratamento de erros

É possível definir um handler global para erros devolvidos pelos handlers das rotas:

```rust
use rustpress_web::{App, Response};

let mut app = App::new();

app.set_error_handler(|error, _context| {
    eprintln!("Erro na aplicação: {error}");

    Response::error(
        error.status(),
        "Ocorreu um erro durante o processamento do pedido.",
    )
});
```

O callback recebe:

- `error`: referência ao `HandlerError` produzido.
- `_context`: referência ao `RequestContext`, com informações sobre o pedido.

Este mecanismo permite centralizar a resposta a erros provenientes dos handlers e preservar o código HTTP associado ao erro original.

## 9. Exemplo de configuração completa

O exemplo seguinte reúne várias opções de configuração numa única aplicação:

```rust
use rustpress_web::{
    App, Level, Request, Response,
    session::SessionConfig,
    upload::UploadConfig,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error + Send + Sync>> {
    let mut app = App::new();

    // Nível de registo
    app.set_log_level(Level::Debug);

    // Sessões
    app.use_sessions(SessionConfig::default())?;

    // Uploads
    app.use_uploads(
        UploadConfig::new("storage/uploads")
    )?;

    // Ficheiros estáticos
    app.static_files("/public", "public");

    // Rota inicial
    app.get("/", |_req: Request, res: Response| {
        Ok(res.html("<h1>RustPress Web</h1>"))
    })?;

    println!("Servidor disponível em http://127.0.0.1:3000");

    app.listen("127.0.0.1:3000").await?;

    Ok(())
}
```

## 10. Próximos passos

Depois de compreenderes as opções de configuração, podes aprofundar os principais componentes do framework:

- [App e Routing](app-routing.md)
- [Handlers e Responses](handlers-responses.md)
- [Middleware](middleware.md)
- [Sessões](sessions.md)
- [Uploads](uploads.md)
- [Ficheiros estáticos](static-files.md)