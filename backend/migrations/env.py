
import sys
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from sqlalchemy import engine_from_config, pool

# Add the backend directory so Alembic can import the application.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = PROJECT_ROOT / "backend"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import get_settings
from app.database.session import Base

# Import all models so their tables are registered in Base.metadata.
from app.models.school import School
from app.models.classroom import Classroom
from app.models.user import User
from app.models.membership import Membership
from app.models.student_profile import StudentProfile
from app.models.teacher_profile import TeacherProfile
from app.models.assignment import Assignment
from app.models.assignment_progress import AssignmentProgress
from app.models.submission import Submission
from app.models.feedback import Feedback
from app.models.activity_event import ActivityEvent
from app.models.telegram_identity import TelegramIdentity
from app.models.invitation import Invitation
from app.models.reminder_log import ReminderLog


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Load the database URL from the root .env file.
settings = get_settings()
database_url = settings.DATABASE_URL

# Escape percent characters for ConfigParser interpolation.
config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))

# Use all fourteen registered SQLAlchemy model tables.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations without creating a database connection."""

    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations using a live database connection."""

    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()

    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
