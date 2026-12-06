# Practical Examples

This chapter presents practical examples of common workflows using RustPress CLI.

## 1. Creating a new project

Create a project named `blog`:

```bash
rustpress new blog
```

Enter the project directory:

```bash
cd blog
```

The CLI generates the initial project structure and configuration files.

## 2. Generating application components

Use the `make` command to generate application components.

For example, create a controller, model, and middleware:

```bash
rustpress make controller PostController
rustpress make model Post
rustpress make middleware AuthMiddleware
```

You can also generate views and layouts:

```bash
rustpress make view posts/index
rustpress make layout main
rustpress make partial navbar
```

The generated files are placed in their corresponding application directories.

## 3. Generating a resource

To generate a resource with a CRUD-oriented structure, run:

```bash
rustpress make resource Product
```

This provides a starting point for implementing resource operations.

**Important:** The generated `store`, `update`, and `destroy` handlers are placeholders that return HTTP 501 responses. You must implement the required application logic and persistence before using these operations.

## 4. Starting the development server

Start the application in development mode:

```bash
rustpress dev
```

By default, the generated application uses:

```text
http://127.0.0.1:3000
```

You can change the server address and port through the environment variables described in [Configuration](configuration.md).

## 5. Inspecting routes

To display the routes registered in the application, run:

```bash
rustpress routes
```

This is useful for checking the available endpoints during development.

## 6. Diagnosing project issues

Run the diagnostic command:

```bash
rustpress doctor
```

You can also check the project with:

```bash
rustpress check
```

These commands help identify potential project or configuration issues.

## 7. Building for distribution

When your application is ready to be compiled for distribution, run:

```bash
rustpress build
```

The CLI compiles the application in release mode and gathers the executable and selected assets into:

```text
dist/<project-directory-name>/
```

The resulting directory contains the files prepared for distribution.

## 8. Including additional assets

You can use the `--include` option to specify additional files or assets to include in the build.

For details about the supported syntax, consult:

```bash
rustpress build --help
```

## 9. Selecting a binary target

When a project has multiple binary targets, the `--bin` option allows you to specify which binary should be used.

Consult the command help for the exact syntax:

```bash
rustpress build --help
```

## 10. Getting help

To display the available commands and options, run:

```bash
rustpress --help
```

To display the installed version:

```bash
rustpress --version
```

## Complete development workflow

The following example combines the main commands into a typical development workflow:

```bash
# Create a new project
rustpress new blog

# Enter the project directory
cd blog

# Generate application components
rustpress make controller PostController
rustpress make model Post
rustpress make middleware AuthMiddleware
rustpress make view posts/index

# Start the development server
rustpress dev

# Inspect registered routes
rustpress routes

# Diagnose and check the project
rustpress doctor
rustpress check

# Build the application
rustpress build
```

## Conclusion

RustPress CLI provides a practical set of tools for creating and managing RustPress Web projects.

By combining project generation, component creation, development commands, diagnostics, and release builds, it helps establish a consistent workflow for Rust web application development.
