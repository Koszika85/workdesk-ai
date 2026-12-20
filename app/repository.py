"""Az adatbázis-műveleteket kezelő repository osztályokat tartalmazó modul."""

from app.database import get_db


class UserRepository:
    """A felhasználók adatbázis-műveleteit kezeli."""

    def get_by_id(self, user_id):
        """Megkeresi a felhasználót azonosító alapján."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    def get_by_email(self, email):
        """Megkeresi a felhasználót e-mail-cím alapján."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,),
        ).fetchone()

    def get_by_username(self, username):
        """Megkeresi a felhasználót felhasználónév alapján."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    def get_all(self):
        """Lekéri az összes felhasználót a jelszóhash nélkül."""

        db = get_db()

        return db.execute(
            """
            SELECT id, username, email, role, department_id,
                   is_active, created_at
            FROM users
            ORDER BY id
            """
        ).fetchall()

    def get_operators(self):
        """Lekéri az aktív operátorokat."""

        db = get_db()

        return db.execute(
            """
            SELECT id, username, department_id
            FROM users
            WHERE role = 'operator'
            AND is_active = 1
            ORDER BY id
            """
        ).fetchall()

    def update_role(self, user_id, role):
        """Módosítja egy felhasználó szerepkörét."""

        db = get_db()

        db.execute(
            "UPDATE users SET role = ? WHERE id = ?",
            (role, user_id),
        )

        db.commit()

    def create(self, username, email, password_hash, role="member"):
        """Létrehoz egy új felhasználót az adatbázisban."""

        db = get_db()

        cursor = db.execute(
            """
            INSERT INTO users (username, email, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (username, email, password_hash, role),
        )

        db.commit()

        return cursor.lastrowid


class DepartmentRepository:
    """A vállalati részlegek adatbázis-műveleteit kezeli."""

    def get_all(self):
        """Lekéri az összes részleget név szerinti sorrendben."""

        db = get_db()

        return db.execute("SELECT * FROM departments ORDER BY name").fetchall()

    def get_by_id(self, department_id):
        """Megkeresi a részleget azonosító alapján."""

        db = get_db()

        return db.execute(
            "SELECT * FROM departments WHERE id = ?",
            (department_id,),
        ).fetchone()

    def create(self, name, description=None):
        """Létrehoz egy új részleget az adatbázisban."""

        db = get_db()

        cursor = db.execute(
            """
            INSERT INTO departments (name, description)
            VALUES (?, ?)
            """,
            (name, description),
        )

        db.commit()

        return cursor.lastrowid


class TicketRepository:
    """A jegyek adatbázis-műveleteit kezeli."""

    def create(
        self,
        title,
        description,
        created_by,
        department_id=None,
        priority="normal",
        category=None,
        ai_reason=None,
        target_at=None,
    ):
        """Létrehoz egy új jegyet az adatbázisban."""

        db = get_db()

        cursor = db.execute(
            """
            INSERT INTO tickets (
                title,
                description,
                created_by,
                department_id,
                priority,
                category,
                ai_reason,
                target_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                title,
                description,
                created_by,
                department_id,
                priority,
                category,
                ai_reason,
                target_at,
            ),
        )

        db.commit()

        return cursor.lastrowid

    def get_by_id(self, ticket_id):
        """Megkeresi a jegyet azonosító alapján."""

        db = get_db()

        return db.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,),
        ).fetchone()

    def get_by_creator(self, user_id):
        """Lekéri az adott felhasználó által létrehozott jegyeket."""

        db = get_db()

        return db.execute(
            """
            SELECT * FROM tickets
            WHERE created_by = ?
            ORDER BY created_at DESC
            """,
            (user_id,),
        ).fetchall()

    def get_all(self, search="", status=""):
        """Lekéri a szűrési feltételeknek megfelelő bejelentéseket."""

        db = get_db()

        return db.execute(
            """
            SELECT * FROM tickets
            WHERE (? = '' OR title LIKE ?)
            AND (? = '' OR status = ?)
            ORDER BY created_at DESC
            """,
            (
                search,
                f"%{search}%",
                status,
                status,
            ),
        ).fetchall()

    def get_dashboard_stats(self):
        """Lekéri a vezetői vezérlőpulthoz szükséges statisztikákat."""

        db = get_db()

        return db.execute(
            """
            SELECT
                COUNT(*) AS total,
                SUM(CASE WHEN status = 'open' THEN 1 ELSE 0 END) AS open,
                SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) AS in_progress,
                SUM(CASE WHEN status = 'closed' THEN 1 ELSE 0 END) AS closed,
                SUM(CASE WHEN priority = 'urgent' THEN 1 ELSE 0 END) AS urgent,
                SUM(CASE WHEN priority = 'high' THEN 1 ELSE 0 END) AS high
            FROM tickets
            """
        ).fetchone()

    def count_active_by_operator(self, operator_id):
        """Megszámolja az operátor aktív bejelentéseit."""

        db = get_db()

        result = db.execute(
            """
            SELECT COUNT(*) AS total
            FROM tickets
            WHERE assigned_to = ?
            AND status NOT IN ('closed', 'cancelled')
            """,
            (operator_id,),
        ).fetchone()

        return result["total"]

    def get_last_assignment(self, operator_id):
        """Lekéri az operátor utolsó bejelentésének kiosztási idejét."""

        db = get_db()

        return db.execute(
            """
            SELECT MAX(created_at) AS last_assignment
            FROM ticket_events
            WHERE user_id = ?
            AND event_type = 'assigned'
            """,
            (operator_id,),
        ).fetchone()["last_assignment"]

    def assign_operator(self, ticket_id, operator_id):
        """Hozzárendeli a kiválasztott operátort a bejelentéshez."""

        db = get_db()

        db.execute(
            """
            UPDATE tickets
            SET assigned_to = ?
            WHERE id = ?
            """,
            (operator_id, ticket_id),
        )

        db.commit()

    def update_status(self, ticket_id, status):
        """Módosítja a bejelentés állapotát."""

        db = get_db()

        db.execute(
            """
            UPDATE tickets
            SET status = ?,
                closed_at = CASE
                    WHEN ? = 'closed' THEN CURRENT_TIMESTAMP
                    ELSE NULL
                END
            WHERE id = ?
            """,
            (status, status, ticket_id),
        )

        db.commit()


class TicketEventRepository:
    """A jegyekhez kapcsolódó eseményeket kezeli."""

    def create(self, ticket_id, user_id, event_type, description):
        """Új eseményt rögzít egy jegyhez."""

        db = get_db()

        cursor = db.execute(
            """
            INSERT INTO ticket_events (
                ticket_id,
                user_id,
                event_type,
                description
            )
            VALUES (?, ?, ?, ?)
            """,
            (ticket_id, user_id, event_type, description),
        )

        db.commit()

        return cursor.lastrowid

    def get_by_ticket(self, ticket_id):
        """Lekéri egy jegy összes eseményét időrendi sorrendben."""

        db = get_db()

        return db.execute(
            """
            SELECT * FROM ticket_events
            WHERE ticket_id = ?
            ORDER BY created_at ASC
            """,
            (ticket_id,),
        ).fetchall()


class AuditLogRepository:
    """A rendszer adminisztratív naplóbejegyzéseit kezeli."""

    def create(
        self,
        user_id,
        action,
        target_type=None,
        target_id=None,
        details=None,
    ):
        """Új adminisztratív naplóbejegyzést hoz létre."""

        db = get_db()

        cursor = db.execute(
            """
            INSERT INTO audit_logs (
                user_id,
                action,
                target_type,
                target_id,
                details
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (user_id, action, target_type, target_id, details),
        )

        db.commit()

        return cursor.lastrowid

    def get_all(self):
        """Lekéri az összes naplóbejegyzést időrendi sorrendben."""

        db = get_db()

        return db.execute(
            """
            SELECT * FROM audit_logs
            ORDER BY created_at DESC
            """
        ).fetchall()
