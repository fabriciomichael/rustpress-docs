# Middleware

O middleware permite executar lógica antes de um handler. É útil para registar pedidos HTTP, verificar autenticação, controlar permissões, validar tokens CSRF e aplicar outras regras comuns às rotas.

O RustPress Web disponibiliza duas formas de registar middleware:

- **Middleware simples:** devolve `None` para continuar ou `Some(Response)` para interromper a execução.
- **Middleware avançado:** utiliza `MiddlewareResult` para continuar, devolver uma resposta ou encaminhar um erro.

## 1. Middleware simples

Utiliza `App::use_middleware` para registar um middleware global.

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();

app.use_middleware(|request: &Request| {
    println!("{} {}", request.method(), request.path());

    None
});
```

O middleware recebe uma referência ao pedido HTTP (`&Request`).

O resultado determina o comportamento:

| Resultado | Comportamento |
|---|---|
| `None` | Continua a execução. |
| `Some(response)` | Devolve a resposta e interrompe o processamento. |

### Interromper um pedido

```rust
app.use_middleware(|request: &Request| {
    if request.path() == "/bloqueado" {
        return Some(Response::error(
            403,
            "Acesso não permitido.",
        ));
    }

    None
});
```

Neste exemplo, os pedidos para `/bloqueado` recebem uma resposta HTTP 403.

## 2. Middleware avançado

Para ter maior controlo sobre a execução, utiliza `App::use_middleware_advanced`.

Este método recebe uma função que devolve `MiddlewareResult`.

A enumeração disponibiliza três variantes:

| Variante | Descrição |
|---|---|
| `MiddlewareResult::Next` | Continua a cadeia de middleware. |
| `MiddlewareResult::Respond(response)` | Devolve uma resposta imediatamente. |
| `MiddlewareResult::Error(error)` | Encaminha um erro para o tratamento centralizado. |

### Exemplo

```rust
use rustpress_web::{
    App,
    MiddlewareResult,
    Request,
    Response,
};

let mut app = App::new();

app.use_middleware_advanced(|request: &Request| {
    println!(
        "[RustPress] {} {}",
        request.method(),
        request.path()
    );

    MiddlewareResult::Next
});
```

### Devolver uma resposta

```rust
app.use_middleware_advanced(|request: &Request| {
    if request.path() == "/privado" {
        return MiddlewareResult::Respond(
            Response::error(403, "Acesso proibido.")
        );
    }

    MiddlewareResult::Next
});
```

### Encaminhar um erro

```rust
use rustpress_web::{
    App,
    HandlerError,
    MiddlewareResult,
    Request,
};

let mut app = App::new();

app.use_middleware_advanced(|_request: &Request| {
    MiddlewareResult::Error(
        HandlerError::new("Falha durante o processamento.")
    )
});
```

Os erros encaminhados são tratados pelo mecanismo de erros do RustPress Web. Podes configurar um handler global com `App::set_error_handler`.

Consulta o capítulo [Handlers e Responses](handlers-responses.md) para mais informações.

## 3. Middleware global

Um middleware global é registado diretamente na instância `App` e aplica-se aos pedidos processados pela aplicação.

```rust
let mut app = App::new();

app.use_middleware(|request: &Request| {
    println!("Pedido recebido: {}", request.path());
    None
});
```

Podes registar vários middlewares globais. Eles são executados pela ordem em que foram adicionados.

## 4. Middleware em grupos de rotas

Também podes aplicar middleware apenas às rotas de um grupo, utilizando `RouteGroup`.

```rust
let mut app = App::new();

app.group("/admin", |group| {
    group.use_middleware(|request: &Request| {
        println!("Área administrativa: {}", request.path());
        None
    });

    group.get("/", |_request, response| {
        Ok(response.html("<h1>Administração</h1>"))
    })?;

    group.get("/utilizadores", |_request, response| {
        Ok(response.html("<h1>Utilizadores</h1>"))
    })?;

    Ok(())
})?;
```

Neste exemplo, o middleware é aplicado às rotas registadas no grupo `/admin`.

### Middleware avançado em grupos

Também podes utilizar `use_middleware_advanced`:

```rust
app.group("/api", |group| {
    group.use_middleware_advanced(|_request: &Request| {
        MiddlewareResult::Next
    });

    group.get("/status", |_request, response| {
        Ok(response.json(
            r#"{"status":"ok"}"#
        ))
    })?;

    Ok(())
})?;
```

### Grupos aninhados

Os grupos podem conter outros grupos. Os middlewares dos grupos exteriores são executados antes dos middlewares dos grupos interiores.

```rust
app.group("/admin", |admin| {
    admin.use_middleware(|_request| {
        println!("Middleware administrativo");
        None
    });

    admin.group("/users", |users| {
        users.use_middleware(|_request| {
            println!("Middleware dos utilizadores");
            None
        });

        users.get("/", |_request, response| {
            Ok(response.send("Lista de utilizadores"))
        })?;

        Ok(())
    })?;

    Ok(())
})?;
```

### Ordem de execução

De forma geral, a execução segue esta ordem:

1. Middlewares globais.
2. Middlewares dos grupos exteriores.
3. Middlewares dos grupos interiores.
4. Handler da rota.

Um middleware que devolva uma resposta ou um erro interrompe a execução normal da cadeia.

## 5. Middleware de autenticação

O RustPress Web disponibiliza `AuthMiddleware` para verificar se um pedido pertence a um utilizador autenticado.

O middleware recebe uma função de verificação:

```rust
use rustpress_web::{
    App,
    AuthMiddleware,
    MiddlewareResult,
    Request,
    Response,
};

let mut app = App::new();

let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
});
```

A função devolve:

- `Ok(true)` quando o utilizador está autenticado.
- `Ok(false)` quando o utilizador não está autenticado.
- `Err(error)` quando ocorre um erro durante a verificação.

Para integrar o resultado na cadeia de middleware, utiliza `handle`:

```rust
let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
});

app.use_middleware_advanced(move |request: &Request| {
    auth.handle(request)
});
```

Por predefinição, um utilizador não autenticado recebe uma resposta HTTP 401.

### Personalizar a resposta

Podes personalizar a resposta apresentada quando a autenticação falha:

```rust
let auth = AuthMiddleware::new(|request: &Request| {
    Ok(request.session().is_some())
})
.unauthorized_response(|| {
    Response::redirect("/login")
});

app.use_middleware_advanced(move |request: &Request| {
    auth.handle(request)
});
```

Neste caso, os utilizadores não autenticados são redirecionados para `/login`.

> **Nota:** `AuthMiddleware` não implementa um sistema de login por si só. A função fornecida a `AuthMiddleware::new` define como a aplicação verifica a identidade do utilizador.

## 6. Middleware de autorização por funções (RBAC)

`RoleMiddleware` permite restringir o acesso a determinadas funções de utilizador (*roles*).

Este middleware utiliza os dados da sessão e espera encontrar:

- `user_id`: um identificador de utilizador do tipo `u64`, superior a zero.
- `role`: a função do utilizador, armazenada como `String`.

### Permitir uma função

```rust
use rustpress_web::{
    App,
    MiddlewareResult,
    Request,
    RoleMiddleware,
};

let mut app = App::new();

let admin = RoleMiddleware::new("admin");

app.use_middleware_advanced(move |request: &Request| {
    admin.handle(request)
});
```

### Permitir várias funções

Utiliza `RoleMiddleware::any_of` para permitir qualquer uma das funções indicadas:

```rust
let access = RoleMiddleware::any_of([
    "admin",
    "professor",
]);

app.use_middleware_advanced(move |request: &Request| {
    access.handle(request)
});
```

### Respostas de autorização

O comportamento predefinido é:

| Situação | Resposta HTTP |
|---|---:|
| Sessão inexistente ou utilizador não identificado | 401 Unauthorized |
| Utilizador sem função ou com função não permitida | 403 Forbidden |
| Função permitida | Continua a execução |

Podes personalizar as respostas com:

- `unauthorized_response(...)`
- `forbidden_response(...)`

Por exemplo:

```rust
let admin = RoleMiddleware::new("admin")
    .unauthorized_response(|| {
        Response::redirect("/login")
    })
    .forbidden_response(|| {
        Response::error(403, "Apenas administradores.")
    });
```

**Importante:** `RoleMiddleware` verifica os dados da sessão, mas não cria utilizadores, sessões ou funções. A aplicação é responsável por guardar corretamente esses dados.

## 7. Proteção CSRF

O RustPress Web disponibiliza `CsrfMiddleware` para proteger pedidos contra ataques de Cross-Site Request Forgery (CSRF).

O middleware utiliza a sessão para armazenar um token CSRF.

```rust
use rustpress_web::{
    App,
    CsrfMiddleware,
    Request,
};

let mut app = App::new();

let csrf = CsrfMiddleware::new();

app.use_middleware_advanced(move |request: &Request| {
    csrf.handle(request)
});
```

A aplicação deve ter sessões ativadas para utilizar esta proteção:

```rust
use rustpress_web::{
    App,
    session::SessionConfig,
};

let mut app = App::new();

let _ = app.use_sessions(SessionConfig::default());
```

### Como funciona

O middleware distingue os métodos HTTP seguros dos restantes.

| Métodos | Comportamento |
|---|---|
| GET, HEAD, OPTIONS, TRACE | Não exigem validação do token. |
| POST, PUT, PATCH, DELETE e outros métodos | Exigem um token CSRF válido. |

Quando recebe um pedido seguro e existe uma sessão, o middleware gera um token se ainda não existir.

Nos pedidos que exigem validação, procura o token nesta ordem:

1. Cabeçalho HTTP `X-CSRF-Token`.
2. Campo de formulário `_csrf`, caso o cabeçalho não esteja presente.

O token é comparado com o valor guardado na sessão. Se estiver ausente ou for inválido, o middleware devolve HTTP 403.

### Obter o token

Utiliza `CsrfMiddleware::token` para obter o token associado ao pedido:

```rust
let csrf = CsrfMiddleware::new();

let token = csrf.token(&request)?;
```

O método devolve `Result<Option<String>, HandlerError>`:

- `Some(token)` quando existe um token na sessão.
- `None` quando não existe sessão ou token.
- Um erro quando ocorre uma falha ao aceder à sessão.

A aplicação pode disponibilizar esse token ao formulário ou ao código cliente.

### Enviar o token no cabeçalho

Para pedidos enviados por JavaScript, utiliza o cabeçalho `X-CSRF-Token`:

```javascript
fetch("/perfil", {
    method: "POST",
    headers: {
        "Content-Type": "application/json",
        "X-CSRF-Token": csrfToken
    },
    body: JSON.stringify({
        nome: "Maria"
    })
});
```

`csrfToken` representa o token obtido a partir da sessão e disponibilizado pela aplicação ao cliente.

### Enviar o token num formulário

Em formulários HTML, utiliza o campo `_csrf`:

```html
<form action="/perfil" method="POST">
    <input
        type="hidden"
        name="_csrf"
        value="{{ csrf_token }}"
    >

    <button type="submit">Guardar</button>
</form>
```

Neste exemplo, `csrf_token` é uma variável ilustrativa que a aplicação deve fornecer ao formulário.

### Personalizar a resposta

```rust
let csrf = CsrfMiddleware::new()
    .forbidden_response(|| {
        Response::error(
            403,
            "A validação de segurança falhou."
        )
    });
```

**Importante:** a proteção CSRF depende de sessões corretamente configuradas. Não desatives a validação dos pedidos que alteram dados apenas para contornar erros de token.

## 8. Boas práticas

Ao desenvolver middleware, considera as seguintes recomendações:

- Mantém os middlewares pequenos e focados numa única responsabilidade.
- Utiliza middleware global para regras comuns a toda a aplicação.
- Utiliza middleware de grupo para proteger áreas específicas.
- Encaminha erros internos através de `MiddlewareResult::Error`.
- Não exponhas informações confidenciais nas respostas HTTP.
- Ativa sessões antes de utilizar middleware que dependa delas.
- Utiliza proteção CSRF nos pedidos que alteram dados.
- Verifica as permissões no servidor, mesmo quando a interface já restringe determinadas funcionalidades.

## 9. Próximos passos

Continua a explorar as funcionalidades do RustPress Web:

- [App e Routing](app-routing.md)
- [Handlers e Responses](handlers-responses.md)
- [Configuração](configuration.md)
- [Sessões](sessions.md)
- [CSRF Protection](csrf.md)
- [Autenticação e autorização](auth.md)
