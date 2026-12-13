
from django.core.management.base import BaseCommand
from students.models import Student, Classroom
from faker import Faker


class Command(BaseCommand):
    help = "Create 100 fake students"

    def handle(self, *args, **kwargs):

        fake = Faker()

        classroom = Classroom.objects.get(
            name="Python Backend"
        )

        students = []

        for _ in range(100):
            student = Student(
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                age=fake.random_int(min=18, max=35),
                classroom=classroom
            )

            students.append(student)

        Student.objects.bulk_create(students)

        self.stdout.write(
            self.style.SUCCESS(
                "100 students created successfully!"
            )
        )