# Templates e renderização HTML

O RustPress Web disponibiliza um motor interno de templates HTML, permitindo renderizar páginas dinâmicas diretamente a partir de ficheiros.

Para aplicações que necessitam de funcionalidades mais completas de apresentação, recomendamos a utilização do [Tera](https://keats.github.io/tera/), um motor de templates para Rust com suporte para herança de layouts, blocos, filtros, macros e inclusão de ficheiros.

Este capítulo apresenta as duas soluções e explica quando utilizar cada uma.

## 1. Motor interno de templates

O RustPress Web disponibiliza as seguintes APIs:

- `Response::render_file()` — carrega um ficheiro HTML e devolve o seu conteúdo como resposta, sem processar variáveis.
- `Response::render_template()` — renderiza um ficheiro HTML utilizando um contexto de dados, sem validação rigorosa das variáveis.
- `Response::render()` — compõe uma página com um layout e ficheiros parciais, utilizando validação rigorosa das variáveis.

O contexto de dados é representado por `TemplateContext`.

### Criar um contexto

```rust
use rustpress_web::TemplateContext;
use serde_json::json;

let mut context = TemplateContext::new();

context.set("titulo", json!("Bem-vindo ao RustPress"));
context.set("mensagem", json!("A nossa primeira página dinâmica."));
```

O contexto permite disponibilizar valores à página HTML.

### Variáveis nos templates

Cria um ficheiro HTML:

```html
<!-- views/home.html -->

<h1>{{titulo}}</h1>
<p>{{mensagem}}</p>
```

Renderiza o ficheiro:

```rust
use rustpress_web::{Response, TemplateContext};
use serde_json::json;

fn home() -> Response {
    let mut context = TemplateContext::new();

    context.set("titulo", json!("Bem-vindo ao RustPress"));
    context.set("mensagem", json!("A nossa primeira página dinâmica."));

    Response::new().render_template("views/home.html", &context)
}
```

Os valores interpolados são escapados para HTML, ajudando a prevenir a injeção de conteúdo HTML ou JavaScript através dos dados.

No modo normal, as variáveis que não existem no contexto permanecem sem substituição no resultado. Para detetar variáveis inexistentes, utiliza a validação rigorosa.

### Condições

O motor interno suporta blocos condicionais com `{{#if}}` e `{{else}}`:

```html
{{#if autenticado}}
    <p>Bem-vindo à tua conta!</p>
{{else}}
    <p>Inicia sessão para continuar.</p>
{{/if}}
```

O bloco apresentado depende do valor associado à variável `autenticado`.

### Ciclos

Também suporta iteração sobre arrays através de `{{#each}}`:

```html
<ul>
    {{#each produtos}}
        <li>{{nome}}</li>
    {{/each}}
</ul>
```

Quando os elementos são objetos, as suas propriedades ficam disponíveis no interior do ciclo.

Para elementos que não sejam objetos, o valor atual fica disponível através da variável especial `this`.

### Validação rigorosa

O `TemplateContext` disponibiliza `render_strict()`, que devolve um erro quando encontra variáveis inexistentes ou sintaxe inválida.

Também disponibiliza `validate_template()` para validar a estrutura dos blocos de um template sem o renderizar.

Os erros são representados por `TemplateError`, que inclui as seguintes categorias:

- `UndefinedVariable`: variável não definida no contexto.
- `Syntax`: expressão ou estrutura de blocos inválida.
- `NestingLimitExceeded`: profundidade máxima de aninhamento excedida.
- `Io`: erro durante a leitura de ficheiros.

O motor interno limita a profundidade de aninhamento dos blocos a 20 níveis.

## 2. Layouts e ficheiros parciais

O motor interno também permite compor uma página através de um layout e de ficheiros parciais.

Um layout pode conter:

```html
<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <title>{{titulo}}</title>
</head>
<body>
    {{{conteudo}}}
</body>
</html>
```

A expressão `{{{conteudo}}}` representa o espaço onde o conteúdo da página será inserido.

A página pode conter:

```html
<h1>{{titulo}}</h1>
<p>{{mensagem}}</p>
```

Os ficheiros parciais podem ser incluídos através da sintaxe `{{> nome}}`.

Por exemplo:

```html
{{> navbar}}
```

Esta expressão inclui o ficheiro `navbar.html` do diretório de parciais configurado na chamada de renderização.

### Renderizar com um layout

```rust
use rustpress_web::{Response, TemplateContext};
use serde_json::json;

fn home() -> Response {
    let mut context = TemplateContext::new();

    context.set("titulo", json!("Página inicial"));
    context.set("mensagem", json!("Bem-vindo!"));

    Response::new().render(
        "views/pages/home.html",
        "views/layouts/main.html",
        "views/partials",
        &context,
    )
}
```

O método `render()` utiliza a validação rigorosa e devolve uma resposta HTTP 500 quando ocorre um erro durante a renderização ou leitura dos ficheiros.

Os caminhos dos templates, layouts e parciais são caminhos do sistema de ficheiros relativos ao diretório de trabalho atual.

Os nomes dos parciais são utilizados sem extensão e correspondem a ficheiros HTML no diretório indicado. Por exemplo, `{{> navbar}}` corresponde a `navbar.html`.

## 3. Tera — solução recomendada

Embora o motor interno seja adequado para páginas simples, recomendamos o **Tera** para aplicações que necessitam de uma estrutura de templates mais completa e reutilizável.

O Tera disponibiliza funcionalidades como:

- Herança de layouts.
- Blocos reutilizáveis.
- Inclusão de ficheiros parciais.
- Condições e ciclos.
- Filtros e macros.
- Contextos de dados.
- Organização de templates em múltiplos ficheiros.

O Tera está integrado nos projetos gerados pelo RustPress CLI.

Documentação oficial: [https://keats.github.io/tera/](https://keats.github.io/tera/).

## 4. Inicialização do Tera

Nos projetos gerados pelo RustPress CLI, a configuração dos templates está centralizada em:

```text
src/
└── config/
    └── templates.rs
```

A aplicação inicializa o sistema de templates antes de registar as rotas:

```rust
config::templates::init()?;
```

A instância partilhada pode ser obtida através de:

```rust
crate::config::templates::get()
```

Desta forma, evita-se inicializar repetidamente o motor de templates nos diferentes controllers.

## 5. Renderizar uma página com Tera

O Tera utiliza `tera::Context` para disponibilizar dados aos templates.

Exemplo de um controller:

```rust
use rustpress_web::Response;
use tera::Context;

pub fn index() -> Response {
    let mut context = Context::new();

    context.insert("titulo", "Bem-vindo ao RustPress");

    match crate::config::templates::get()
        .render("pages/home.html", &context)
    {
        Ok(html) => Response::new().html(html),

        Err(error) => {
            eprintln!("Erro ao renderizar template: {error}");

            Response::new()
                .status(500)
                .html("Erro interno do servidor")
        }
    }
}
```

O método `render()` do Tera devolve o HTML renderizado ou um erro, permitindo tratar falhas de renderização explicitamente.

## 6. Herança de layouts com Tera

Uma das vantagens do Tera é permitir que várias páginas partilhem a mesma estrutura HTML.

Exemplo de um layout:

```html
<!-- views/layouts/main.html -->

<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}RustPress{% endblock title %}</title>
</head>
<body>
    <header>
        <h1>RustPress</h1>
    </header>

    <main>
        {% block content %}{% endblock content %}
    </main>
</body>
</html>
```

Uma página pode estender esse layout:

```html
{% extends "layouts/main.html" %}

{% block title %}
    Página inicial
{% endblock title %}

{% block content %}
    <h2>{{ titulo }}</h2>
    <p>Bem-vindo à aplicação.</p>
{% endblock content %}
```

Assim, as páginas partilham a estrutura principal sem duplicar o código HTML.

## 7. Incluir ficheiros parciais

O Tera permite reutilizar secções HTML através de `include`.

Por exemplo:

```html
{% include "partials/navbar.html" %}
```

Uma estrutura recomendada é:

```text
views/
├── errors/
├── layouts/
│   └── main.html
├── pages/
│   └── home.html
├── partials/
│   └── navbar.html
└── components/
```

Esta organização facilita a manutenção e a reutilização dos elementos da interface.

## 8. Gerar layouts e parciais com RustPress CLI

O RustPress CLI disponibiliza comandos para gerar ficheiros de templates.

Criar um layout:

```powershell
rustpress make layout main
```

Criar um ficheiro parcial:

```powershell
rustpress make partial navbar
```

Os ficheiros são gerados, respetivamente, em:

```text
views/layouts/main.html
views/partials/navbar.html
```

## 9. Qual solução escolher?

| Necessidade | Solução |
|---|---|
| HTML estático carregado a partir de ficheiro | `Response::render_file()` |
| Variáveis, condições e ciclos simples | Motor interno |
| Layouts e parciais com o motor interno | `Response::render()` |
| Herança avançada de layouts | Tera |
| Filtros, macros e blocos reutilizáveis | Tera |
| Aplicações geradas pelo RustPress CLI | Tera |

**A nossa recomendação:** utiliza o motor interno para necessidades simples e o Tera para aplicações que exigem uma arquitetura de templates mais completa.

## 10. Próximos passos

- [Autenticação e autorização](auth.md)
- [Sessões](sessions.md)
- [Exemplos práticos](examples.md)