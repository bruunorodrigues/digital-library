# 📚 Biblioteca Digital

Uma API desenvolvida com Flask e Supabase para gerenciar uma biblioteca digital. Permite cadastrar livros, usuários, funcionários e registrar empréstimos de livros.

---

## 🚀 Tecnologias Usadas

- [Python 3.10+](https://www.python.org/)
- [Flask](https://flask.palletsprojects.com/)
- [Supabase](https://supabase.io/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## ⚙️ Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/seuusuario/biblioteca_digital.git
cd biblioteca_digital
```

### 2. Crie e ative um ambiente virtual

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Crie um arquivo `.env`

No diretório raiz, crie um arquivo chamado `.env` com o seguinte conteúdo:

```env
SUPABASE_URL=https://seuprojeto.supabase.co
SUPABASE_KEY=sua-supabase-key
PORT=3000
```

> Substitua com suas credenciais reais do Supabase.

### 5. Execute o servidor

```bash
python app.py
```

O servidor será iniciado em `http://localhost:3000`.

---

## 📡 Rotas disponíveis

### 🔁 Teste
- `GET /ping`  
  Verifica se o servidor está online.

---

### 📚 Livros

- `POST /books`  
  Adiciona um livro.
  ```json
  {
    "name": "Nome do livro",
    "author": "Autor",
    "publisher": "Editora",
    "released_date": "2023-01-01",
    "isbn": "1234567890",
    "literary_genre": "Ficção",
    "age_rating": 12
  }
  ```

- `DELETE /books/<id>`  
  Remove um livro pelo ID.

---

### 👤 Usuários

- `POST /users`  
  Adiciona um usuário.
  ```json
  {
    "name": "Fulano",
    "email": "fulano@email.com",
    "phone_number": "11999999999"
  }
  ```

- `DELETE /users/<id>`  
  Remove um usuário pelo ID.

---

### 🧑‍💼 Funcionários

- `POST /employees`  
  Adiciona um funcionário.
  ```json
  {
    "name": "Funcionário A",
    "registration_number": "ABC123"
  }
  ```

- `DELETE /employees/<id>`  
  Remove um funcionário pelo ID.

---

### 📖 Empréstimos

- `POST /rented_books`  
  Registra um novo empréstimo de livro.
  ```json
  {
    "id_user": 1,
    "id_book": 1,
    "id_employee": 1,
    "rented_in": "2025-08-06",
    "returned_in": "2025-08-13"
  }
  ```

- `GET /consult_rented_books`  
  Lista todos os livros alugados.

---

## ✅ Validações

A API valida:
- Se o usuário, livro e funcionário existem.
- Se o livro está disponível para aluguel.

---

## 📄 Licença


Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e compartilhar.

---

### LinkedIn

🔗 Conecte-se comigo no [LinkedIn](https://www.linkedin.com/in/bruno-rodrigues-923a61155)
