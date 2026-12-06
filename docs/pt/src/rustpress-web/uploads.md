# Uploads de ficheiros

O RustPress Web disponibiliza suporte para receber ficheiros através de pedidos HTTP com o formato `multipart/form-data`.

O sistema de uploads permite configurar limites de tamanho, quantidade de ficheiros, quantidade de campos de texto e diretório de armazenamento.

Os ficheiros recebidos são guardados com nomes gerados pelo framework, enquanto o nome original é preservado apenas como metadado.

## 1. Ativar os uploads

Antes de receber ficheiros, é necessário ativar a funcionalidade através de `App::use_uploads()`.

```rust
use rustpress_web::{
    App,
    upload::UploadConfig,
};

let mut app = App::new();

// Ativar uploads.
app.use_uploads(UploadConfig::default())?;
```

Por predefinição, os ficheiros são guardados no diretório `storage/uploads`.

A configuração é validada antes de ser aplicada à aplicação.

## 2. Configurar limites

A estrutura `UploadConfig` permite personalizar os limites de upload.

```rust
use rustpress_web::upload::UploadConfig;

let config = UploadConfig::new("storage/uploads")
    .with_max_total_size(50 * 1024 * 1024)
    .with_max_file_size(20 * 1024 * 1024)
    .with_max_files(10)
    .with_max_fields(40)
    .with_max_field_size(128 * 1024);
```

Neste exemplo:

- O tamanho máximo total do pedido é 50 MB.
- Cada ficheiro pode ter até 20 MB.
- Cada pedido pode conter até 10 ficheiros.
- Cada pedido pode conter até 40 campos de texto.
- Cada campo de texto pode ter até 128 KB.

Todos os tamanhos são definidos em bytes.

### Valores predefinidos

| Opção | Valor predefinido |
|---|---:|
| Diretório | `storage/uploads` |
| Tamanho total do pedido | 25 MB |
| Tamanho máximo por ficheiro | 10 MB |
| Número máximo de ficheiros | 5 |
| Número máximo de campos de texto | 32 |
| Tamanho máximo por campo de texto | 64 KB |

Podes utilizar `UploadConfig::default()` para manter estes valores.

## 3. Criar um formulário HTML

Para enviar ficheiros, o formulário HTML deve utilizar o atributo `enctype="multipart/form-data"`.

```html
<form
    method="POST"
    action="/upload"
    enctype="multipart/form-data"
>
    <label for="avatar">
        Selecionar imagem
    </label>

    <input
        type="file"
        id="avatar"
        name="avatar"
        accept="image/*"
    >

    <button type="submit">
        Enviar ficheiro
    </button>
</form>
```

O atributo `name` identifica o campo utilizado para localizar o ficheiro no pedido.

## 4. Receber um ficheiro

Depois de ativar os uploads, podes utilizar `Request::file()` para obter o primeiro ficheiro associado a determinado campo.

```rust
use rustpress_web::{
    App,
    Request,
    Response,
    upload::UploadConfig,
};

let mut app = App::new();

app.use_uploads(UploadConfig::default())?;

app.post("/upload", |request: Request, _response: Response| {
    let Some(file) = request.file("avatar") else {
        return Ok(
            Response::new()
                .status(400)
                .html("Nenhum ficheiro foi enviado.")
        );
    };

    let filename = file.stored_name().to_owned();

    Ok(Response::html(format!(
        "Ficheiro recebido: {filename}"
    )))
})?;
```

O método `file()` devolve `Option<&UploadedFile>`:

- `Some(file)` quando existe um ficheiro associado ao campo.
- `None` quando não existe nenhum ficheiro com esse nome.

## 5. Consultar os metadados

A estrutura `UploadedFile` disponibiliza métodos para consultar as informações do ficheiro recebido.

```rust
if let Some(file) = request.file("avatar") {
    println!("Campo: {}", file.field_name());
    println!("Nome original: {:?}", file.original_name());
    println!("Nome guardado: {}", file.stored_name());
    println!("Caminho: {:?}", file.path());
    println!("Tipo MIME: {:?}", file.content_type());
    println!("Tamanho: {} bytes", file.size());
}
```

Os métodos disponíveis são:

| Método | Descrição |
|---|---|
| `field_name()` | Nome do campo do formulário. |
| `original_name()` | Nome original enviado pelo cliente. |
| `stored_name()` | Nome utilizado para guardar o ficheiro. |
| `path()` | Caminho do ficheiro armazenado. |
| `content_type()` | Tipo MIME declarado pelo cliente. |
| `size()` | Tamanho do ficheiro em bytes. |

Os valores `original_name()` e `content_type()` são metadados fornecidos pelo cliente. Não devem ser considerados provas de que o conteúdo é seguro.

## 6. Receber vários ficheiros

Para consultar todos os ficheiros enviados num pedido, utiliza `Request::files()`.

```rust
app.post("/upload/multiple", |request: Request, _response: Response| {
    let files = request.files();

    if files.is_empty() {
        return Ok(
            Response::new()
                .status(400)
                .html("Nenhum ficheiro foi enviado.")
        );
    }

    let mut result = String::from("Ficheiros recebidos:");

    for file in files {
        result.push_str(&format!(
            "<p>{}</p>",
            file.stored_name()
        ));
    }

    Ok(Response::html(result))
})?;
```

O método `files()` devolve uma referência a uma lista de `UploadedFile`.

A quantidade máxima de ficheiros pode ser controlada através de `with_max_files()`.

## 7. Processar campos de texto

Um pedido `multipart/form-data` também pode incluir campos de texto.

Podes consultar esses campos através de `Request::form()`.

```rust
app.post("/profile", |request: Request, _response: Response| {
    let fields = request.form();

    for (name, value) in fields {
        println!("{name}: {value}");
    }

    Ok(Response::html("Dados recebidos."))
})?;
```

O método devolve uma lista de pares `(String, String)` e preserva a ordem dos campos, incluindo campos com nomes repetidos.

## 8. Armazenamento dos ficheiros

O RustPress Web gera automaticamente um nome UUID para cada ficheiro recebido, evitando utilizar diretamente o nome fornecido pelo cliente como nome de armazenamento.

Por exemplo, um ficheiro enviado como `foto.png` pode ser guardado com um nome semelhante a:

```text
550e8400-e29b-41d4-a716-446655440000
```

O nome gerado não preserva a extensão original. O nome original continua disponível através de `original_name()`.

O caminho completo pode ser consultado através de `path()`.

Os diretórios são criados automaticamente quando necessário.

Durante a escrita, o sistema utiliza ficheiros temporários com a extensão `.part`. Depois de o ficheiro ser escrito com sucesso, é movido para o nome de armazenamento definitivo.

Se o processamento de `multipart/form-data` falhar, os ficheiros criados durante esse processamento são removidos.

## 9. Tratamento de erros e limites

O sistema valida os limites definidos em `UploadConfig`.

Entre as situações tratadas encontram-se:

- Tamanho máximo total do pedido excedido.
- Tamanho máximo de ficheiro excedido.
- Tamanho máximo de campo de texto excedido.
- Número máximo de ficheiros excedido.
- Número máximo de campos de texto excedido.
- Erros no processamento de `multipart/form-data`.
- Erros ao criar ou guardar ficheiros.
- Configurações inválidas.

Os pedidos que excedem os limites de tamanho recebem uma resposta HTTP `413 Payload Too Large`.

Pedidos com quantidade excessiva de ficheiros ou campos de texto recebem uma resposta `400 Bad Request`.

Erros de processamento de `multipart/form-data` também recebem uma resposta `400 Bad Request`, enquanto erros de armazenamento são tratados como `500 Internal Server Error`.

Se os uploads não estiverem ativados, os pedidos `multipart/form-data` não podem ser processados como uploads e recebem uma resposta `400 Bad Request`.

## 10. Boas práticas de segurança

Ao implementar uploads numa aplicação, recomenda-se:

- Definir limites de tamanho adequados.
- Limitar a quantidade de ficheiros por pedido.
- Validar o conteúdo real dos ficheiros no código da aplicação.
- Não confiar exclusivamente na extensão ou no tipo MIME enviado pelo cliente.
- Evitar utilizar o nome original como caminho de armazenamento.
- Não expor diretamente diretórios privados de uploads através de ficheiros estáticos.
- Controlar quem pode enviar e consultar ficheiros.
- Considerar mecanismos adicionais de análise de ficheiros quando necessário.

O sistema de uploads do RustPress Web fornece limites e armazenamento, mas a validação específica dos formatos e das permissões deve ser implementada pela aplicação.

## Resumo

| API | Descrição |
|---|---|
| `App::use_uploads()` | Ativa o processamento de uploads. |
| `UploadConfig::new()` | Cria uma configuração personalizada. |
| `UploadConfig::default()` | Utiliza os limites predefinidos. |
| `with_max_total_size()` | Define o tamanho total máximo. |
| `with_max_file_size()` | Define o tamanho máximo por ficheiro. |
| `with_max_files()` | Define a quantidade máxima de ficheiros. |
| `with_max_fields()` | Define a quantidade máxima de campos de texto. |
| `with_max_field_size()` | Define o tamanho máximo por campo de texto. |
| `Request::file()` | Obtém um ficheiro pelo nome do campo. |
| `Request::files()` | Obtém todos os ficheiros recebidos. |
| `Request::form()` | Obtém os campos do formulário. |

Com estas funcionalidades, o RustPress Web permite integrar uploads de ficheiros nas aplicações de forma configurável e controlada.