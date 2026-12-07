# 📇 Cadastro de Contatos

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)

Aplicação web em Django para cadastrar e gerenciar contatos telefônicos (CRUD completo), desenvolvida na disciplina de Engenharia de Software I.

## ✨ Funcionalidades

- Listagem de contatos com código do país, nome, sobrenome, telefone e marcação de favorito
- Cadastro e edição com formulários Django (`ModelForm` + `django-crispy-forms` com Bootstrap 5)
- Exclusão via requisição assíncrona
- Mensagens de sucesso e erro para cada operação
- Gerenciamento também pelo Django Admin

## 🚀 Como executar

### Opção 1 — script automático

```bash
git clone https://github.com/fabiovaleriano013/Cadastro-de-Contato.git
cd Cadastro-de-Contato/event-calendar
python makefile.py
```

O script cria o ambiente virtual, instala as dependências, aplica as migrações, pede a senha do superusuário e abre o sistema no navegador.

### Opção 2 — passo a passo

```bash
cd Cadastro-de-Contato/event-calendar
python -m venv venv
# Windows: venv\Scripts\activate  |  Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/contato/`.

### Variáveis de ambiente

Em desenvolvimento o projeto funciona sem configuração. Para produção, defina `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS` (veja `event-calendar/.env.example`).

## 🗂 Estrutura

```
event-calendar/
├── project/      # Configurações do Django
├── app/          # Model Contact, formulários, views e templates
├── makefile.py   # Script de configuração rápida
└── requirements.txt
```

## 👤 Autor

**Fábio Valeriano** — [github.com/fabiovaleriano013](https://github.com/fabiovaleriano013)
