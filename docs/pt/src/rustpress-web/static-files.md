# Ficheiros estáticos

O RustPress Web permite disponibilizar ficheiros estáticos diretamente a partir de um diretório local.

Esta funcionalidade é útil para servir ficheiros CSS, JavaScript, imagens, documentos e outros recursos públicos de uma aplicação web.

## 1. Configurar ficheiros estáticos

Para disponibilizar ficheiros estáticos, utiliza o método `App::static_files()`.

```rust
use rustpress_web::App;

let mut app = App::new();

app.static_files("/assets", "public");
```

O método recebe dois argumentos:

- `url_prefix`: prefixo utilizado para aceder aos ficheiros através do navegador.
- `directory`: diretório local que contém os ficheiros públicos.

Por exemplo, com esta configuração:

```rust
app.static_files("/assets", "public");
```

A estrutura do projeto pode ser:

```text
meu-projeto/
├── Cargo.toml
├── public/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── app.js
│   └── images/
│       └── logo.png
└── src/
    └── main.rs
```

Os ficheiros ficam disponíveis através dos seguintes endereços:

| Ficheiro local | URL |
|---|---|
| `public/css/style.css` | `/assets/css/style.css` |
| `public/js/app.js` | `/assets/js/app.js` |
| `public/images/logo.png` | `/assets/images/logo.png` |

Quando o URL corresponde exactamente ao prefixo configurado (`/assets`), o RustPress procura automaticamente o ficheiro `index.html` no diretório público.

## 2. Utilizar ficheiros CSS

Depois de configurar o diretório público, podes associar uma folha de estilos à página HTML.

```html
<link rel="stylesheet" href="/assets/css/style.css">
```

Exemplo de conteúdo para `public/css/style.css`:

```css
body {
    font-family: Arial, sans-serif;
    background: #f5f5f5;
    color: #222;
}

h1 {
    color: #2563eb;
}
```

O RustPress identifica automaticamente a extensão `.css` e envia o cabeçalho MIME correspondente.

## 3. Utilizar ficheiros JavaScript

Os ficheiros JavaScript também podem ser disponibilizados através do diretório público.

No HTML:

```html
<script src="/assets/js/app.js"></script>
```

Exemplo de `public/js/app.js`:

```javascript
document.addEventListener("DOMContentLoaded", () => {
    console.log("Aplicação carregada!");
});
```

A extensão `.js` é identificada automaticamente e o servidor utiliza o tipo de conteúdo JavaScript correspondente.

## 4. Disponibilizar imagens

Para disponibilizar imagens, basta colocá-las num subdiretório do diretório público.

```html
<img src="/assets/images/logo.png" alt="Logótipo">
```

O RustPress suporta automaticamente vários formatos de imagem, incluindo:

- PNG
- JPEG
- GIF
- WebP
- SVG
- ICO

## 5. Integrar com páginas HTML

Podes combinar ficheiros estáticos com as páginas HTML renderizadas pelo RustPress.

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();

app.static_files("/assets", "public");

app.get("/", |_req: Request, res: Response| {
    Ok(res.render_file("views/index.html"))
})?;
```

A página `views/index.html` pode utilizar os recursos públicos:

```html
<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Minha aplicação</title>

    <link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
    <h1>Bem-vindo ao RustPress Web!</h1>

    <img src="/assets/images/logo.png" alt="Logótipo">

    <script src="/assets/js/app.js"></script>
</body>
</html>
```

## 6. Métodos HTTP suportados

O middleware de ficheiros estáticos processa:

| Método | Comportamento |
|---|---|
| `GET` | Devolve o conteúdo do ficheiro. |
| `HEAD` | Devolve os cabeçalhos sem o corpo do ficheiro. |

Outros métodos HTTP não são processados pelo middleware de ficheiros estáticos e continuam o fluxo normal da aplicação.

## 7. Tipos de conteúdo (MIME)

O RustPress determina o tipo de conteúdo através da extensão do ficheiro.

| Extensão | Content-Type |
|---|---|
| `.html` | `text/html; charset=utf-8` |
| `.css` | `text/css; charset=utf-8` |
| `.js` | `text/javascript; charset=utf-8` |
| `.json` | `application/json` |
| `.svg` | `image/svg+xml` |
| `.png` | `image/png` |
| `.jpg`, `.jpeg` | `image/jpeg` |
| `.gif` | `image/gif` |
| `.webp` | `image/webp` |
| `.ico` | `image/x-icon` |
| `.txt` | `text/plain; charset=utf-8` |
| `.pdf` | `application/pdf` |

Para extensões não reconhecidas, é utilizado `application/octet-stream`.

## 8. Tratamento de erros

O middleware trata diferentes situações durante o acesso aos ficheiros.

| Situação | Código HTTP |
|---|---|
| Ficheiro inexistente | `404 Not Found` |
| Caminho inválido | `400 Bad Request` |
| Erro ao aceder ao diretório | `500 Internal Server Error` |
| Erro ao ler o ficheiro | `500 Internal Server Error` |

O framework também valida os caminhos solicitados para impedir que um cliente aceda a ficheiros fora do diretório público configurado.

Esta proteção inclui a validação dos componentes do caminho, a resolução do caminho real do ficheiro e a verificação de que o ficheiro permanece dentro do diretório público.

## 9. Boas práticas de segurança

O diretório configurado em `static_files()` fica publicamente acessível. Por isso:

- Não coloques palavras-passe, chaves privadas ou ficheiros `.env` nesse diretório.
- Não disponibilizes cópias de segurança ou documentos privados.
- Mantém os ficheiros públicos separados dos dados internos da aplicação.
- Não assumes que um ficheiro é privado apenas porque o seu nome é difícil de adivinhar.

Uma estrutura recomendada é:

```text
meu-projeto/
├── public/
│   ├── css/
│   ├── js/
│   └── images/
├── storage/
│   └── uploads/
├── views/
└── src/
```

O diretório `public/` destina-se aos recursos públicos, enquanto `storage/` pode guardar ficheiros que não devem ser disponibilizados automaticamente através de URLs públicas.

## Resumo

| API | Descrição |
|---|---|
| `App::static_files()` | Regista o middleware de ficheiros estáticos. |
| `url_prefix` | Define o prefixo público dos URLs. |
| `directory` | Define o diretório local dos recursos. |
| `GET` | Disponibiliza o conteúdo do ficheiro. |
| `HEAD` | Disponibiliza apenas os cabeçalhos. |

Com `App::static_files()`, podes disponibilizar os recursos públicos da tua aplicação sem precisar de criar handlers individuais para cada ficheiro.