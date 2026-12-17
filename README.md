# Sistema Academia — API Back-End

**Atividade Final — Desenvolvimento WEB**
Universidade Estadual da Paraíba (UEPB) — Campus V
Curso de Tecnologia em Análise e Desenvolvimento de Sistemas
Professor: Prof. Dr. Gabriel de Sá

---

## Tema

**Academia.** A API gerencia os **planos** oferecidos por uma academia (musculação, crossfit, box, jiu-jitsu e muay-thai) e o cadastro/login de usuários.

- **Recurso principal:** `/planos` (arquivo `data/planos.json`)
- **Campos específicos do tema:** `idade_minima` e `modalidade` (além de `id`, `nome` e `preco`)
- **Middleware exclusivo do tema:** `validar_idade_minima_modalidade`

## Integrantes

| Nome completo |
|---|
| Douglas Henrique Medeiros Serrano de Araujo |
| Rafael Farias da Silva |
| Jose Miguel da Silva Nobrega |
| Arthur Borges Queiroz |
| Marcos Wesley Sabino Wanderley Da Silva |

Todos os integrantes estão cadastrados em `data/usuarios.json`.

## Tecnologias

- Python 3.9 ou superior
- Flask
- Flask-CORS
- Dados persistidos em arquivos JSON (pasta `data/`)

## Como rodar o servidor

```bash
# 1. Clonar o repositório
git clone https://github.com/douglas-henrik/sistema-academia
cd sistema-academia

# 2. Criar e ativar o ambiente virtual
python -m venv venv
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Linux/Mac:
source venv/bin/activate

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Iniciar o servidor
python main.py
```

O servidor sobe em `http://127.0.0.1:5000`.

## Estrutura do projeto

```
sistema-academia/
├── data/
│   ├── planos.json          # planos da academia
│   └── usuarios.json        # usuários (todos os integrantes)
├── middlewares/
│   └── validacoes.py        # todos os middlewares (decoradores)
├── prints/                  # capturas dos testes
├── routes/
│   ├── planos.py            # rotas de /planos
│   └── usuarios.py          # rotas de /usuarios e /login
├── utils/
│   └── conectar_db.py       # leitura/gravação dos JSONs e geração de id
├── main.py                  # servidor, CORS e log global
└── requirements.txt
```

## Middlewares globais

| Middleware | Descrição |
|---|---|
| **CORS** | `CORS(app)` (Flask-CORS) libera requisições de outras origens |
| **JSON** | Leitura do corpo em JSON via `request.get_json()` (nativo do Flask) |
| **Log global** | `@app.before_request` imprime no terminal: nome do projeto/grupo, horário, método e rota |

Exemplo de saída no terminal:

```
[Sistema Academia - Douglas, Rafael, Arthur, Miguel, Wesley] 12/12/2026 14:24:04 - GET /planos
```

## Rotas e middlewares

| Rota | Middleware(s) | Respostas |
|---|---|---|
| `GET /planos` | `verificar_arquivo` | 200, 500 |
| `GET /planos/<id>` | `verificar_arquivo` + `validar_id` | 200, 400, 404, 500 |
| `POST /planos` | `verificar_arquivo` + `validar_planos` + `validar_idade_minima_modalidade` | 201, 400, 500 |
| `PUT /planos/<id>` | `verificar_arquivo` + `validar_id` + `validar_planos` + `validar_idade_minima_modalidade` | 200, 400, 404, 500 |
| `DELETE /planos/<id>` | `verificar_arquivo` + `validar_id` | 200, 400, 404, 500 |
| `POST /usuarios` | `verificar_arquivo` + `validar_usuarios` | 201, 400, 409, 500 |
| `POST /login` | `verificar_arquivo` + `validar_login` | 200, 400, 401, 500 |

### O que cada middleware faz

| Middleware | Regra | Bloqueio |
|---|---|---|
| `verificar_arquivo(nome)` | Confere se o arquivo JSON existe no disco | 500 |
| `validar_id` | O `id` da URL deve ser numérico | 400 |
| `validar_planos` | Corpo deve ser um JSON; `nome` preenchido; `preco` numérico e maior que 0 | 400 |
| `validar_idade_minima_modalidade` (**tema**) | `idade_minima` deve ser inteiro **>= 15**; `modalidade` deve ser uma de: `musculacao`, `crossfit`, `box`, `jiu-jitsu`, `muay-thai` | 400 |
| `validar_usuarios` | `nome` preenchido; `email` com texto antes e depois do `@`; `senha` com no mínimo 6 caracteres | 400 |
| `validar_login` | `email` e `senha` obrigatórios no corpo | 400 |

## Exemplos de requisição

### Cadastrar plano — `POST /planos`

```json
{
  "nome": "Plano Kick-Box",
  "preco": 80,
  "idade_minima": 17,
  "modalidade": "muay-thai"
}
```

Resposta `201`:

```json
{ "Mensagem": "Plano criado com sucesso" }
```

### Cadastrar usuário — `POST /usuarios`

```json
{
  "nome": "Jose Miguel da Silva Nobrega",
  "email": "josemiguel@gmail.com",
  "senha": "123456"
}
```

Resposta `201`:

```json
{ "Mensagem": "Usuario cadastrado com sucesso" }
```

E-mail já cadastrado retorna `409`.

### Login — `POST /login`

```json
{
  "email": "rafael@gmail.com",
  "senha": "123456"
}
```

Resposta `200` (a senha não é exposta):

```json
{ "Conta": "Rafael Farias da Silva", "Mensagem": "Login realizado com sucesso" }
```

Credenciais incorretas retornam `401`.

## Dados de teste

`data/planos.json` contém 5 planos populados e `data/usuarios.json` contém os 5 integrantes do grupo. As senhas são fictícias, usadas apenas para teste.

## Prints dos testes

Capturas dos testes feitas no cliente de API e do terminal, disponíveis na pasta [`prints/`](prints/).

### Sucesso (200 / 201)

**Cadastro de usuário (201)**

![Usuário cadastrado](prints/Usuario%20Cadastrado.png)

**Login realizado (200)**

![Login realizado](prints/Login%20Realizado.png)

### Bloqueios por middleware (400)

**Middleware de planos — nome vazio**

![Nome vazio](prints/Middleware%20de%20planos%20-%20Nome%20vazio.png)

**Middleware de planos — preço zerado**

![Preço zerado](prints/Middleware%20de%20planos%20-%20Preco%20zerado.png)

**Middleware do tema — modalidade inválida**

![Modalidade inválida](prints/Middleware%20do%20tema%20-%20Modalidade%20invalida.png)

### Login inválido (401)

![Login inválido](prints/Login%20Invalido.png)

### Log no terminal com o nome do grupo

![Log no terminal](prints/Log%20no%20terminal.png)

## Front-End

O arquivo `front/index.html` carrega toda a parte da interface, ao abrir ele fará uma requisição a API do sistema. Por isso, para que tudo funcione, rode o servidor e depois abra/recarregue a interface.
