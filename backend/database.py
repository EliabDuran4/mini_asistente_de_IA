from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os



# Configuración de conexión a SQL Server con autenticación de Windows
SERVER = r"LAPTOP-GHIS2I3K\SQLEXPRESS"
DATABASE = "assistant_mini_ia"
DRIVER = "ODBC Driver 17 for SQL Server"

# Cargar las variables del archivo .env
load_dotenv()

# Cadena de conexión
connection_string = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}?driver={DRIVER}&trusted_connection=yes"
)

# Crear motor y sesión
try:
    engine = create_engine(connection_string)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base = declarative_base()
    print("✅ Conectado correctamente a SQL Server con autenticación de Windows")
except Exception as e:
    print("❌ Error de conexión:", e)


