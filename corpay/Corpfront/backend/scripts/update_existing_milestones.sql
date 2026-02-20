-- Update existing employee_milestones rows to have proper values for new columns
-- Run this in Supabase SQL Editor after adding the new columns

-- Set milestone_date to created_at if NULL, otherwise use NOW()
UPDATE public.employee_milestones
SET milestone_date = COALESCE(created_at, NOW())
WHERE milestone_date IS NULL;

-- Set milestone_type to 'achievement' if NULL or empty
UPDATE public.employee_milestones
SET milestone_type = 'achievement'
WHERE milestone_type IS NULL OR milestone_type = '';

-- Set background_color to default if NULL or empty
UPDATE public.employee_milestones
SET background_color = '#fef5f8'
WHERE background_color IS NULL OR background_color = '';

-- Set is_active to 1 if NULL
UPDATE public.employee_milestones
SET is_active = 1
WHERE is_active IS NULL;

-- Verify the updates
SELECT 
    id,
    name,
    milestone_type,
    milestone_date,
    is_active,
    background_color,
    border_color
FROM public.employee_milestones
ORDER BY milestone_date DESC;
