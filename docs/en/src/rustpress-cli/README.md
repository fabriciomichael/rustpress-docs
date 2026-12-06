# Overview

RustPress CLI is a command-line tool designed to simplify the creation, configuration, and management of projects built with the RustPress ecosystem.

It provides a set of commands that automate common development tasks, helping developers establish a consistent project structure and focus on implementing application features.

## Main features

RustPress CLI provides the following features:

- **Project creation:** generate new RustPress projects with an organized directory structure and the necessary configuration files.
- **Code generation:** create common application components, such as controllers, middleware, models, views, layouts, and partials.
- **Development server:** start the application in development mode.
- **Route inspection:** display the routes registered in the application.
- **Project diagnostics:** check project configuration and identify potential issues.
- **Build:** compile the application in release mode and gather the required files into a distribution directory.

## Relationship with RustPress Web

RustPress CLI is designed to work alongside [RustPress Web](../rustpress-web/README.md), the web framework responsible for handling HTTP requests, routing, middleware, and application responses.

While RustPress Web provides the core functionality for building web applications, RustPress CLI automates project creation and common development workflows.

Together, these tools provide a foundation for developing web applications in Rust.

## Requirements

To use RustPress CLI, you need:

- [Rust](https://www.rust-lang.org/tools/install), including Cargo.
- A terminal compatible with the commands provided by the CLI.

## Next steps

If you are new to RustPress CLI, we recommend following the documentation in this order:

1. [Installation](installation.md)
2. [Getting Started](getting-started.md)
3. [Commands](commands.md)
4. [Project Structure](project-structure.md)
5. [Configuration](configuration.md)
6. [RustPress Web Integration](rustpress-web.md)
7. [Practical Examples](examples.md)
