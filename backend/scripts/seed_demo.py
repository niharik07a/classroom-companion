
from getpass import getpass

from sqlalchemy import select

from app.core.security import hash_password
from app.database.session import SessionLocal
from app.models.school import School
from app.models.classroom import Classroom
from app.models.user import User
from app.models.membership import Membership
from app.models.teacher_profile import TeacherProfile


SCHOOL_NAME = "Demo School"
CLASS_NAME = "Class 10 - A"
TEACHER_NAME = "Demo Teacher"
TEACHER_EMAIL = "teacher@example.com"
EMPLOYEE_ID = "DEMO-T001"


def seed_demo_data() -> None:
    password = getpass("Enter a temporary demo teacher password: ")

    if not 12 <= len(password) <= 128:
        raise ValueError(
            "Password must contain between 12 and 128 characters."
        )

    password_confirmation = getpass("Confirm the password: ")

    if password != password_confirmation:
        raise ValueError("Passwords do not match.")

    db = SessionLocal()

    try:
        # 1. Create or retrieve the demo school.
        school = db.scalar(
            select(School).where(School.name == SCHOOL_NAME)
        )

        if school is None:
            school = School(
                name=SCHOOL_NAME,
                timezone="Asia/Kolkata",
            )
            db.add(school)
            db.flush()

        # 2. Create or retrieve the classroom.
        classroom = db.scalar(
            select(Classroom).where(
                Classroom.school_id == school.id,
                Classroom.name == CLASS_NAME,
            )
        )

        if classroom is None:
            classroom = Classroom(
                school_id=school.id,
                name=CLASS_NAME,
                grade_level="10",
                section="A",
            )
            db.add(classroom)
            db.flush()

        # 3. Create or retrieve the teacher account.
        teacher = db.scalar(
            select(User).where(User.email == TEACHER_EMAIL)
        )

        if teacher is None:
            teacher = User(
                full_name=TEACHER_NAME,
                email=TEACHER_EMAIL,
                password_hash=hash_password(password),
                is_active=True,
            )
            db.add(teacher)
            db.flush()
        else:
            # This is a dedicated demo account.
            teacher.password_hash = hash_password(password)
            teacher.is_active = True

        db.flush()

        # 4. Create or retrieve the teacher membership.
        membership = db.scalar(
            select(Membership).where(
                Membership.user_id == teacher.id,
                Membership.school_id == school.id,
                Membership.classroom_id == classroom.id,
                Membership.role == "teacher",
            )
        )

        if membership is None:
            membership = Membership(
                user_id=teacher.id,
                school_id=school.id,
                classroom_id=classroom.id,
                role="teacher",
                is_active=True,
            )
            db.add(membership)
        else:
            membership.is_active = True

        # 5. Create or retrieve the teacher profile.
        profile = db.scalar(
            select(TeacherProfile).where(
                TeacherProfile.user_id == teacher.id,
                TeacherProfile.school_id == school.id,
            )
        )

        if profile is None:
            profile = TeacherProfile(
                user_id=teacher.id,
                school_id=school.id,
                employee_identifier=EMPLOYEE_ID,
                designation="Teacher",
            )
            db.add(profile)

        db.commit()

        print("\nDemo data created successfully.")
        print(f"School: {school.name}")
        print(f"Class: {classroom.name}")
        print(f"Teacher: {teacher.full_name}")
        print(f"Login email: {TEACHER_EMAIL}")
        print(f"Teacher user ID: {teacher.id}")
        print("Password: Set privately (not displayed)")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_demo_data()
