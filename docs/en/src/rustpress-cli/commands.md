# Commands

RustPress CLI provides commands to create projects, generate application components, run the development server, inspect routes, diagnose project issues, and build applications.

To display the available commands and options, run:

```bash
rustpress --help
```

To display the installed version, run:

```bash
rustpress --version
```

## 1. `new`

Creates a new RustPress project.

**Usage:**

```bash
rustpress new <project-name>
```

**Example:**

```bash
rustpress new my-app
```

The command generates a project with the required directory structure and configuration files.

## 2. `make`

Generates application components inside an existing project.

**Usage:**

```bash
rustpress make <type> <name>
```

The supported component types are:

| Type | Description |
|---|---|
| `controller` | Generates a controller. |
| `middleware` | Generates middleware. |
| `model` | Generates a model. |
| `view` | Generates a view. |
| `layout` | Generates a layout. |
| `partial` | Generates a partial template. |
| `error` | Generates an error-related component. |
| `components` | Generates application components. |
| `all` | Generates the complete set of supported components. |
| `resource` | Generates a resource with a CRUD-oriented structure. |

**Examples:**

```bash
rustpress make controller UserController
rustpress make middleware AuthMiddleware
rustpress make model User
rustpress make view users/index
rustpress make layout main
rustpress make partial navbar
rustpress make error NotFound
rustpress make components
rustpress make all
rustpress make resource Product
```

The generated resource provides a starting point for CRUD operations. Its `store`, `update`, and `destroy` handlers are placeholders that return HTTP 501 responses. Implement the application logic and persistence before using these operations.

## 3. `dev`

Starts the application in development mode.

**Usage:**

```bash
rustpress dev
```

Use this command from the project directory to run the application during development.

## 4. `routes`

Displays the routes registered in the application.

**Usage:**

```bash
rustpress routes
```

This command helps inspect the application's available endpoints.

## 5. `doctor`

Runs project diagnostics to help identify potential configuration and environment issues.

**Usage:**

```bash
rustpress doctor
```

## 6. `check`

Checks the project for potential issues.

**Usage:**

```bash
rustpress check
```

Use this command as part of your development verification workflow.

## 7. `build`

Builds the application in release mode and prepares its distribution files.

**Usage:**

```bash
rustpress build
```

The command compiles the application and gathers the executable and selected assets into:

```text
dist/<project-directory-name>/
```

The resulting directory contains the files prepared for distribution.

## 8. Global options

RustPress CLI also supports the following options:

| Option | Description |
|---|---|
| `--help` | Displays help information. |
| `--version` | Displays the installed CLI version. |
| `--include` | Specifies additional files or assets to include in the build. |
| `--bin` | Specifies the binary target. |

Consult the help output for the exact syntax and supported arguments of each command and option.

## Recommended workflow

A typical development workflow may look like this:

```bash
# Create a project
rustpress new my-app

# Enter the project directory
cd my-app

# Generate application components
rustpress make controller UserController
rustpress make model User

# Start the development server
rustpress dev

# Inspect routes
rustpress routes

# Check the project
rustpress doctor
rustpress check

# Build for distribution
rustpress build
```

For more information about the generated files and directories, see [Project Structure](project-structure.md).
