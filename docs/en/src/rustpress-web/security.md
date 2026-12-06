# Password Security

RustPress Web provides the `security` module to protect passwords by generating and verifying hashes using the **Argon2id** algorithm.

Argon2id is a key derivation algorithm designed to protect passwords against brute-force attacks. Instead of storing original passwords, applications should store their corresponding hashes.

The module provides three main components:

- `Password`: generates and verifies password hashes.
- `PasswordConfig`: configures the parameters used by Argon2id.
- `PasswordError`: represents errors that may occur during password processing.

## 1. Importing the Module

The `security` module is part of the public RustPress Web API. To use its functionality, import the required components:

```rust
use rustpress_web::security::Password;
```

To configure the algorithm parameters, also import `PasswordConfig`:

```rust
use rustpress_web::security::{Password, PasswordConfig};
```

You do not need to add the `argon2` dependency directly to your application's `Cargo.toml` to use this API.

## 2. Generating a Hash

Use `Password::hash()` to generate a password hash.

The method receives a reference to the password and returns a `Result<String, PasswordError>`.

```rust
use rustpress_web::security::Password;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let password = "MySecurePassword123";

    let hash = Password::hash(password)?;

    println!("Hash: {hash}");

    Ok(())
}
```

RustPress uses Argon2id and automatically generates a random salt for each hash.

Consequently, the same password can produce different hashes in separate operations. This is expected and is an important feature of password protection.

The generated hash contains the parameters required for subsequent verification.

## 3. Verifying a Password

To verify whether a password matches a stored hash, use `Password::verify()`.

The method receives the password and the hash, returning:

- `Ok(true)`: the password matches the hash.
- `Ok(false)`: the password does not match the hash.
- `Err(...)`: an error occurred during validation or hash processing.

Example:

```rust
use rustpress_web::security::Password;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let password = "MySecurePassword123";

    let hash = Password::hash(password)?;

    if Password::verify(password, &hash)? {
        println!("Correct password!");
    } else {
        println!("Incorrect password!");
    }

    Ok(())
}
```

Verification uses the salt and parameters included in the hash itself. There is no need to store or provide the salt separately.

## 4. Argon2id Configuration

By default, RustPress uses the following parameters:

| Parameter | Default value | Description |
|---|---:|---|
| `memory_cost` | 19,456 KiB | Amount of memory used by the algorithm. |
| `time_cost` | 2 | Number of iterations. |
| `parallelism` | 1 | Number of parallel processing units. |
| `output_length` | 32 bytes | Length of the generated hash. |

These values are defined through `PasswordConfig`.

### Using a Custom Configuration

When necessary, you can define the Argon2id parameters and use `Password::hash_with_config()`:

```rust
use rustpress_web::security::{Password, PasswordConfig};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let config = PasswordConfig {
        memory_cost: 19_456,
        time_cost: 2,
        parallelism: 1,
        output_length: 32,
    };

    let hash = Password::hash_with_config(
        "MySecurePassword123",
        config,
    )?;

    println!("Hash: {hash}");

    Ok(())
}
```

The configuration should take into account the resources available on the server and the desired level of resistance.

Reducing the parameters below their default values may decrease the hashes' resistance to brute-force attacks.

### Configuration Limits

RustPress applies limits to the parameters to prevent excessive configurations:

| Parameter | Maximum limit |
|---|---:|
| `memory_cost` | 262,144 KiB |
| `time_cost` | 10 |
| `parallelism` | 8 |
| `output_length` | 64 bytes |

The parameters must also comply with Argon2's internal rules. Zero values are not accepted.

## 5. Input Limits and Validation

To limit resource consumption during processing, the module applies limits to passwords and hashes:

- **Passwords:** maximum of 1,024 bytes.
- **Hashes:** maximum of 512 bytes during verification.
- **Output length:** maximum of 64 bytes.

Password length is validated in bytes, not in the number of characters. Therefore, Unicode characters may occupy more than one byte.

During verification, RustPress only accepts hashes that use Argon2id, version 19, and whose parameters are within the limits defined by the framework.

Hashes using other algorithms, unsupported versions, or excessive parameters are rejected.

## 6. Error Handling

The methods `Password::hash()`, `Password::hash_with_config()`, and `Password::verify()` return a `Result`.

The module provides `PasswordError` to represent situations such as:

- Failure to create Argon2 parameters.
- Failure to generate the hash.
- Invalid hash format.
- Failure during verification.
- Password exceeding the maximum length.
- Unsupported algorithm or version.
- Hash parameters exceeding the allowed limits.
- Hash exceeding the maximum length.
- Output length exceeding the allowed limit.

You can use `?` to propagate these errors or handle them explicitly with `match`:

```rust
use rustpress_web::security::Password;

fn main() {
    match Password::hash("MySecurePassword123") {
        Ok(hash) => {
            println!("Hash generated successfully: {hash}");
        }
        Err(error) => {
            eprintln!("Error generating hash: {error}");
        }
    }
}
```

An incorrect password is not considered a processing error: `Password::verify()` returns `Ok(false)` in that case.

## 7. Best Practices

When implementing registration and authentication features, consider the following recommendations:

- Never store passwords in plain text.
- Store the hash produced by `Password::hash()` in the database.
- Use `Password::verify()` to validate credentials during sign-in.
- Do not directly compare the hashes of two passwords, since each hash generation uses a random salt.
- Do not expose hashes, passwords, or internal error details in HTTP responses.
- Protect authentication routes with HTTPS.
- Implement appropriate policies for password creation, changes, and recovery.
- Consider the server's processing capacity when customizing Argon2id parameters.

**Important:** the `security` module provides tools for password protection. It does not, by itself, implement a complete authentication system, user management, account recovery, or access authorization.

## 8. Next Steps

After implementing password protection, you can combine these features with other RustPress Web capabilities:

- [Authentication and Authorization](auth.md)
- [Sessions](sessions.md)
- [Middleware](middleware.md)
- [CSRF Protection](csrf.md)