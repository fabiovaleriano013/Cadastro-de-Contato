"""Script de configuração rápida do projeto (Windows, Linux e macOS).

Cria o ambiente virtual, instala as dependências, aplica as migrações,
cria um superusuário e inicia o servidor de desenvolvimento.

Uso:
    python makefile.py

A senha do superusuário é lida da variável de ambiente
DJANGO_SUPERUSER_PASSWORD; se ela não existir, o script pergunta no terminal.
"""

import getpass
import os
import subprocess
import sys
import time
import webbrowser

VENV_DIR = "venv"
REQUIREMENTS_FILE = "requirements.txt"
BIN_DIR = "Scripts" if os.name == "nt" else "bin"

SUPERUSER_USERNAME = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
SUPERUSER_EMAIL = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@example.com")


def venv_exe(name):
    return os.path.join(VENV_DIR, BIN_DIR, name)


def create_venv():
    """Cria o ambiente virtual, se ainda não existir."""
    if not os.path.exists(VENV_DIR):
        print("Criando ambiente virtual...")
        subprocess.run([sys.executable, "-m", "venv", VENV_DIR], check=True)
    else:
        print("Ambiente virtual já existe.")


def install_requirements():
    """Instala as dependências do requirements.txt."""
    print("Instalando dependências...")
    subprocess.run([venv_exe("pip"), "install", "-r", REQUIREMENTS_FILE], check=True)


def migrate():
    """Cria as tabelas do banco de dados."""
    print("Aplicando migrações...")
    subprocess.run([venv_exe("python"), "manage.py", "migrate"], check=True)


def create_superuser():
    """Cria o superusuário (ignora se já existir)."""
    password = os.environ.get("DJANGO_SUPERUSER_PASSWORD") or getpass.getpass(
        f"Senha para o superusuário '{SUPERUSER_USERNAME}': "
    )
    env = {**os.environ, "DJANGO_SUPERUSER_PASSWORD": password}
    print("Criando superusuário...")
    subprocess.run(
        [
            venv_exe("python"), "manage.py", "createsuperuser", "--noinput",
            "--username", SUPERUSER_USERNAME, "--email", SUPERUSER_EMAIL,
        ],
        env=env,
    )


def run_django_server():
    """Inicia o servidor e abre o navegador."""
    print("Iniciando o servidor Django...")
    server_process = subprocess.Popen([venv_exe("python"), "manage.py", "runserver"])
    time.sleep(5)
    webbrowser.open("http://127.0.0.1:8000")
    server_process.wait()


def main():
    create_venv()
    install_requirements()
    migrate()
    create_superuser()
    run_django_server()


if __name__ == "__main__":
    main()
