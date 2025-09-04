# backend/test_existing_schema.py
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

def test_existing_schema():
    print("Testing connection to existing schema...")
    
    try:
        with engine.connect() as connection:
            # Test basic connection
            result = connection.execute(text("SELECT version();"))
            print(f"✓ Connected to: {result.fetchone()[0]}")
            
            # Check if our tables exist
            result = connection.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
                AND table_name IN ('call_logs', 'transcriptions')
            """))
            tables = [row[0] for row in result.fetchall()]
            print(f"✓ Found tables: {tables}")
            
            # Count existing records
            if 'call_logs' in tables:
                result = connection.execute(text("SELECT COUNT(*) FROM call_logs"))
                call_count = result.fetchone()[0]
                print(f"✓ Found {call_count} call log records")
            
            if 'transcriptions' in tables:
                result = connection.execute(text("SELECT COUNT(*) FROM transcriptions"))
                trans_count = result.fetchone()[0]
                print(f"✓ Found {trans_count} transcription records")
            
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    test_existing_schema()