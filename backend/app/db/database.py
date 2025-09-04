import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database connection configuration
# Get database URL from environment variable or use default
DATABASE_URL = os.getenv("DATABASE_URL")

# If DATABASE_URL is not set, construct it from individual components
if not DATABASE_URL:
    # Get individual database connection parameters
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "aiphonedb")
    DB_USER = os.getenv("DB_USER", "aiphone")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres123")

    # Database configuration
    # DB_HOST=127.0.0.1
    # DB_PORT=5432
    # DB_NAME=aiphonedb
    # DB_USER=aiphone
    # DB_PASSWORD=postgres123
    # DATABASE_URL=postgresql://aiphone:postgres123@127.0.0.1:5432/aiphonedb
    
    # Construct the database URL
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Alternatively, you can use SQLAlchemy's URL creation
# DATABASE_URL = URL.create(
#     drivername="postgresql",
#     username=DB_USER,
#     password=DB_PASSWORD,
#     host=DB_HOST,
#     port=DB_PORT,
#     database=DB_NAME
# )

# Create SQLAlchemy engine
# Important parameters:
# - pool_size: number of connections to keep open
# - max_overflow: number of connections beyond pool_size to allow
# - pool_timeout: seconds to wait before giving up on getting a connection
# - pool_recycle: seconds after which a connection is recycled
engine = create_engine(
    DATABASE_URL,
    pool_size=5,           # Number of connections to keep open
    max_overflow=10,       # Number of connections beyond pool_size to allow
    pool_timeout=30,       # Seconds to wait before timing out
    pool_recycle=1800,     # Recycle connections after 30 minutes
    echo=False            # Set to True to see SQL queries in console (for debugging)
)

# Create SessionLocal class for database sessions
SessionLocal = sessionmaker(
    autocommit=False,      # Don't automatically commit changes
    autoflush=False,       # Don't automatically flush changes
    bind=engine            # Bind to our engine
)

# Create Base class for ORM models
Base = declarative_base()

# Dependency to get database session
def get_db():
    """
    Dependency function that provides a database session.
    This is used by FastAPI endpoints to get a database connection.
    
    Usage in endpoint:
    def some_endpoint(db: Session = Depends(get_db)):
        # Use db session here
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  # Ensure the session is closed after use

# Optional: Function to test database connection
def test_connection():
    """
    Test the database connection to ensure it's working properly.
    This can be called during application startup.
    """
    try:
        with engine.connect() as connection:
            result = connection.execute("SELECT version();")
            db_version = result.scalar()
            print(f"✅ Database connection successful! PostgreSQL version: {db_version}")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        return False

# Optional: Function to check if tables exist
def check_tables_exist():
    """
    Check if the required tables exist in the database.
    This is useful since we're connecting to an existing database.
    """
    from sqlalchemy import inspect
    
    try:
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        required_tables = ['call_logs', 'transcriptions']
        
        missing_tables = [table for table in required_tables if table not in tables]
        
        if missing_tables:
            print(f"⚠️  Missing tables: {missing_tables}")
            return False
        else:
            print("✅ All required tables exist!")
            return True
    except Exception as e:
        print(f"❌ Error checking tables: {str(e)}")
        return False