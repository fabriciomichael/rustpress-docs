# Segurança de palavras-passe

O RustPress Web disponibiliza o módulo `security` para proteger palavras-passe através da geração e verificação de hashes utilizando o algoritmo **Argon2id**.

O Argon2id é um algoritmo de derivação de chaves concebido para proteger palavras-passe contra ataques de força bruta. Em vez de armazenar as palavras-passe originais, a aplicação deve guardar os respectivos hashes.

O módulo disponibiliza três elementos principais:

- `Password`: permite gerar e verificar hashes de palavras-passe.
- `PasswordConfig`: permite configurar os parâmetros utilizados pelo Argon2id.
- `PasswordError`: representa os erros que podem ocorrer durante a geração ou verificação dos hashes.

## 1. Importar o módulo

O módulo `security` faz parte da API pública do RustPress Web. Para utilizar as suas funcionalidades, basta importar os elementos necessários:

```rust
use rustpress_web::security::Password;
```

Para configurar os parâmetros do algoritmo, importe também `PasswordConfig`:

```rust
use rustpress_web::security::{Password, PasswordConfig};
```

Não é necessário adicionar directamente a dependência `argon2` ao `Cargo.toml` da aplicação para utilizar esta API.

## 2. Gerar um hash

Utilize `Password::hash()` para gerar um hash de uma palavra-passe.

O método recebe uma referência à palavra-passe e devolve um `Result<String, PasswordError>`.

```rust
use rustpress_web::security::Password;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let password = "MinhaSenhaSegura123";

    let hash = Password::hash(password)?;

    println!("Hash: {hash}");

    Ok(())
}
```

O RustPress utiliza Argon2id e gera automaticamente um salt aleatório para cada hash.

Consequentemente, a mesma palavra-passe pode produzir hashes diferentes em operações distintas. Isto é esperado e constitui uma característica importante da protecção das palavras-passe.

O hash gerado contém os parâmetros necessários para efectuar a verificação posteriormente.

## 3. Verificar uma palavra-passe

Para verificar se uma palavra-passe corresponde a um hash armazenado, utilize `Password::verify()`.

O método recebe a palavra-passe e o hash, devolvendo:

- `Ok(true)`: a palavra-passe corresponde ao hash.
- `Ok(false)`: a palavra-passe não corresponde ao hash.
- `Err(...)`: ocorreu um erro durante a validação ou o processamento do hash.

Exemplo:

```rust
use rustpress_web::security::Password;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let password = "MinhaSenhaSegura123";

    let hash = Password::hash(password)?;

    if Password::verify(password, &hash)? {
        println!("Palavra-passe correcta!");
    } else {
        println!("Palavra-passe incorrecta!");
    }

    Ok(())
}
```

A verificação utiliza o salt e os parâmetros incluídos no próprio hash. Não é necessário guardar ou fornecer o salt separadamente.

## 4. Configuração do Argon2id

Por predefinição, o RustPress utiliza os seguintes parâmetros:

| Parâmetro | Valor predefinido | Descrição |
|---|---:|---|
| `memory_cost` | 19 456 KiB | Quantidade de memória utilizada pelo algoritmo. |
| `time_cost` | 2 | Número de iterações. |
| `parallelism` | 1 | Número de unidades de processamento em paralelo. |
| `output_length` | 32 bytes | Tamanho do hash gerado. |

Estes valores são definidos através de `PasswordConfig`.

### Utilizar uma configuração personalizada

Quando necessário, pode definir os parâmetros do Argon2id e utilizar `Password::hash_with_config()`:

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
        "MinhaSenhaSegura123",
        config,
    )?;

    println!("Hash: {hash}");

    Ok(())
}
```

A configuração deve ter em conta os recursos disponíveis no servidor e o nível de resistência pretendido.

Reduzir os parâmetros relativamente aos valores predefinidos pode diminuir a resistência dos hashes a ataques de força bruta.

### Limites de configuração

O RustPress aplica limites aos parâmetros para evitar configurações excessivas:

| Parâmetro | Limite máximo |
|---|---:|
| `memory_cost` | 262 144 KiB |
| `time_cost` | 10 |
| `parallelism` | 8 |
| `output_length` | 64 bytes |

Os parâmetros também têm de respeitar as regras internas do Argon2. Valores iguais a zero não são aceites.

## 5. Limites de entrada e validação

Para limitar o consumo de recursos durante o processamento, o módulo aplica limites às palavras-passe e aos hashes recebidos.

- **Palavras-passe:** máximo de 1 024 bytes.
- **Hashes:** máximo de 512 bytes durante a verificação.
- **Tamanho de saída:** máximo de 64 bytes.

A validação do tamanho das palavras-passe é efectuada em bytes, não em número de caracteres. Por isso, caracteres Unicode podem ocupar mais do que um byte.

Durante a verificação, o RustPress aceita apenas hashes que utilizem Argon2id, versão 19, e cujos parâmetros estejam dentro dos limites definidos pelo framework.

Hashes com outros algoritmos, versões não suportadas ou parâmetros excessivos são rejeitados.

## 6. Tratamento de erros

Os métodos `Password::hash()`, `Password::hash_with_config()` e `Password::verify()` devolvem resultados do tipo `Result`.

O módulo disponibiliza `PasswordError` para representar situações como:

- Falha na criação dos parâmetros do Argon2.
- Falha na geração do hash.
- Formato de hash inválido.
- Falha durante a verificação.
- Palavra-passe demasiado longa.
- Algoritmo ou versão não suportados.
- Parâmetros de hash fora dos limites permitidos.
- Hash demasiado longo.
- Tamanho de saída superior ao limite.

Pode utilizar `?` para propagar estes erros ou tratá-los explicitamente com `match`:

```rust
use rustpress_web::security::Password;

fn main() {
    match Password::hash("MinhaSenhaSegura123") {
        Ok(hash) => {
            println!("Hash gerado com sucesso: {hash}");
        }
        Err(error) => {
            eprintln!("Erro ao gerar o hash: {error}");
        }
    }
}
```

Uma palavra-passe incorrecta não é considerada um erro de processamento: `Password::verify()` devolve `Ok(false)` nesse caso.

## 7. Boas práticas

Ao implementar funcionalidades de registo e autenticação, tenha em consideração as seguintes recomendações:

- Nunca armazene palavras-passe em texto simples.
- Guarde na base de dados o hash produzido por `Password::hash()`.
- Utilize `Password::verify()` para validar as credenciais durante o início de sessão.
- Não tente comparar directamente os hashes de duas palavras-passe, uma vez que cada geração utiliza um salt aleatório.
- Não exponha hashes, palavras-passe ou detalhes internos dos erros nas respostas HTTP.
- Proteja as rotas de autenticação com HTTPS.
- Implemente políticas adequadas para criação, alteração e recuperação de palavras-passe.
- Considere a capacidade de processamento do servidor ao personalizar os parâmetros do Argon2id.

**Importante:** o módulo `security` fornece ferramentas para protecção de palavras-passe. Não implementa, por si só, um sistema completo de autenticação, gestão de utilizadores, recuperação de contas ou autorização de acesso.

## 8. Próximos passos

Depois de implementar a protecção de palavras-passe, pode combinar estas funcionalidades com os restantes recursos do RustPress Web:

- [Autenticação e autorização](auth.md)
- [Sessões](sessions.md)
- [Middleware](middleware.md)
- [Protecção CSRF](csrf.md)