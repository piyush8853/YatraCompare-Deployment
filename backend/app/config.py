import os
class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./yatracompare.db")
    SECRET_KEY = os.getenv("SECRET_KEY", "local-development-key-change-before-deploy")
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@yatracompare.local")
settings = Settings()
