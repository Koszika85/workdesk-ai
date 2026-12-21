"""Modulo contenente le classi repository per la gestione delle operazioni sul database."""

from app.database import get_db


class UserRepository:
    """Gestisce le operazioni sul database relative agli utenti."""

    def get_by_id(self, user_id):
        """Cerca un utente in base al suo ID."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    def get_by_email(self, email):
        """Cerca un utente in base all'indirizzo e-mail."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,),
        ).fetchone()

    def get_by_username(self, username):
        """Cerca un utente in base al nome utente."""

        db = get_db()

        return db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    def get_all(self):
        """Recupera tutti gli utenti senza includere gli hash delle password."""

        db = get_db()

        return db.execute("""
            SELECT id, username, email, role, department_id,
                   is_active, created_at
            FROM users
            ORDER BY id
            """).fetchall()

    def get_operators(self):
        """Recupera gli operatori attivi."""

        db = get_db()

        return db.execute("""
            SELECT id, username, department_id
            FROM users
            WHERE role = 'operator'
            AND is_active = 1
            ORDER BY id
            """).fetchall()

    def update_role(self, user_id, role):
        """Modifica il ruolo di un utente."""

        db = get_db()

        db.execute(
            "UPDATE users SET role = ? WHERE id = ?",
            (role, user_id),
        )

        db.commit()

    def create(self, username, email, password_hash, role="member"):
        """Crea un nuovo utente nel database."""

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
    """Gestisce le operazioni sul database relative ai reparti aziendali."""

    def get_all(self):
        """Recupera tutti i reparti in ordine alfabetico."""

        db = get_db()

        return db.execute("SELECT * FROM departments ORDER BY name").fetchall()

    def get_by_id(self, department_id):
        """Cerca un reparto in base al suo ID."""

        db = get_db()

        return db.execute(
            "SELECT * FROM departments WHERE id = ?",
            (department_id,),
        ).fetchone()

    def create(self, name, description=None):
        """Crea un nuovo reparto nel database."""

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
    """Gestisce le operazioni sul database relative alle segnalazioni."""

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
        """Crea una nuova segnalazione nel database."""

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
        """Cerca una segnalazione in base al suo ID."""

        db = get_db()

        return db.execute(
            """
            SELECT
                tickets.*,
                creator.username AS creator_username,
                assigned_operator.username AS assigned_operator_username
            FROM tickets
            JOIN users AS creator ON creator.id = tickets.created_by
            LEFT JOIN users AS assigned_operator
                ON assigned_operator.id = tickets.assigned_to
            WHERE tickets.id = ?
            """,
            (ticket_id,),
        ).fetchone()

    def get_by_creator(self, user_id):
        """Recupera le segnalazioni create dall'utente specificato."""

        db = get_db()

        return db.execute(
            """
            SELECT * FROM tickets
            WHERE created_by = ?
            ORDER BY created_at DESC
            """,
            (user_id,),
        ).fetchall()

    def get_all(
        self,
        search="",
        status="",
        priority="",
        creator_id="",
        operator_id="",
        date_from="",
        date_to="",
    ):
        """Recupera le segnalazioni che soddisfano i criteri di filtro."""

        db = get_db()

        return db.execute(
            """
            SELECT
                tickets.*,
                creator.username AS creator_username,
                assigned_operator.username AS assigned_operator_username
            FROM tickets
            JOIN users AS creator ON creator.id = tickets.created_by
            LEFT JOIN users AS assigned_operator
                ON assigned_operator.id = tickets.assigned_to
            WHERE (? = '' OR tickets.title LIKE ?)
            AND (? = '' OR tickets.status = ?)
            AND (? = '' OR tickets.priority = ?)
            AND (? = '' OR tickets.created_by = ?)
            AND (? = '' OR tickets.assigned_to = ?)
            AND (? = '' OR date(tickets.created_at) >= date(?))
            AND (? = '' OR date(tickets.created_at) <= date(?))
            ORDER BY tickets.created_at DESC
            """,
            (
                search,
                f"%{search}%",
                status,
                status,
                priority,
                priority,
                creator_id,
                creator_id,
                operator_id,
                operator_id,
                date_from,
                date_from,
                date_to,
                date_to,
            ),
        ).fetchall()

    def get_dashboard_stats(self):
        """Recupera le statistiche necessarie per la dashboard gestionale."""

        db = get_db()

        return db.execute("""
            SELECT
                COUNT(*) AS total,
                SUM(CASE WHEN status = 'open' THEN 1 ELSE 0 END) AS open,
                SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) AS in_progress,
                SUM(CASE WHEN status = 'closed' THEN 1 ELSE 0 END) AS closed,
                SUM(CASE WHEN priority = 'urgent' THEN 1 ELSE 0 END) AS urgent,
                SUM(CASE WHEN priority = 'high' THEN 1 ELSE 0 END) AS high
            FROM tickets
            """).fetchone()

    def count_active_by_operator(self, operator_id):
        """Conta le segnalazioni attive assegnate all'operatore."""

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
        """Recupera la data dell'ultima assegnazione effettuata all'operatore."""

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
        """Assegna l'operatore selezionato alla segnalazione."""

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
        """Modifica lo stato della segnalazione."""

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
    """Gestisce gli eventi associati alle segnalazioni."""

    def create(self, ticket_id, user_id, event_type, description):
        """Registra un nuovo evento per una segnalazione."""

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
        """Recupera tutti gli eventi di una segnalazione in ordine cronologico."""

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
    """Gestisce le voci del registro amministrativo del sistema."""

    def create(
        self,
        user_id,
        action,
        target_type=None,
        target_id=None,
        details=None,
    ):
        """Crea una nuova voce nel registro amministrativo."""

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
        """Recupera tutte le voci del registro in ordine cronologico."""

        db = get_db()

        return db.execute("""
            SELECT
                audit_logs.*,
                users.username AS actor_username
            FROM audit_logs
            LEFT JOIN users ON users.id = audit_logs.user_id
            ORDER BY audit_logs.created_at DESC, audit_logs.id DESC
            """).fetchall()
