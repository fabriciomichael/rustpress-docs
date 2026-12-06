# Autenticação e autorização

O RustPress Web disponibiliza ferramentas de middleware para implementar mecanismos de autenticação e autorização nas aplicações.

A autenticação permite verificar a identidade de um utilizador. A autorização determina quais os recursos a que esse utilizador pode aceder.

O framework disponibiliza dois componentes principais:

- `AuthMiddleware`: para verificar a autenticação.
- `RoleMiddleware`: para controlar o acesso com base nos papéis dos utilizadores.

## 1. Autenticação

O `AuthMiddleware` permite definir uma função responsável por verificar se um pedido pertence a um utilizador autenticado.

A função de verificação recebe uma referência ao objeto `Request` e devolve:

- `Ok(true)`: o utilizador está autenticado.
- `Ok(false)`: o utilizador não está autenticado.
- `Err(error)`: ocorreu um erro durante a verificação.

### Criar um middleware de autenticação

```rust
use rustpress_web::{
    App,
    AuthMiddleware,
    HandlerError,
    session::SessionConfig,
};

let mut app = App::new();

// Ativar sessões.
app.use_sessions(SessionConfig::default())?;

let auth = AuthMiddleware::new(|request| {
    let Some(session) = request.session() else {
        return Ok(false);
    };

    let session = session
        .lock()
        .map_err(|_| {
            HandlerError::new("Não foi possível aceder à sessão.")
        })?;

    Ok(session
        .get::<u64>("user_id")
        .is_some_and(|id| id > 0))
});

app.use_middleware_advanced(move |request| {
    auth.handle(request)
});
```

Neste exemplo, a autenticação é verificada através do identificador do utilizador armazenado na sessão.

A função de verificação pode ser adaptada ao sistema de autenticação utilizado pela aplicação, incluindo bases de dados ou serviços externos.

### Personalizar a resposta de autenticação

Por predefinição, um pedido não autenticado recebe uma resposta HTTP `401 Unauthorized`.

É possível personalizar essa resposta:

```rust
use rustpress_web::{AuthMiddleware, Response};

let auth = AuthMiddleware::new(|request| {
    // Implementar a verificação de autenticação.
    Ok(false)
})
.unauthorized_response(|| {
    Response::redirect("/login")
});
```

Neste exemplo, os utilizadores não autenticados são redirecionados para `/login`.

## 2. Autorização baseada em papéis (RBAC)

O `RoleMiddleware` permite restringir o acesso a determinados recursos de acordo com o papel do utilizador.

Por exemplo, uma aplicação pode definir os seguintes papéis:

- `admin`: administrador.
- `editor`: editor.
- `user`: utilizador comum.

O middleware utiliza os dados da sessão para identificar o utilizador e verificar o seu papel.

### Exigir um papel específico

```rust
use rustpress_web::{
    App,
    RoleMiddleware,
    session::SessionConfig,
};

let mut app = App::new();

// Ativar sessões.
app.use_sessions(SessionConfig::default())?;

let admin = RoleMiddleware::new("admin");

app.use_middleware_advanced(move |request| {
    admin.handle(request)
});
```

Neste exemplo, apenas utilizadores autenticados com o papel `admin` podem continuar a execução.

Para que a verificação funcione, a sessão deve conter:

- `user_id`: identificador numérico do utilizador (`u64`), superior a zero.
- `role`: papel do utilizador, armazenado como `String`.

Estes valores devem ser guardados na sessão depois de o utilizador ser autenticado com sucesso.

### Permitir vários papéis

Também é possível permitir o acesso a utilizadores com diferentes papéis através de `RoleMiddleware::any_of()`.

```rust
let access = RoleMiddleware::any_of([
    "admin",
    "editor",
]);

app.use_middleware_advanced(move |request| {
    access.handle(request)
});
```

Neste exemplo, os utilizadores com o papel `admin` ou `editor` podem aceder aos recursos protegidos.

### Personalizar as respostas de autorização

O `RoleMiddleware` distingue duas situações:

| Situação | Resposta HTTP |
|---|---|
| Utilizador não autenticado ou sessão sem `user_id` válido | `401 Unauthorized` |
| Utilizador autenticado sem um papel permitido | `403 Forbidden` |

As respostas podem ser personalizadas:

```rust
use rustpress_web::{Response, RoleMiddleware};

let admin = RoleMiddleware::new("admin")
    .unauthorized_response(|| {
        Response::redirect("/login")
    })
    .forbidden_response(|| {
        Response::error(
            403,
            "Não tens permissão para aceder a esta página.",
        )
    });
```

## 3. Middleware avançado

O RustPress Web disponibiliza `MiddlewareResult` para controlar o comportamento de um middleware.

Este enum possui três variantes:

| Variante | Comportamento |
|---|---|
| `Next` | Continua a execução da cadeia de middleware. |
| `Respond(Response)` | Interrompe a execução e devolve uma resposta HTTP. |
| `Error(HandlerError)` | Encaminha o erro para o mecanismo central de tratamento de erros. |

Os componentes `AuthMiddleware` e `RoleMiddleware` utilizam este mecanismo.

Também podes criar os teus próprios middlewares avançados:

```rust
use rustpress_web::{
    MiddlewareResult,
    Request,
    Response,
};

fn custom_auth(request: &Request) -> MiddlewareResult {
    if request.header("Authorization").is_some() {
        MiddlewareResult::Next
    } else {
        MiddlewareResult::Respond(
            Response::error(401, "Autenticação necessária.")
        )
    }
}
```

Regista-o na aplicação:

```rust
app.use_middleware_advanced(custom_auth);
```

Este exemplo verifica apenas a presença do cabeçalho `Authorization`. Uma aplicação real deve validar devidamente as credenciais ou o token recebido.

## 4. Integração com sessões

A autenticação e a autorização podem utilizar o sistema de sessões do RustPress Web.

Para ativar a gestão de sessões:

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

app.use_sessions(SessionConfig::default())?;
```

Depois de autenticar um utilizador, a aplicação pode guardar os dados necessários na sessão.

O `RoleMiddleware` espera encontrar os campos `user_id` e `role`, conforme descrito anteriormente.

O objeto `Request` também disponibiliza `regenerate_session()`, que permite regenerar o identificador da sessão, preservando os dados existentes. Esta operação é especialmente útil depois de uma autenticação bem-sucedida.

Para conhecer a configuração, o armazenamento e o ciclo de vida das sessões, consulta o capítulo [Sessões](sessions.md).

## 5. Proteção contra CSRF

O RustPress Web também disponibiliza `CsrfMiddleware` para proteger aplicações contra ataques Cross-Site Request Forgery (CSRF).

Este middleware utiliza sessões para armazenar e validar tokens CSRF.

A implementação e utilização dos tokens são abordadas no capítulo [Proteção CSRF](csrf.md).

## 6. Boas práticas de segurança

Ao implementar autenticação e autorização, considera as seguintes recomendações:

- Nunca confies apenas nos dados enviados pelo cliente.
- Valida as credenciais no servidor.
- Utiliza sessões para manter o estado de autenticação.
- Regenera o identificador da sessão depois de uma autenticação bem-sucedida.
- Verifica as permissões antes de executar operações protegidas.
- Utiliza `RoleMiddleware` para restringir recursos por papel.
- Protege os formulários e pedidos apropriados com CSRF.
- Não exponhas informações internas ou detalhes sensíveis nas respostas de erro.
- Utiliza HTTPS em ambientes de produção.

## Conclusão

O RustPress Web oferece componentes reutilizáveis para implementar autenticação e autorização através de middleware.

Com `AuthMiddleware`, `RoleMiddleware` e `MiddlewareResult`, é possível proteger rotas, controlar permissões e integrar os mecanismos de segurança com o sistema de sessões da aplicação.