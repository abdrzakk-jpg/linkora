

from time import sleep
from app.utils.colors import pred
from app.core.logger import logger
from app.core.config import settings as env
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import OperationalError

# pattern for clear URL: "postgresql://<username>:<password>@<ip-address>/<database-name>"
SQLALCHMY_DATABASE_URL = f"postgresql://{env.DB_USERNAME}:{env.DB_PASSWORD}@{env.DB_HOSTNAME}:{env.DB_PORT}/{env.DB_NAME}"

#* create `sqlalchemy` engine & Check Connection

is_connected = False
engine = create_engine(SQLALCHMY_DATABASE_URL)
while (is_connected!=True):
    try:
        engine.connect() # force engine to connect
        is_connected=True
        logger.success("DataBase Connection Successded !")
        
    except OperationalError as exc: # Catch Connection Faliure
        logger.error("DB Connection Error, Retrying ...")
        pred("DB Connection Error, Retrying ...")
        sleep(3)

#* create `sqlalchemy` session
SessionLocal = sessionmaker(bind=engine, autoflush=False)

        
#* define `Base` for Models
Base = declarative_base()