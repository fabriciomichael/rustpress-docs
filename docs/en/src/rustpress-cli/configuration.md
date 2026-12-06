# Configuration

RustPress CLI generates configuration modules that allow you to customize the behavior of your application.

The generated project uses environment variables to configure the server and database settings. It also provides a centralized initialization mechanism for the Tera template engine.

## 1. Environment variables

The generated project includes a `.env.example` file containing the available environment variables.

Copy it to `.env`:

```bash
copy .env.example .env
```

On Linux and macOS, use:

```bash
cp .env.example .env
```

Edit the `.env` file to configure your application.

## 2. Server configuration

Server settings are loaded from environment variables.

| Variable | Default value | Description |
|---|---|---|
| `RUSTPRESS_HOST` | `127.0.0.1` | Address on which the server listens. |
| `RUSTPRESS_PORT` | `3000` | Port used by the server. |

For example:

```env
RUSTPRESS_HOST=127.0.0.1
RUSTPRESS_PORT=3000
```

These settings are defined in `src/config/server.rs`.

## 3. Database configuration

The generated project also provides a database configuration module.

The following environment variables are available:

| Variable | Default value | Description |
|---|---|---|
| `DB_DRIVER` | `mysql` | Database driver identifier. |
| `DB_HOST` | `127.0.0.1` | Database server address. |
| `DB_PORT` | `3306` | Database server port. |
| `DB_NAME` | `rustpress_db` | Database name. |
| `DB_USER` | `root` | Database username. |
| `DB_PASSWORD` | Empty | Database password. |

Example:

```env
DB_DRIVER=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=rustpress_db
DB_USER=root
DB_PASSWORD=
```

These settings are defined in `src/config/database.rs`.

**Important:** The generated database module provides configuration values and connection string generation. It does not include a database client, establish connections, or implement database operations. You must integrate a suitable database library to communicate with your database server.

## 4. Tera template configuration

The generated project uses [Tera](https://keats.github.io/tera/) as its template engine.

Template initialization is centralized in:

```text
src/config/templates.rs
```

The generated configuration uses `OnceLock` to provide a shared Tera instance and loads templates matching:

```text
views/**/*.html
```

The template engine must be initialized before registering routes that depend on it.

The generated `main.rs` handles this initialization as part of the application startup sequence.

For more information, see [Templates](../rustpress-web/templates.md).

## 5. Application initialization

The generated `src/main.rs` organizes application startup into several steps:

1. Load environment variables using `dotenvy`.
2. Initialize the Tera template engine.
3. Load server configuration.
4. Load database configuration.
5. Create the RustPress Web application.
6. Configure static file serving.
7. Register application routes.
8. Start the server.

This sequence ensures that the required configuration is available before the application begins handling requests.

## 6. Environment file security

The `.env` file may contain sensitive information, such as database credentials.

Keep the following practices in mind:

- Do not commit `.env` files to public repositories.
- Keep `.env.example` free of real passwords and secrets.
- Use environment-specific values for development and production.
- Make sure `.env` is included in `.gitignore`.

## 7. Customizing the configuration

You can extend the generated configuration modules to support additional application requirements, such as external services, API credentials, or other infrastructure settings.

Keep configuration centralized and avoid hardcoding environment-specific values throughout the application.
