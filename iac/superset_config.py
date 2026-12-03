import os

# Chave secreta obtida do .env
SECRET_KEY = os.environ.get("SUPERSET_SECRET_KEY", "chave_secreta_padrao_trocar_em_producao_ufes_ct12")

# Conexão com o banco de metadados PostgreSQL
POSTGRES_USER = os.environ.get("POSTGRES_USER", "superset")
POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "superset_secure_pass")
POSTGRES_DB = os.environ.get("POSTGRES_DB", "superset")
SQLALCHEMY_DATABASE_URI = f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}@db:5432/{POSTGRES_DB}"

# Configuração do Redis para Cache e Celery (tarefas assíncronas)
REDIS_HOST = "redis"
REDIS_PORT = 6379

CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_DEFAULT_TIMEOUT": 300,
    "CACHE_KEY_PREFIX": "superset_",
    "CACHE_REDIS_HOST": REDIS_HOST,
    "CACHE_REDIS_PORT": REDIS_PORT,
    "CACHE_REDIS_DB": 1,
}

DATA_CACHE_CONFIG = CACHE_CONFIG

class CeleryConfig:
    broker_url = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"
    imports = ("superset.sql_lab", "superset.tasks.scheduler")
    result_backend = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"

CELERY_CONFIG = CeleryConfig

# Habilita upload de arquivos CSV e Excel (.xlsx / .xls) nos bancos de dados permitidos
PREVENT_UNSAFE_DB_CONNECTIONS = False
CSV_EXTENSIONS = {"csv", "tsv", "txt"}
EXCEL_EXTENSIONS = {"xlsx", "xls"}
ALLOWED_EXTENSIONS = CSV_EXTENSIONS | EXCEL_EXTENSIONS

# Habilita recursos úteis em laboratório acadêmico
FEATURE_FLAGS = {
    "ENABLE_TEMPLATE_PROCESSING": True,
    "DASHBOARD_NATIVE_FILTERS": True,
    "ALERT_REPORTS": True,
}

# Idioma padrão (Português do Brasil disponível na interface)
BABEL_DEFAULT_LOCALE = "pt_BR"
LANGUAGES = {
    "en": {"flag": "us", "name": "English"},
    "pt_BR": {"flag": "br", "name": "Português (Brasil)"},
}
