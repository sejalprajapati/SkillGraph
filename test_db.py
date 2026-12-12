
from sqlalchemy import create_engine, text
from config import Config

try:

    engine = create_engine(
        Config.SQLALCHEMY_DATABASE_URI,
        pool_pre_ping=True
    )

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT DATABASE(), VERSION()")
        )

        database, version = result.fetchone()

        print("MYSQL CONNECTION SUCCESSFUL!")
        print("Database:", database)
        print("MySQL Version:", version)

except Exception as error:

    print("MYSQL CONNECTION FAILED!")
    print("Error:", error)
