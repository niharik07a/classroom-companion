
import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.database.session import Base

# Import every model so SQLAlchemy registers all fourteen tables.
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


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    engine.dispose()


def test_all_fourteen_model_tables_are_registered():
    expected_tables = {
        "schools",
        "classes",
        "users",
        "memberships",
        "student_profiles",
        "teacher_profiles",
        "assignments",
        "assignment_progress",
        "submissions",
        "feedback",
        "activity_events",
        "telegram_identities",
        "invitations",
        "reminder_logs",
    }

    actual_tables = set(Base.metadata.tables.keys())

    assert actual_tables == expected_tables


def test_school_and_classroom_relationship(db_session):
    school = School(
        name="Demo School",
        timezone="Asia/Kolkata",
    )

    classroom = Classroom(
        name="Class 10",
        grade_level="10",
        section="A",
    )

    school.classes.append(classroom)

    db_session.add(school)
    db_session.commit()

    assert classroom.school_id == school.id
    assert classroom.school.name == "Demo School"
    assert len(school.classes) == 1


def test_valid_user_membership(db_session):
    school = School(name="Demo School")

    classroom = Classroom(
        name="Class 10",
        grade_level="10",
        section="A",
    )

    user = User(full_name="Test Teacher")

    db_session.add(school)
    db_session.flush()

    classroom.school_id = school.id

    db_session.add_all([classroom, user])
    db_session.flush()

    membership = Membership(
        user_id=user.id,
        school_id=school.id,
        classroom_id=classroom.id,
        role="teacher",
    )

    db_session.add(membership)
    db_session.commit()

    assert membership.role == "teacher"
    assert membership.school_id == school.id
    assert membership.classroom_id == classroom.id


def test_invalid_membership_role_is_rejected(db_session):
    school = School(name="Demo School")
    user = User(full_name="Test User")

    db_session.add_all([school, user])
    db_session.flush()

    invalid_membership = Membership(
        user_id=user.id,
        school_id=school.id,
        classroom_id=None,
        role="invalid_role",
    )

    db_session.add(invalid_membership)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()


def test_coordinator_cannot_have_classroom(db_session):
    school = School(name="Demo School")
    user = User(full_name="Test Coordinator")

    db_session.add_all([school, user])
    db_session.flush()

    classroom = Classroom(
        school_id=school.id,
        name="Class 10",
        grade_level="10",
        section="A",
    )

    db_session.add(classroom)
    db_session.flush()

    invalid_membership = Membership(
        user_id=user.id,
        school_id=school.id,
        classroom_id=classroom.id,
        role="coordinator",
    )

    db_session.add(invalid_membership)

    with pytest.raises(IntegrityError):
        db_session.commit()

    db_session.rollback()
