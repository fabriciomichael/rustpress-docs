

# Templates and HTML Rendering

RustPress Web provides an internal HTML template engine that allows dynamic pages to be rendered directly from files.

For applications that require more advanced presentation features, we recommend using [Tera](https://keats.github.io/tera/), a template engine for Rust that supports layout inheritance, blocks, filters, macros, and file inclusion.

This chapter presents both solutions and explains when to use each one.

## 1. Internal Template Engine

RustPress Web provides the following APIs:

- `Response::render_file()` — loads an HTML file and returns its contents as a response without processing variables.
- `Response::render_template()` — renders an HTML file using a data context, without strict variable validation.
- `Response::render()` — composes a page with a layout and partial files, using strict variable validation.

The data context is represented by `TemplateContext`.

### Creating a Context

```rust
use rustpress_web::TemplateContext;
use serde_json::json;

let mut context = TemplateContext::new();

context.set("titulo", json!("Welcome to RustPress"));
context.set("mensagem", json!("Our first dynamic page."));
```

The context allows values to be made available to the HTML page.

### Variables in Templates

Create an HTML file:

```html
<!-- views/home.html -->

<h1>{{titulo}}</h1>
<p>{{mensagem}}</p>
```

Render the file:

```rust
use rustpress_web::{Response, TemplateContext};
use serde_json::json;

fn home() -> Response {
    let mut context = TemplateContext::new();

    context.set("titulo", json!("Welcome to RustPress"));
    context.set("mensagem", json!("Our first dynamic page."));

    Response::new().render_template("views/home.html", &context)
}
```

Interpolated values are HTML-escaped, helping prevent HTML or JavaScript content injection through data.

In normal mode, variables that do not exist in the context remain unchanged in the output. To detect undefined variables, use strict validation.

### Conditions

The internal engine supports conditional blocks using `{{#if}}` and `{{else}}`:

```html
{{#if autenticado}}
    <p>Welcome to your account!</p>
{{else}}
    <p>Sign in to continue.</p>
{{/if}}
```

The displayed block depends on the value associated with the `autenticado` variable.

### Loops

It also supports iteration over arrays using `{{#each}}`:

```html
<ul>
    {{#each produtos}}
        <li>{{nome}}</li>
    {{/each}}
</ul>
```

When the elements are objects, their properties are available inside the loop.

For elements that are not objects, the current value is available through the special `this` variable.

### Strict Validation

`TemplateContext` provides `render_strict()`, which returns an error when it encounters undefined variables or invalid syntax.

It also provides `validate_template()` to validate the structure of a template's blocks without rendering it.

Errors are represented by `TemplateError`, which includes the following categories:

- `UndefinedVariable`: variable not defined in the context.
- `Syntax`: invalid expression or block structure.
- `NestingLimitExceeded`: maximum nesting depth exceeded.
- `Io`: error while reading files.

The internal engine limits block nesting depth to 20 levels.

## 2. Layouts and Partial Files

The internal engine also allows a page to be composed using a layout and partial files.

A layout can contain:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{{titulo}}</title>
</head>
<body>
    {{{conteudo}}}
</body>
</html>
```

The `{{{conteudo}}}` expression represents the location where the page content will be inserted.

The page can contain:

```html
<h1>{{titulo}}</h1>
<p>{{mensagem}}</p>
```

Partial files can be included using the `{{> name}}` syntax.

For example:

```html
{{> navbar}}
```

This expression includes the `navbar.html` file from the partials directory configured in the rendering call.

### Rendering with a Layout

```rust
use rustpress_web::{Response, TemplateContext};
use serde_json::json;

fn home() -> Response {
    let mut context = TemplateContext::new();

    context.set("titulo", json!("Home page"));
    context.set("mensagem", json!("Welcome!"));

    Response::new().render(
        "views/pages/home.html",
        "views/layouts/main.html",
        "views/partials",
        &context,
    )
}
```

The `render()` method uses strict validation and returns an HTTP 500 response when an error occurs during rendering or file reading.

Template, layout, and partial paths are filesystem paths relative to the current working directory.

Partial names are used without an extension and correspond to HTML files in the specified directory. For example, `{{> navbar}}` corresponds to `navbar.html`.

## 3. Tera — Recommended Solution

Although the internal engine is suitable for simple pages, we recommend **Tera** for applications that require a more complete and reusable template structure.

Tera provides features such as:

- Layout inheritance.
- Reusable blocks.
- Partial file inclusion.
- Conditions and loops.
- Filters and macros.
- Data contexts.
- Template organization across multiple files.

Tera is integrated into projects generated by RustPress CLI.

Official documentation: [https://keats.github.io/tera/](https://keats.github.io/tera/).

## 4. Initializing Tera

In projects generated by RustPress CLI, template configuration is centralized in:

```text
src/
└── config/
    └── templates.rs
```

The application initializes the template system before registering routes:

```rust
config::templates::init()?;
```

The shared instance can be accessed through:

```rust
crate::config::templates::get()
```

This avoids repeatedly initializing the template engine in different controllers.

## 5. Rendering a Page with Tera

Tera uses `tera::Context` to make data available to templates.

Example of a controller:

```rust
use rustpress_web::Response;
use tera::Context;

pub fn index() -> Response {
    let mut context = Context::new();

    context.insert("titulo", "Welcome to RustPress");

    match crate::config::templates::get()
        .render("pages/home.html", &context)
    {
        Ok(html) => Response::new().html(html),

        Err(error) => {
            eprintln!("Error rendering template: {error}");

            Response::new()
                .status(500)
                .html("Internal server error")
        }
    }
}
```

Tera's `render()` method returns the rendered HTML or an error, allowing rendering failures to be handled explicitly.

## 6. Layout Inheritance with Tera

One of Tera's advantages is that multiple pages can share the same HTML structure.

Example of a layout:

```html
<!-- views/layouts/main.html -->

<!DOCTYPE html>
<html lang="en">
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

A page can extend this layout:

```html
{% extends "layouts/main.html" %}

{% block title %}
    Home page
{% endblock title %}

{% block content %}
    <h2>{{ titulo }}</h2>
    <p>Welcome to the application.</p>
{% endblock content %}
```

This allows pages to share the main structure without duplicating HTML code.

## 7. Including Partial Files

Tera allows HTML sections to be reused through `include`.

For example:

```html
{% include "partials/navbar.html" %}
```

A recommended structure is:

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

This organization makes interface elements easier to maintain and reuse.

## 8. Generating Layouts and Partials with RustPress CLI

RustPress CLI provides commands for generating template files.

Create a layout:

```powershell
rustpress make layout main
```

Create a partial file:

```powershell
rustpress make partial navbar
```

The files are generated at the following locations, respectively:

```text
views/layouts/main.html
views/partials/navbar.html
```

## 9. Which Solution Should You Choose?

| Requirement | Solution |
|---|---|
| Static HTML loaded from a file | `Response::render_file()` |
| Simple variables, conditions, and loops | Internal engine |
| Layouts and partials with the internal engine | `Response::render()` |
| Advanced layout inheritance | Tera |
| Filters, macros, and reusable blocks | Tera |
| Applications generated by RustPress CLI | Tera |

**Our recommendation:** use the internal engine for simple requirements and Tera for applications that require a more complete template architecture.

## 10. Next Steps

- [Authentication and Authorization](auth.md)
- [Sessions](sessions.md)
- [Practical Examples](examples.md)

