<<<<<<< HEAD
=======

>>>>>>> 68bf2f0 (Initial commit - SkillGraph AI)
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

<<<<<<< HEAD
load_dotenv(override=True)

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-key")
=======
# Load .env from the main project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-key"
    )
>>>>>>> 68bf2f0 (Initial commit - SkillGraph AI)

    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_NAME = os.getenv("DB_NAME", "skillgraph_ai")

    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="mysql+pymysql",
        username=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
<<<<<<< HEAD
        database=DB_NAME
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
=======
        database=DB_NAME,
        query={"charset": "utf8mb4"}
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
>>>>>>> 68bf2f0 (Initial commit - SkillGraph AI)
