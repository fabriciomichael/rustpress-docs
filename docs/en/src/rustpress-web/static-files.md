# Static Files

RustPress Web allows you to serve static files directly from a local directory.

This feature is useful for serving CSS files, JavaScript files, images, documents, and other public resources of a web application.

## 1. Configuring Static Files

To serve static files, use the `App::static_files()` method.

```rust
use rustpress_web::App;

let mut app = App::new();

app.static_files("/assets", "public");
```

The method accepts two arguments:

- `url_prefix`: the URL prefix used to access files through the browser.
- `directory`: the local directory containing the public files.

For example, with the following configuration:

```rust
app.static_files("/assets", "public");
```

The project structure can look like this:

```text
my-project/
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

The files become available through the following URLs:

| Local file | URL |
|---|---|
| `public/css/style.css` | `/assets/css/style.css` |
| `public/js/app.js` | `/assets/js/app.js` |
| `public/images/logo.png` | `/assets/images/logo.png` |

When the requested URL exactly matches the configured prefix (`/assets`), RustPress automatically looks for the `index.html` file in the public directory.

## 2. Using CSS Files

After configuring the public directory, you can link a stylesheet to an HTML page.

```html
<link rel="stylesheet" href="/assets/css/style.css">
```

Example content for `public/css/style.css`:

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

RustPress automatically identifies the `.css` extension and sends the corresponding MIME header.

## 3. Using JavaScript Files

JavaScript files can also be served through the public directory.

In HTML:

```html
<script src="/assets/js/app.js"></script>
```

Example of `public/js/app.js`:

```javascript
document.addEventListener("DOMContentLoaded", () => {
    console.log("Application loaded!");
});
```

The `.js` extension is automatically identified, and the server uses the corresponding JavaScript content type.

## 4. Serving Images

To serve images, simply place them in a subdirectory of the public directory.

```html
<img src="/assets/images/logo.png" alt="Logo">
```

RustPress automatically supports several image formats, including:

- PNG
- JPEG
- GIF
- WebP
- SVG
- ICO

## 5. Integrating with HTML Pages

You can combine static files with HTML pages rendered by RustPress.

```rust
use rustpress_web::{App, Request, Response};

let mut app = App::new();

app.static_files("/assets", "public");

app.get("/", |_req: Request, res: Response| {
    Ok(res.render_file("views/index.html"))
})?;
```

The `views/index.html` page can use public resources:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Application</title>

    <link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
    <h1>Welcome to RustPress Web!</h1>

    <img src="/assets/images/logo.png" alt="Logo">

    <script src="/assets/js/app.js"></script>
</body>
</html>
```

## 6. Supported HTTP Methods

The static files middleware processes the following methods:

| Method | Behavior |
|---|---|
| `GET` | Returns the file content. |
| `HEAD` | Returns the headers without the file body. |

Other HTTP methods are not processed by the static files middleware and continue through the normal application flow.

## 7. Content Types (MIME)

RustPress determines the content type based on the file extension.

| Extension | Content-Type |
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

For unrecognized extensions, `application/octet-stream` is used.

## 8. Error Handling

The middleware handles different situations that may occur when accessing files.

| Situation | HTTP Status Code |
|---|---|
| File does not exist | `404 Not Found` |
| Invalid path | `400 Bad Request` |
| Error accessing the directory | `500 Internal Server Error` |
| Error reading the file | `500 Internal Server Error` |

The framework also validates requested paths to prevent clients from accessing files outside the configured public directory.

This protection includes validating path components, resolving the actual file path, and checking that the file remains inside the public directory.

## 9. Security Best Practices

The directory configured through `static_files()` becomes publicly accessible. Therefore:

- Do not place passwords, private keys, or `.env` files in this directory.
- Do not expose backups or private documents.
- Keep public files separate from the application's internal data.
- Do not assume that a file is private simply because its name is difficult to guess.

A recommended project structure is:

```text
my-project/
├── public/
│   ├── css/
│   ├── js/
│   └── images/
├── storage/
│   └── uploads/
├── views/
└── src/
```

The `public/` directory is intended for public resources, while `storage/` can store files that should not be automatically exposed through public URLs.

## Summary

| API | Description |
|---|---|
| `App::static_files()` | Registers the static files middleware. |
| `url_prefix` | Defines the public URL prefix. |
| `directory` | Defines the local resource directory. |
| `GET` | Serves the file content. |
| `HEAD` | Serves only the headers. |

With `App::static_files()`, you can serve your application's public resources without having to create individual handlers for each file.