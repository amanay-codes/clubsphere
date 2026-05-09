-- ============================================================
--  ClubSphere — Sample Data
--  Run this in pgAdmin after create_tables.sql and advanced.sql
--  Populates all 10 tables with realistic AUI data
-- ============================================================

-- Clear existing data (safe re-run)
TRUNCATE TABLE budget_audit   RESTART IDENTITY CASCADE;
TRUNCATE TABLE advanced_audit_log RESTART IDENTITY CASCADE;
TRUNCATE TABLE budget_alert RESTART IDENTITY CASCADE;
TRUNCATE TABLE sponsorship    RESTART IDENTITY CASCADE;
TRUNCATE TABLE attendance     RESTART IDENTITY CASCADE;
TRUNCATE TABLE membership     RESTART IDENTITY CASCADE;
TRUNCATE TABLE budget         RESTART IDENTITY CASCADE;
TRUNCATE TABLE event          RESTART IDENTITY CASCADE;
TRUNCATE TABLE venue          RESTART IDENTITY CASCADE;
TRUNCATE TABLE sponsor        RESTART IDENTITY CASCADE;
TRUNCATE TABLE role           RESTART IDENTITY CASCADE;
TRUNCATE TABLE club           RESTART IDENTITY CASCADE;
TRUNCATE TABLE student        RESTART IDENTITY CASCADE;


-- ============================================================
--  1. STUDENT
-- ============================================================
INSERT INTO student (stu_id, stu_fname, stu_lname, stu_email, stu_major, stu_year, stu_phone) VALUES
('S001', 'Mohamed Amine', 'El Malki',    'm.elmalki@aui.ma',      'Computer Science',    4, '0612345601'),
('S002', 'Reda',          'Benhaimoud',  'r.benhaimoud@aui.ma',   'Computer Science',    4, '0612345602'),
('S003', 'Ryad',          'Stitou',      'r.stitou@aui.ma',       'Computer Science',    4, '0612345603'),
('S004', 'Fatima',        'Zahra',       'f.zahra@aui.ma',        'Business Admin',      3, '0612345604'),
('S005', 'Youssef',       'Benali',      'y.benali@aui.ma',       'International Relations', 3, '0612345605'),
('S006', 'Salma',         'Idrissi',     's.idrissi@aui.ma',      'Business Admin',      2, '0612345606'),
('S007', 'Omar',          'Tazi',        'o.tazi@aui.ma',         'Engineering',         2, '0612345607'),
('S008', 'Nadia',         'Chraibi',     'n.chraibi@aui.ma',      'Computer Science',    3, '0612345608'),
('S009', 'Hamza',         'Ouali',       'h.ouali@aui.ma',        'Engineering',         1, '0612345609'),
('S010', 'Layla',         'Moussaoui',   'l.moussaoui@aui.ma',    'International Relations', 1, '0612345610');


-- ============================================================
--  2. CLUB
-- ============================================================
INSERT INTO club (club_id, club_name, club_category, club_found_date, club_description) VALUES
('C001', 'AUI Coding Club',        'Technology',    '2018-09-01', 'A community for students passionate about programming and software development.'),
('C002', 'AUI Debate Society',     'Academic',      '2015-03-15', 'Fosters critical thinking and public speaking through competitive debate.'),
('C003', 'AUI Entrepreneurs Club', 'Business',      '2019-01-20', 'Connects aspiring entrepreneurs and supports startup ideas on campus.'),
('C004', 'AUI Sports Club',        'Sports',        '2010-09-01', 'Organizes sporting events and promotes physical wellness among students.'),
('C005', 'AUI Arts & Culture Club','Arts',          '2017-04-10', 'Celebrates Moroccan and international culture through art, music, and events.');


-- ============================================================
--  3. ROLE
-- ============================================================
INSERT INTO role (role_name, role_description) VALUES
('President',      'Leads the club, chairs meetings, and represents the club officially.'),
('Vice President', 'Assists the president and takes over in their absence.'),
('Treasurer',      'Manages the club budget and tracks financial transactions.'),
('Secretary',      'Handles meeting minutes, communications, and administrative tasks.'),
('Member',         'Regular club member with full participation rights.');


-- ============================================================
--  4. VENUE
-- ============================================================
INSERT INTO venue (venue_name, venue_capacity, venue_location) VALUES
('Main Auditorium',     500, 'Student Life Building — Ground Floor'),
('Conference Room A',    40, 'Academic Building 1 — Room 101'),
('Innovation Lab',       30, 'Engineering Building — Room 205'),
('Open Air Amphitheater',300, 'Campus Center — Outdoor'),
('Library Seminar Room', 25, 'Library — 2nd Floor');


-- ============================================================
--  5. SPONSOR
-- ============================================================
INSERT INTO sponsor (sponsor_name, sponsor_type, sponsor_email, sponsor_phone) VALUES
('OCP Group',           'Corporate',      'sponsorship@ocp.ma',        '0522123456'),
('Maroc Telecom',       'Corporate',      'events@iam.ma',             '0522234567'),
('AUI Alumni Network',  'Institutional',  'alumni@aui.ma',             '0535862000'),
('Hassan Benali Foundation', 'Individual','h.benali@foundation.ma',    '0661234567'),
('Attijariwafa Bank',   'Corporate',      'corporate@attijariwafa.ma', '0522578900');


-- ============================================================
--  6. EVENT
-- ============================================================
INSERT INTO event (club_id, venue_id, event_name, event_date, event_status, event_description) VALUES
('C001', 3, 'Hackathon Spring 2025',        '2025-03-15', 'Completed',  '24-hour coding competition open to all AUI students.'),
('C001', 2, 'Python Workshop',              '2025-04-10', 'Completed',  'Hands-on introduction to Python for beginners.'),
('C002', 1, 'Inter-University Debate 2025', '2025-04-22', 'Completed',  'Annual debate competition hosted by AUI against 5 universities.'),
('C003', 2, 'Startup Pitch Night',          '2025-05-05', 'Completed',  'Students pitch their startup ideas to a panel of judges.'),
('C004', 4, 'AUI Sports Day',               '2025-05-20', 'Completed',  'Full-day sporting event with football, basketball, and athletics.'),
('C005', 1, 'Cultural Night 2025',          '2025-06-01', 'Completed',  'Annual celebration of Moroccan and international student cultures.'),
('C001', 3, 'AI & Machine Learning Talk',   '2025-09-18', 'Planned',    'Guest speaker session on AI trends and career opportunities.'),
('C002', 5, 'Debate Training Workshop',     '2025-09-25', 'Planned',    'Internal workshop to prepare members for upcoming competitions.'),
('C003', 2, 'Entrepreneurship Bootcamp',    '2025-10-10', 'Planned',    'Two-day intensive bootcamp on building and launching startups.'),
('C005', 4, 'International Food Festival',  '2025-10-25', 'Planned',    'Students showcase dishes from their home countries.');


-- ============================================================
--  7. BUDGET
-- ============================================================
INSERT INTO budget (club_id, budget_year, budget_allocated, budget_spent) VALUES
('C001', 2025, 15000.00,  8500.00),
('C002', 2025, 10000.00,  4200.00),
('C003', 2025, 12000.00,  6750.00),
('C004', 2025, 20000.00, 14300.00),
('C005', 2025, 18000.00,  9100.00);


-- ============================================================
--  8. MEMBERSHIP
-- ============================================================
INSERT INTO membership (stu_id, club_id, role_id, memb_join_date, memb_status) VALUES
-- Coding Club
('S001', 'C001', 1, '2023-09-05', 'Active'),   -- Mohamed Amine = President
('S002', 'C001', 2, '2023-09-05', 'Active'),   -- Reda = Vice President
('S003', 'C001', 5, '2023-09-10', 'Active'),   -- Ryad = Member
('S008', 'C001', 3, '2023-10-01', 'Active'),   -- Nadia = Treasurer
('S009', 'C001', 5, '2024-01-15', 'Active'),   -- Hamza = Member
-- Debate Society
('S004', 'C002', 1, '2022-09-01', 'Active'),   -- Fatima = President
('S005', 'C002', 5, '2022-09-15', 'Active'),   -- Youssef = Member
('S010', 'C002', 4, '2023-02-10', 'Active'),   -- Layla = Secretary
-- Entrepreneurs Club
('S006', 'C003', 1, '2023-01-20', 'Active'),   -- Salma = President
('S005', 'C003', 5, '2023-03-01', 'Active'),   -- Youssef = Member
('S007', 'C003', 3, '2023-03-01', 'Active'),   -- Omar = Treasurer
-- Sports Club
('S007', 'C004', 2, '2021-09-01', 'Active'),   -- Omar = Vice President
('S009', 'C004', 5, '2022-02-01', 'Active'),   -- Hamza = Member
('S003', 'C004', 5, '2022-09-01', 'Inactive'), -- Ryad = Inactive
-- Arts Club
('S004', 'C005', 5, '2023-09-01', 'Active'),   -- Fatima = Member
('S010', 'C005', 2, '2023-09-01', 'Active'),   -- Layla = Vice President
('S006', 'C005', 5, '2024-01-10', 'Active');   -- Salma = Member


-- ============================================================
--  9. ATTENDANCE
-- ============================================================
INSERT INTO attendance (stu_id, event_id, att_status, att_timestamp) VALUES
-- Hackathon Spring 2025 (event 1)
('S001', 1, 'Present', '2025-03-15 09:00:00'),
('S002', 1, 'Present', '2025-03-15 09:05:00'),
('S003', 1, 'Present', '2025-03-15 09:10:00'),
('S008', 1, 'Present', '2025-03-15 09:15:00'),
('S009', 1, 'Absent',  '2025-03-15 09:00:00'),
-- Python Workshop (event 2)
('S001', 2, 'Present', '2025-04-10 10:00:00'),
('S003', 2, 'Present', '2025-04-10 10:05:00'),
('S007', 2, 'Present', '2025-04-10 10:10:00'),
('S009', 2, 'Excused', '2025-04-10 10:00:00'),
-- Inter-University Debate (event 3)
('S004', 3, 'Present', '2025-04-22 14:00:00'),
('S005', 3, 'Present', '2025-04-22 14:05:00'),
('S010', 3, 'Present', '2025-04-22 14:10:00'),
('S006', 3, 'Absent',  '2025-04-22 14:00:00'),
-- Startup Pitch Night (event 4)
('S006', 4, 'Present', '2025-05-05 18:00:00'),
('S005', 4, 'Present', '2025-05-05 18:05:00'),
('S007', 4, 'Present', '2025-05-05 18:10:00'),
-- AUI Sports Day (event 5)
('S007', 5, 'Present', '2025-05-20 08:00:00'),
('S009', 5, 'Present', '2025-05-20 08:05:00'),
('S003', 5, 'Present', '2025-05-20 08:10:00'),
('S001', 5, 'Absent',  '2025-05-20 08:00:00'),
-- Cultural Night (event 6)
('S004', 6, 'Present', '2025-06-01 19:00:00'),
('S010', 6, 'Present', '2025-06-01 19:05:00'),
('S006', 6, 'Present', '2025-06-01 19:10:00'),
('S002', 6, 'Excused', '2025-06-01 19:00:00');


-- ============================================================
--  10. SPONSORSHIP
-- ============================================================
INSERT INTO sponsorship (sponsor_id, club_id, spons_amount, spons_date, spons_type) VALUES
(1, 'C001', 5000.00,  '2025-01-10', 'Annual Sponsorship'),
(2, 'C001', 3000.00,  '2025-02-01', 'Event Sponsorship'),
(3, 'C002', 4000.00,  '2025-01-15', 'Annual Sponsorship'),
(4, 'C003', 6000.00,  '2025-01-20', 'Annual Sponsorship'),
(5, 'C003', 2500.00,  '2025-03-01', 'Event Sponsorship'),
(1, 'C004', 8000.00,  '2025-01-05', 'Annual Sponsorship'),
(2, 'C005', 4500.00,  '2025-01-08', 'Annual Sponsorship'),
(3, 'C005', 3000.00,  '2025-04-01', 'Event Sponsorship');


-- ============================================================
--  VERIFY — run these to confirm everything loaded correctly
-- ============================================================
SELECT 'Students'     AS table_name, COUNT(*) AS total FROM student
UNION ALL
SELECT 'Clubs',        COUNT(*) FROM club
UNION ALL
SELECT 'Roles',        COUNT(*) FROM role
UNION ALL
SELECT 'Venues',       COUNT(*) FROM venue
UNION ALL
SELECT 'Sponsors',     COUNT(*) FROM sponsor
UNION ALL
SELECT 'Events',       COUNT(*) FROM event
UNION ALL
SELECT 'Budgets',      COUNT(*) FROM budget
UNION ALL
SELECT 'Memberships',  COUNT(*) FROM membership
UNION ALL
SELECT 'Attendance',   COUNT(*) FROM attendance
UNION ALL
SELECT 'Sponsorships', COUNT(*) FROM sponsorship;
