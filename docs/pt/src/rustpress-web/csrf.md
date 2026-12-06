# Proteção CSRF

O RustPress Web inclui um middleware para proteger aplicações contra ataques **Cross-Site Request Forgery (CSRF)**.

Um ataque CSRF ocorre quando um utilizador autenticado é levado a executar uma ação indesejada numa aplicação onde já possui uma sessão ativa.

O `CsrfMiddleware` protege as operações que modificam dados, validando um token associado à sessão do utilizador.

## 1. Configuração

A proteção CSRF depende do sistema de sessões. Por isso, ativa primeiro as sessões da aplicação.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    session::SessionConfig,
};

let mut app = App::new();

// Ativar sessões.
app.use_sessions(SessionConfig::default())?;

// Criar o middleware CSRF.
let csrf = CsrfMiddleware::new();

// Registar a proteção globalmente.
app.use_middleware_advanced(move |request| {
    csrf.handle(request)
});
```

O middleware pode ser registado globalmente na aplicação ou num grupo de rotas.

## 2. Como funciona

O `CsrfMiddleware` distingue os métodos HTTP seguros dos métodos que exigem validação.

### Métodos seguros

Os seguintes métodos não exigem a apresentação de um token:

- `GET`
- `HEAD`
- `OPTIONS`
- `TRACE`

Quando existe uma sessão, o middleware gera automaticamente um token CSRF caso ainda não exista um associado à sessão.

### Métodos que exigem validação

Os restantes métodos, incluindo `POST`, `PUT`, `PATCH` e `DELETE`, exigem um token válido.

O middleware procura o token pela seguinte ordem:

1. Cabeçalho HTTP `X-CSRF-Token`.
2. Campo de formulário `_csrf`, caso o cabeçalho não esteja presente.

Se a sessão não existir, o token estiver ausente ou for inválido, o middleware devolve uma resposta HTTP `403 Forbidden`.

A comparação dos tokens é realizada em tempo constante para reduzir a possibilidade de ataques baseados na medição do tempo de comparação.

## 3. Obter o token CSRF

A classe `CsrfMiddleware` disponibiliza o método `token()` para obter o token associado à sessão atual.

```rust
use rustpress_web::{
    CsrfMiddleware,
    HandlerError,
    Request,
    Response,
};

fn show_form(request: &Request) -> Result<Response, HandlerError> {
    let csrf = CsrfMiddleware::new();

    let token = csrf
        .token(request)?
        .ok_or_else(|| {
            HandlerError::with_status(
                500,
                "Não foi possível obter o token CSRF."
            )
        })?;

    let html = format!(
        r#"
        <form method="POST" action="/profile">
            <input
                type="hidden"
                name="_csrf"
                value="{token}"
            >

            <button type="submit">
                Guardar alterações
            </button>
        </form>
        "#
    );

    Ok(Response::html(html))
}
```

O método `token()` devolve `Result<Option<String>, HandlerError>`:

- `Some(token)` quando existe um token associado à sessão.
- `None` quando não existe uma sessão ou um token associado.
- `Err(error)` quando ocorre um erro ao aceder à sessão.

**Nota:** o método `token()` apenas recupera um token existente. Não o gera. Para que o token seja criado automaticamente, o middleware deve processar previamente um pedido seguro, como `GET`, com uma sessão ativa.

Neste exemplo, o formulário inclui o token num campo oculto chamado `_csrf`.

## 4. Enviar o token através de um formulário

Os formulários HTML devem incluir o token CSRF em cada operação que modifica dados.

```html
<form method="POST" action="/profile">
    <input
        type="hidden"
        name="_csrf"
        value="TOKEN_CSRF"
    >

    <input
        type="text"
        name="username"
        placeholder="Nome de utilizador"
    >

    <button type="submit">
        Guardar
    </button>
</form>
```

Substitui `TOKEN_CSRF` pelo token obtido através de `CsrfMiddleware::token()`.

O middleware procura automaticamente o campo `_csrf` no formulário.

## 5. Enviar o token através de um cabeçalho HTTP

Quando utilizas JavaScript para realizar pedidos HTTP, podes enviar o token através do cabeçalho `X-CSRF-Token`.

```javascript
fetch("/profile", {
    method: "POST",
    headers: {
        "Content-Type": "application/json",
        "X-CSRF-Token": csrfToken
    },
    body: JSON.stringify({
        username: "novo_utilizador"
    })
});
```

O valor de `csrfToken` deve corresponder ao token associado à sessão do utilizador.

## 6. Personalizar a resposta de erro

Por predefinição, quando um token está ausente ou é inválido, o middleware devolve uma resposta HTTP `403 Forbidden`.

Podes personalizar essa resposta através de `forbidden_response()`.

```rust
use rustpress_web::{CsrfMiddleware, Response};

let csrf = CsrfMiddleware::new()
    .forbidden_response(|| {
        Response::error(
            403,
            "A validação de segurança falhou."
        )
    });
```

A função fornecida é executada sempre que o middleware precisa de devolver uma resposta de acesso proibido.

## 7. Registo num grupo de rotas

Também podes limitar a proteção CSRF a um grupo específico de rotas.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    session::SessionConfig,
};

let mut app = App::new();

// Ativar sessões antes de utilizar o middleware CSRF.
app.use_sessions(SessionConfig::default())?;

app.group("/admin", |group| {
    let csrf = CsrfMiddleware::new();

    group.use_middleware_advanced(move |request| {
        csrf.handle(request)
    });

    Ok(())
})?;
```

Neste exemplo, a proteção CSRF é aplicada às rotas do grupo `/admin`.

As sessões devem ser ativadas na aplicação antes de utilizar este middleware.

## 8. Boas práticas

Para utilizar a proteção CSRF corretamente:

- Ativa as sessões antes de registar o middleware CSRF.
- Protege todas as operações que modificam dados.
- Inclui o token em todos os formulários que enviam pedidos não seguros.
- Envia o token através de `X-CSRF-Token` nos pedidos JavaScript.
- Não coloques tokens CSRF em URLs.
- Não partilhes tokens entre utilizadores ou sessões.
- Mantém os cookies de sessão configurados adequadamente, incluindo `HttpOnly`, `Secure` e `SameSite`, conforme o ambiente de execução.

A proteção CSRF deve fazer parte de uma estratégia de segurança mais abrangente, juntamente com autenticação, autorização e uma configuração adequada das sessões.

## Resumo

O `CsrfMiddleware` disponibiliza as seguintes funcionalidades:

| Funcionalidade | Descrição |
|---|---|
| `CsrfMiddleware::new()` | Cria o middleware CSRF. |
| `token(request)` | Obtém o token associado à sessão. |
| `handle(request)` | Valida os pedidos HTTP. |
| `forbidden_response()` | Personaliza a resposta HTTP 403. |

Com este middleware, o RustPress Web facilita a proteção das aplicações contra pedidos não autorizados que tentam utilizar sessões autenticadas.