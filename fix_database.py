#!/usr/bin/env python
"""Database I/O Error Diagnostic and Fix Script"""

import os
import sqlite3
import sys
from pathlib import Path

def diagnose_db():
    """Diagnose database issues"""
    print("=" * 60)
    print("AGRIFARMA DATABASE DIAGNOSTIC")
    print("=" * 60)
    
    db_path = r"d:\AgriFarma\instance\agrifarma.db"
    
    # Check if file exists
    print(f"\n1. Database File Check")
    print(f"   Path: {db_path}")
    if os.path.exists(db_path):
        print(f"   ✓ File exists")
        file_size = os.path.getsize(db_path)
        print(f"   Size: {file_size} bytes")
        print(f"   Readable: {os.access(db_path, os.R_OK)}")
        print(f"   Writable: {os.access(db_path, os.W_OK)}")
    else:
        print(f"   ✗ File NOT found!")
        return False
    
    # Try to connect
    print(f"\n2. Database Connection Test")
    try:
        conn = sqlite3.connect(db_path, timeout=5.0)
        conn.row_factory = sqlite3.Row
        print(f"   ✓ Connection successful")
        
        # Check tables
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        print(f"   ✓ Tables found: {len(tables)}")
        for table in tables:
            print(f"      - {table[0]}")
        
        # Check VACUUM (repair)
        print(f"\n3. Database Repair (VACUUM)")
        try:
            cursor.execute("PRAGMA integrity_check")
            integrity = cursor.fetchone()
            print(f"   Integrity check: {integrity[0]}")
            
            cursor.execute("VACUUM")
            print(f"   ✓ VACUUM successful")
        except Exception as e:
            print(f"   ✗ VACUUM failed: {e}")
        
        # Try to query users
        print(f"\n4. Query Test (users table)")
        try:
            cursor.execute("SELECT COUNT(*) as count FROM users")
            result = cursor.fetchone()
            print(f"   ✓ Users found: {result[0]}")
        except Exception as e:
            print(f"   ✗ Query failed: {e}")
        
        conn.close()
        print(f"\n   ✓ Connection closed successfully")
        return True
        
    except sqlite3.OperationalError as e:
        print(f"   ✗ Operational Error: {e}")
        return False
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False

def reset_db():
    """Reset the database"""
    print("\n" + "=" * 60)
    print("RESETTING DATABASE")
    print("=" * 60)
    
    db_path = r"d:\AgriFarma\instance\agrifarma.db"
    
    # Backup old database
    if os.path.exists(db_path):
        backup_path = db_path + ".backup"
        try:
            os.rename(db_path, backup_path)
            print(f"\n✓ Database backed up to: {backup_path}")
        except Exception as e:
            print(f"\n✗ Could not backup: {e}")
            return False
    
    # Create fresh database
    print(f"\nCreating fresh database...")
    try:
        from app import app, db
        from models import User, Product, Consultant, Post, ForumPost, ForumReply
        
        with app.app_context():
            db.create_all()
            print(f"✓ Database schema created")
            
            # Create default admin
            admin = User(
                username='admin',
                email='admin@agrifarma.com',
                full_name='Administrator',
                password_hash='admin123',
                is_admin=True,
                is_consultant=False,
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print(f"✓ Default admin created (admin/admin123)")
            
        return True
    except Exception as e:
        print(f"✗ Failed to create database: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    # Run diagnostic
    print("\nStep 1: Diagnosing database...")
    result = diagnose_db()
    
    if not result:
        print("\n" + "!" * 60)
        print("Database has issues. Attempting repair...")
        print("!" * 60)
        
        response = input("\nWould you like to reset the database? (yes/no): ").strip().lower()
        if response in ['yes', 'y']:
            reset_db()
        else:
            print("Skipping database reset.")
    else:
        print("\n" + "✓" * 30)
        print("Database appears to be healthy!")
        print("✓" * 30)
    
    print("\nDone!\n")
