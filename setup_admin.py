import mysql.connector
import bcrypt
import os
from dotenv import load_dotenv

load_dotenv()

def create_admin():
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "bigballer"),
        database=os.getenv("DB_NAME", "jars_portal")
    )
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS portal_admins (
            id INT AUTO_INCREMENT PRIMARY KEY,
            email VARCHAR(255) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            name VARCHAR(100) NOT NULL,
            access_level ENUM('super_admin', 'hr', 'it') DEFAULT 'hr',
            is_active TINYINT(1) DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    email = input("Enter admin email: ")
    name = input("Enter admin name: ")
    password = input("Enter password: ")
    
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    try:
        cursor.execute(
            "INSERT INTO portal_admins (email, password_hash, name, access_level) VALUES (%s, %s, %s, 'super_admin')",
            (email, hashed, name)
        )
        conn.commit()
        print(f"Super admin {email} created successfully!")
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    create_admin()
