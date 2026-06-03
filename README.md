# 🛒 Supermercado Online

Sistema web de gerenciamento de listas de compras de supermercado, desenvolvido com Flask e MySQL.

---

## 📋 Descrição do Sistema

O **Supermercado Online** é uma aplicação web que permite ao usuário criar e gerenciar listas de compras personalizadas. O usuário pode se cadastrar, fazer login, navegar pelos produtos disponíveis, criar listas e adicionar ou remover itens com controle de quantidade.

---

## 🚀 Tecnologias Utilizadas

| Tecnologia | Versão | Descrição |
|---|---|---|
| Python | 3.12 | Linguagem principal |
| Flask | 3.1.3 | Framework web |
| MySQL | 8.0 | Banco de dados relacional |
| PyMySQL | 1.2.0 | Conector Python → MySQL |
| Gunicorn | 23.0.0 | Servidor WSGI para produção |
| Docker | — | Containerização da aplicação |
| Docker Compose | — | Orquestração dos containers |
| python-dotenv | 1.2.2 | Gerenciamento de variáveis de ambiente |

---

## ✅ Funcionalidades Principais

- **Autenticação:** cadastro e login de usuários
- **Catálogo de Produtos:** visualização de produtos disponíveis
- **Listas de Compras:** criação, edição e exclusão de listas personalizadas
- **Gerenciamento de Itens:** adicionar, remover e ajustar quantidade de itens nas listas
- **Segurança de Sessão:** cada usuário acessa somente suas próprias listas

---

## 🖼️ Prints das Telas

> Adicione aqui prints das telas principais do sistema (login, cadastro, index, listas, etc.)

| Tela de Login | Tela de Produtos |
|---|---|
| *(print aqui)* | *(print aqui)* |

| Tela de Listas | Tela de Itens |
|---|---|
| *(print aqui)* | *(print aqui)* |

---

## 📁 Estrutura de Pastas

```
supermercado/
├── app.py                  # Arquivo principal — rotas Flask
├── connection.py           # Conexão com o banco de dados
├── requirements.txt        # Dependências Python
├── Dockerfile              # Imagem Docker da aplicação
├── docker-compose.yml      # Orquestração dos containers
├── .env                    # Variáveis de ambiente (não commitar)
├── .env.example            # Modelo do arquivo .env
├── .gitignore              # Arquivos ignorados pelo Git
├── .dockerignore           # Arquivos ignorados pelo Docker
├── README.md               # Documentação do projeto
├── GUIA_USUARIO.md         # Guia para o usuário final
├── database/
│   ├── script.sql          # Script de criação do banco
│   └── repository.py       # Repositórios (acesso ao banco)
└── templates/
    ├── login.html
    ├── cadastro.html
    ├── index.html
    ├── lista.html
    ├── lista_itens.html
    └── atualizar_lista.html
```

---

## ⚙️ Como Instalar o Projeto

### Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) instalado
- [Docker Compose](https://docs.docker.com/compose/install/) instalado
- [Git](https://git-scm.com/) instalado

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/supermercado.git
cd supermercado
```

### 2. Configure o arquivo `.env`

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```bash
nano .env
# ou
code .env
```

---

## 🔧 Como Configurar o `.env`

O arquivo `.env` contém as variáveis de ambiente necessárias para a aplicação funcionar. Baseie-se no `.env.example`:

```env
DB_HOST=mysql            # Nome do serviço MySQL no Docker Compose
DB_USER=gui              # Usuário do banco de dados
DB_PASSWORD=senha123     # Senha do banco de dados
DB_NAME=supermercado     # Nome do banco de dados

SECRET_KEY=minha-chave-secreta   # Chave secreta do Flask (use algo aleatório e longo)

FLASK_ENV=production     # Ambiente da aplicação
```

> ⚠️ **Nunca commite o arquivo `.env` real no GitHub.** Ele está no `.gitignore` por segurança.

---

## 🐳 Como Rodar com Docker

### Subir todos os containers

```bash
docker compose up -d
```

### Verificar se os containers estão rodando

```bash
docker compose ps
```

### Ver logs da aplicação

```bash
docker compose logs -f web
```

### Parar os containers

```bash
docker compose down
```

### Parar e remover volumes (apaga o banco)

```bash
docker compose down -v
```

---

## 🌐 Como Acessar o Sistema

### Localmente

Após subir os containers, acesse:

```
http://localhost:5000
```

### AWS EC2

Substitua pelo IP público da sua instância:

```
http://IP_PUBLICO_DA_INSTANCIA:5000
```

---

## 🐋 Imagem no Docker Hub

A imagem está publicada no Docker Hub:

```
docker pull guimachado2/supermercado:latest
```

🔗 [Ver imagem no Docker Hub](https://hub.docker.com/r/guimachado2/supermercado)

---

## ☁️ AWS EC2 — Passos para Deploy

1. Crie uma instância EC2 (Ubuntu 22.04 recomendado)
2. Libere a porta `5000` no Security Group
3. Conecte-se via SSH:
   ```bash
   ssh -i sua-chave.pem ubuntu@IP_PUBLICO
   ```
4. Instale Docker e Docker Compose:
   ```bash
   sudo apt update
   sudo apt install -y docker.io docker-compose-plugin
   sudo usermod -aG docker ubuntu
   ```
5. Clone o projeto e suba os containers:
   ```bash
   git clone https://github.com/seu-usuario/supermercado.git
   cd supermercado
   cp .env.example .env
   docker compose up -d
   ```

---

## 👨‍💻 Autor

Desenvolvido por **Guilherme Machado** — projeto acadêmico.
