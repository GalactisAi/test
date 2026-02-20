#!/usr/bin/env python3
"""
Fix employee milestones: Update existing rows to have proper milestone_date and other required fields.
Run this after adding the new columns to the database.
"""
import sys
from pathlib import Path

# Add parent directory to path to import app modules
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import SessionLocal
from app.models.employees import EmployeeMilestone
from datetime import datetime, timezone

def fix_employee_milestones():
    """Update existing employee milestones with default values for new columns."""
    db = SessionLocal()
    try:
        # Get all employee milestones
        milestones = db.query(EmployeeMilestone).all()
        print(f"Found {len(milestones)} employee milestones")
        
        updated_count = 0
        for milestone in milestones:
            updated = False
            
            # Set milestone_date if NULL
            if milestone.milestone_date is None:
                milestone.milestone_date = datetime.now(timezone.utc)
                updated = True
                print(f"  - Updated milestone {milestone.id}: set milestone_date to {milestone.milestone_date}")
            
            # Set milestone_type if NULL or empty
            if not milestone.milestone_type or milestone.milestone_type.strip() == '':
                milestone.milestone_type = 'achievement'
                updated = True
                print(f"  - Updated milestone {milestone.id}: set milestone_type to 'achievement'")
            
            # Set background_color if NULL or empty
            if not milestone.background_color or milestone.background_color.strip() == '':
                milestone.background_color = '#fef5f8'
                updated = True
                print(f"  - Updated milestone {milestone.id}: set background_color to '#fef5f8'")
            
            # Set is_active if NULL
            if milestone.is_active is None:
                milestone.is_active = 1
                updated = True
                print(f"  - Updated milestone {milestone.id}: set is_active to 1")
            
            if updated:
                updated_count += 1
        
        if updated_count > 0:
            db.commit()
            print(f"\n✓ Successfully updated {updated_count} employee milestones")
        else:
            print("\n✓ All employee milestones already have proper values")
        
        # Verify the fix
        print("\nVerifying fix...")
        active_milestones = db.query(EmployeeMilestone).filter(
            (EmployeeMilestone.is_active == 1) | (EmployeeMilestone.is_active.is_(None))
        ).all()
        print(f"Active milestones: {len(active_milestones)}")
        
        for milestone in active_milestones[:5]:  # Show first 5
            print(f"  - ID {milestone.id}: {milestone.name} | type={milestone.milestone_type} | date={milestone.milestone_date} | active={milestone.is_active}")
        
    except Exception as e:
        print(f"Error fixing employee milestones: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    fix_employee_milestones()
