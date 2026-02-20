#!/usr/bin/env python3
"""
Check employee milestones in the database.
"""
import sys
import os
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Load environment variables
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from app.database import SessionLocal, engine
from app.models.employees import EmployeeMilestone
from sqlalchemy import text

def check_employee_milestones():
    """Check employee milestones in the database."""
    print("Checking database connection...")
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("✓ Database connection successful")
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return
    
    db = SessionLocal()
    try:
        # Check total count
        total_count = db.query(EmployeeMilestone).count()
        print(f"\nTotal employee milestones in database: {total_count}")
        
        if total_count == 0:
            print("\n⚠ No employee milestones found in the database!")
            print("You need to add employee milestones through the Admin Dashboard.")
            return
        
        # Get all milestones
        all_milestones = db.query(EmployeeMilestone).all()
        print(f"\nAll milestones ({len(all_milestones)}):")
        for milestone in all_milestones:
            print(f"  ID {milestone.id}:")
            print(f"    - name: {milestone.name}")
            print(f"    - description: {milestone.description}")
            print(f"    - milestone_type: {milestone.milestone_type}")
            print(f"    - milestone_date: {milestone.milestone_date}")
            print(f"    - is_active: {milestone.is_active}")
            print(f"    - background_color: {milestone.background_color}")
            print(f"    - border_color: {milestone.border_color}")
            print()
        
        # Check active milestones
        from sqlalchemy import or_
        active_milestones = db.query(EmployeeMilestone).filter(
            or_(
                EmployeeMilestone.is_active == 1,
                EmployeeMilestone.is_active.is_(None),
                EmployeeMilestone.is_active != 0,
            )
        ).all()
        print(f"Active milestones (should be shown on dashboard): {len(active_milestones)}")
        
        # Check for NULL milestone_date
        null_date_count = db.query(EmployeeMilestone).filter(
            EmployeeMilestone.milestone_date.is_(None)
        ).count()
        if null_date_count > 0:
            print(f"\n⚠ Warning: {null_date_count} milestones have NULL milestone_date")
            print("These need to be updated for the query to work properly.")
        
    except Exception as e:
        print(f"Error checking employee milestones: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    check_employee_milestones()
