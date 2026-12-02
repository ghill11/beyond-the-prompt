-- The agent's login: it can read one view, and nothing else.
-- Run this in the demo database after sqlserver-setup.sql, as a user who can create logins.
--
-- 1. Put a password of your own in place of CHANGE-ME below, and run the script.
-- 2. Close this file WITHOUT saving it, so the password never sits in a file.
-- 3. Put the same password only in your RIVERBEND_SQL environment variable (see ../README.md).
--
-- If you can't create logins on your server, ask whoever can for a SQL login named
-- riverbend_reader, then run only the part from CREATE USER down.
SET NOCOUNT ON;
DECLARE @password nvarchar(128) = N'CHANGE-ME';
IF @password = N'CHANGE-ME'
    THROW 50000, 'Set @password first (and do not save this file afterwards).', 1;

-- EXEC () takes only strings and variables, so build the statement in a variable first.
DECLARE @create_login nvarchar(max) =
    N'CREATE LOGIN riverbend_reader WITH PASSWORD = ' + QUOTENAME(@password, '''')
    + N', CHECK_POLICY = ON, DEFAULT_DATABASE = ' + QUOTENAME(DB_NAME()) + N';';
IF NOT EXISTS (SELECT 1 FROM sys.server_principals WHERE name = N'riverbend_reader')
    EXEC (@create_login);

IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = N'riverbend_reader')
    CREATE USER riverbend_reader FOR LOGIN riverbend_reader;

-- Read-only, and only the view. The view's owner also owns the tables behind it, so
-- reading the view works without any permission on those tables.
GRANT SELECT ON dbo.v_store_sales_monthly TO riverbend_reader;

-- Said out loud, for the demo: the tables with personal data are off limits.
DENY SELECT ON dbo.loyalty_members TO riverbend_reader;
DENY SELECT ON dbo.stores TO riverbend_reader;

-- Check: the reader's permissions, which should be one SELECT and two DENYs.
SELECT pr.name AS principal, pe.state_desc, pe.permission_name, OBJECT_NAME(pe.major_id) AS object
FROM sys.database_permissions pe
JOIN sys.database_principals pr ON pr.principal_id = pe.grantee_principal_id
WHERE pr.name = N'riverbend_reader' AND pe.class = 1;
