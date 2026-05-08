-- ============================================================
--  ClubSphere — Advanced SQL
--  Views | Functions | Procedures | Triggers
--  Run this ONCE in pgAdmin Query Tool after create_tables.sql
-- ============================================================


-- ============================================================
--  AUDIT TABLE (needed by the budget trigger)
-- ============================================================
DROP TABLE IF EXISTS budget_audit;
CREATE TABLE budget_audit (
    audit_id        SERIAL PRIMARY KEY,
    club_id         VARCHAR(20),
    budget_year     INT,
    old_spent       NUMERIC(10,2),
    new_spent       NUMERIC(10,2),
    changed_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- ============================================================
--  VIEWS
-- ============================================================

-- 1. Membership Details
--    Joins MEMBERSHIP + STUDENT + CLUB + ROLE
DROP VIEW IF EXISTS v_membership_details;
CREATE VIEW v_membership_details AS
SELECT
    m.memb_id,
    s.stu_id,
    s.stu_fname || ' ' || s.stu_lname   AS student_name,
    s.stu_email,
    c.club_id,
    c.club_name,
    r.role_name,
    m.memb_join_date,
    m.memb_status
FROM membership m
JOIN student    s ON m.stu_id   = s.stu_id
JOIN club       c ON m.club_id  = c.club_id
JOIN role       r ON m.role_id  = r.role_id;


-- 2. Event Details
--    Joins EVENT + CLUB + VENUE
DROP VIEW IF EXISTS v_event_details;
CREATE VIEW v_event_details AS
SELECT
    e.event_id,
    e.event_name,
    c.club_name,
    v.venue_name,
    v.venue_location,
    e.event_date,
    e.event_status,
    e.event_description
FROM event  e
JOIN club   c ON e.club_id  = c.club_id
JOIN venue  v ON e.venue_id = v.venue_id;


-- 3. Attendance Report
--    Joins ATTENDANCE + STUDENT + EVENT
DROP VIEW IF EXISTS v_attendance_report;
CREATE VIEW v_attendance_report AS
SELECT
    a.att_id,
    s.stu_id,
    s.stu_fname || ' ' || s.stu_lname   AS student_name,
    e.event_name,
    e.event_date,
    a.att_status,
    a.att_timestamp
FROM attendance a
JOIN student    s ON a.stu_id    = s.stu_id
JOIN event      e ON a.event_id  = e.event_id;


-- 4. Sponsorship Report
--    Joins SPONSORSHIP + SPONSOR + CLUB
DROP VIEW IF EXISTS v_sponsorship_report;
CREATE VIEW v_sponsorship_report AS
SELECT
    sp.sponsor_record_id,
    s.sponsor_name,
    s.sponsor_type,
    c.club_name,
    sp.spons_amount,
    sp.spons_date,
    sp.spons_type
FROM sponsorship sp
JOIN sponsor     s ON sp.sponsor_id = s.sponsor_id
JOIN club        c ON sp.club_id    = c.club_id;


-- ============================================================
--  STORED FUNCTIONS
-- ============================================================

-- 1. fn_get_budget_remaining(p_club_id)
--    Returns allocated - spent for the latest budget year of a club
DROP FUNCTION IF EXISTS fn_get_budget_remaining(VARCHAR);
CREATE OR REPLACE FUNCTION fn_get_budget_remaining(p_club_id VARCHAR)
RETURNS NUMERIC AS $$
DECLARE
    v_allocated NUMERIC(10,2);
    v_spent     NUMERIC(10,2);
    v_remaining NUMERIC(10,2);
BEGIN
    SELECT budget_allocated, budget_spent
    INTO   v_allocated, v_spent
    FROM   budget
    WHERE  club_id = p_club_id
    ORDER  BY budget_year DESC
    LIMIT  1;

    IF NOT FOUND THEN
        RETURN 0;
    END IF;

    v_remaining := v_allocated - v_spent;
    RETURN v_remaining;
END;
$$ LANGUAGE plpgsql;


-- 2. fn_count_club_members(p_club_id)
--    Returns the number of ACTIVE members in a club
DROP FUNCTION IF EXISTS fn_count_club_members(VARCHAR);
CREATE OR REPLACE FUNCTION fn_count_club_members(p_club_id VARCHAR)
RETURNS INT AS $$
DECLARE
    v_count INT;
BEGIN
    SELECT COUNT(*)
    INTO   v_count
    FROM   membership
    WHERE  club_id    = p_club_id
    AND    memb_status = 'Active';

    RETURN v_count;
END;
$$ LANGUAGE plpgsql;


-- 3. fn_count_event_attendance(p_event_id)
--    Returns the number of students who attended (status = Present) an event
DROP FUNCTION IF EXISTS fn_count_event_attendance(INT);
CREATE OR REPLACE FUNCTION fn_count_event_attendance(p_event_id INT)
RETURNS INT AS $$
DECLARE
    v_count INT;
BEGIN
    SELECT COUNT(*)
    INTO   v_count
    FROM   attendance
    WHERE  event_id   = p_event_id
    AND    att_status  = 'Present';

    RETURN v_count;
END;
$$ LANGUAGE plpgsql;


-- ============================================================
--  STORED PROCEDURES
-- ============================================================

-- 1. sp_enroll_student(p_stu_id, p_club_id, p_role_id)
--    Inserts a new membership with today's date and Active status
--    Raises an error if the student is already an active member
DROP PROCEDURE IF EXISTS sp_enroll_student(VARCHAR, VARCHAR, INT);
CREATE OR REPLACE PROCEDURE sp_enroll_student(
    p_stu_id  VARCHAR,
    p_club_id VARCHAR,
    p_role_id INT
)
LANGUAGE plpgsql AS $$
DECLARE
    v_existing INT;
BEGIN
    -- Check if membership already exists
    SELECT COUNT(*)
    INTO   v_existing
    FROM   membership
    WHERE  stu_id  = p_stu_id
    AND    club_id = p_club_id
    AND    memb_status = 'Active';

    IF v_existing > 0 THEN
        RAISE EXCEPTION 'Student % is already an active member of club %.', p_stu_id, p_club_id;
    END IF;

    -- Insert the new membership
    INSERT INTO membership (stu_id, club_id, role_id, memb_join_date, memb_status)
    VALUES (p_stu_id, p_club_id, p_role_id, CURRENT_DATE, 'Active');

    RAISE NOTICE 'Student % successfully enrolled in club %.', p_stu_id, p_club_id;
END;
$$;


-- 2. sp_record_attendance(p_stu_id, p_event_id, p_status)
--    Inserts an attendance record with the current timestamp
--    Raises an error if attendance already recorded for same student+event
DROP PROCEDURE IF EXISTS sp_record_attendance(VARCHAR, INT, VARCHAR);
CREATE OR REPLACE PROCEDURE sp_record_attendance(
    p_stu_id   VARCHAR,
    p_event_id INT,
    p_status   VARCHAR
)
LANGUAGE plpgsql AS $$
DECLARE
    v_existing INT;
BEGIN
    -- Check for duplicate attendance
    SELECT COUNT(*)
    INTO   v_existing
    FROM   attendance
    WHERE  stu_id    = p_stu_id
    AND    event_id  = p_event_id;

    IF v_existing > 0 THEN
        RAISE EXCEPTION 'Attendance for student % at event % is already recorded.', p_stu_id, p_event_id;
    END IF;

    INSERT INTO attendance (stu_id, event_id, att_status, att_timestamp)
    VALUES (p_stu_id, p_event_id, p_status, CURRENT_TIMESTAMP);

    RAISE NOTICE 'Attendance recorded for student % at event %.', p_stu_id, p_event_id;
END;
$$;


-- 3. sp_update_budget_spent(p_club_id, p_amount)
--    Adds p_amount to BUDGET_SPENT for the latest budget year of a club
--    Raises a warning if the new spent would exceed allocated
DROP PROCEDURE IF EXISTS sp_update_budget_spent(VARCHAR, NUMERIC);
CREATE OR REPLACE PROCEDURE sp_update_budget_spent(
    p_club_id VARCHAR,
    p_amount  NUMERIC
)
LANGUAGE plpgsql AS $$
DECLARE
    v_budget_id  INT;
    v_allocated  NUMERIC(10,2);
    v_spent      NUMERIC(10,2);
BEGIN
    SELECT budget_id, budget_allocated, budget_spent
    INTO   v_budget_id, v_allocated, v_spent
    FROM   budget
    WHERE  club_id = p_club_id
    ORDER  BY budget_year DESC
    LIMIT  1;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'No budget record found for club %.', p_club_id;
    END IF;

    IF (v_spent + p_amount) > v_allocated THEN
        RAISE EXCEPTION 'Cannot spend %.2f — only %.2f remaining in budget for club %.',
            p_amount, (v_allocated - v_spent), p_club_id;
    END IF;

    UPDATE budget
    SET    budget_spent = budget_spent + p_amount
    WHERE  budget_id = v_budget_id;

    RAISE NOTICE 'Budget updated for club %. New spent: %.', p_club_id, (v_spent + p_amount);
END;
$$;


-- ============================================================
--  TRIGGERS
-- ============================================================

-- ── TRIGGER 1 ──────────────────────────────────────────────
-- trg_prevent_duplicate_membership
-- BEFORE INSERT on MEMBERSHIP
-- Prevents a student from being enrolled in the same club twice
-- Concept: BEFORE trigger, validation check, row-level, NEW values

DROP FUNCTION IF EXISTS fn_trg_prevent_duplicate_membership() CASCADE;
CREATE OR REPLACE FUNCTION fn_trg_prevent_duplicate_membership()
RETURNS TRIGGER AS $$
DECLARE
    v_existing INT;
BEGIN
    SELECT COUNT(*)
    INTO   v_existing
    FROM   membership
    WHERE  stu_id      = NEW.stu_id
    AND    club_id     = NEW.club_id
    AND    memb_status = 'Active';

    IF v_existing > 0 THEN
        RAISE EXCEPTION
            'Duplicate membership: student % is already an active member of club %.',
            NEW.stu_id, NEW.club_id;
    END IF;

    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_prevent_duplicate_membership ON membership;
CREATE TRIGGER trg_prevent_duplicate_membership
    BEFORE INSERT ON membership
    FOR EACH ROW
    EXECUTE FUNCTION fn_trg_prevent_duplicate_membership();


-- ── TRIGGER 2 ──────────────────────────────────────────────
-- trg_auto_timestamp_attendance
-- BEFORE INSERT on ATTENDANCE
-- Automatically sets ATT_TIMESTAMP to NOW() if the value is NULL
-- Concept: BEFORE trigger, modifying NEW value before save, row-level

DROP FUNCTION IF EXISTS fn_trg_auto_timestamp_attendance() CASCADE;
CREATE OR REPLACE FUNCTION fn_trg_auto_timestamp_attendance()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.att_timestamp IS NULL THEN
        NEW.att_timestamp := CURRENT_TIMESTAMP;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_auto_timestamp_attendance ON attendance;
CREATE TRIGGER trg_auto_timestamp_attendance
    BEFORE INSERT ON attendance
    FOR EACH ROW
    EXECUTE FUNCTION fn_trg_auto_timestamp_attendance();


-- ── TRIGGER 3 ──────────────────────────────────────────────
-- trg_log_budget_changes
-- AFTER UPDATE on BUDGET
-- Logs every change to BUDGET_SPENT into the budget_audit table
-- Concept: AFTER trigger, OLD and NEW values, writing to a DIFFERENT table, row-level

DROP FUNCTION IF EXISTS fn_trg_log_budget_changes() CASCADE;
CREATE OR REPLACE FUNCTION fn_trg_log_budget_changes()
RETURNS TRIGGER AS $$
BEGIN
    -- Only log if BUDGET_SPENT actually changed
    IF OLD.budget_spent IS DISTINCT FROM NEW.budget_spent THEN
        INSERT INTO budget_audit (club_id, budget_year, old_spent, new_spent, changed_at)
        VALUES (NEW.club_id, NEW.budget_year, OLD.budget_spent, NEW.budget_spent, CURRENT_TIMESTAMP);
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_log_budget_changes ON budget;
CREATE TRIGGER trg_log_budget_changes
    AFTER UPDATE ON budget
    FOR EACH ROW
    EXECUTE FUNCTION fn_trg_log_budget_changes();


-- ============================================================
--  VERIFY — quick check queries (run manually to test)
-- ============================================================
-- SELECT * FROM v_membership_details;
-- SELECT * FROM v_event_details;
-- SELECT * FROM v_attendance_report;
-- SELECT * FROM v_sponsorship_report;
-- SELECT fn_get_budget_remaining('CLUB001');
-- SELECT fn_count_club_members('CLUB001');
-- SELECT fn_count_event_attendance(1);
-- CALL sp_enroll_student('STU001', 'CLUB001', 1);
-- CALL sp_record_attendance('STU001', 1, 'Present');
-- CALL sp_update_budget_spent('CLUB001', 500.00);
-- SELECT * FROM budget_audit;
