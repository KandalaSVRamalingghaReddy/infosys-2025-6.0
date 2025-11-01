from database.init_db import create_tables, get_db, engine
from models.user_models import User, Base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text

def test_database():
    """Test database connection and table creation"""
    
    print("🔍 Testing Database Connection...")
    print("=" * 50)
    
    try:
        # Test 1: Create tables
        print("1. Creating tables...")
        create_tables()
        print("✅ Tables created successfully!")
        
        # Test 2: Check if tables exist
        print("\n2. Checking if tables exist...")
        with engine.connect() as conn:
            result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table';"))
            tables = [row[0] for row in result]
            print(f"Tables found: {tables}")
            
            if 'users' in tables:
                print("✅ Users table exists!")
            else:
                print("❌ Users table not found!")
        
        # Test 3: Test database session
        print("\n3. Testing database session...")
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        db = SessionLocal()
        
        # Try to query users table
        users_count = db.query(User).count()
        print(f"✅ Database session works! Current users count: {users_count}")
        db.close()
        
        # Test 4: Test get_db dependency
        print("\n4. Testing get_db dependency...")
        db_gen = get_db()
        db = next(db_gen)
        print("✅ get_db dependency works!")
        db.close()
        
    except Exception as e:
        print(f"❌ Database error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_database()