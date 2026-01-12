from pathlib import Path

PROJECT_STRUCTURE = [
    "app/api/v1",
    "app/core",
    "app/services",
    "app/repositories",
    "app/db",
    "app/integrations/payos",
    "app/schema",
    "tests",
]

FILES = [
    "app/main.py",

    "app/api/v1/auth.py",
    "app/api/v1/users.py",
    "app/api/v1/health.py",

    "app/core/config.py",
    "app/core/security.py",
    "app/core/constants.py",

    "app/services/auth_service.py",
    "app/services/user_service.py",

    "app/repositories/user_repo.py",

    "app/db/base.py",
    "app/db/session.py",

    "app/integrations/payos/client.py",
    "app/integrations/payos/webhook.py",

    ".env.example",
    "README.md",
    "pyproject.toml",
]


def create_dirs():
    for dir_path in PROJECT_STRUCTURE:
        Path(dir_path).mkdir(parents=True, exist_ok=True)


def create_files():
    for file_path in FILES:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)


def main():
    create_dirs()
    create_files()
    print("✅ Project structure initialized successfully")


if __name__ == "__main__":
    main()
