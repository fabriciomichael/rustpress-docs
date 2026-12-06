# Getting Started

After installing RustPress CLI, you can create your first project and start developing a web application.

## 1. Creating a project

Use the `new` command followed by the project name:

```bash
rustpress new my-app
```

This command creates a new directory named `my-app` containing the generated project structure and configuration files.

## 2. Entering the project directory

Move into the newly created directory:

```bash
cd my-app
```

## 3. Understanding the generated project

The generated project includes the essential files and directories needed to develop a RustPress Web application.

Its structure separates application components, configuration, routes, templates, and public assets.

For more information, see [Project Structure](project-structure.md).

## 4. Running the application

Start the development server with:

```bash
rustpress dev
```

By default, the application uses the address `127.0.0.1` and port `3000`.

Open the following address in your browser:

```text
http://127.0.0.1:3000
```

## 5. Inspecting application routes

To display the routes registered in your application, run:

```bash
rustpress routes
```

This command helps you inspect the available endpoints.

## 6. Checking the project

RustPress CLI provides a diagnostic command to check the project:

```bash
rustpress doctor
```

You can also run:

```bash
rustpress check
```

These commands help identify configuration or project issues.

## Next steps

Now that you have created and started your first project, explore the following chapters:

- [Commands](commands.md) — learn about the available CLI commands.
- [Project Structure](project-structure.md) — understand the generated directories and files.
- [Configuration](configuration.md) — learn how to configure your application.
- [RustPress Web Integration](rustpress-web.md) — understand how the CLI works with the framework.
- [Practical Examples](examples.md) — explore common development workflows.
