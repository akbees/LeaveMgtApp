from django.db import migrations


def seed_departments(apps, schema_editor):
    DepartmentModel = apps.get_model("accounts", "Department")
    database = schema_editor.connection.alias

    for name in ("it", "hr", "finance", "marketing"):
        DepartmentModel.objects.using(database).get_or_create(name=name)


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0002_seed_roles"),
    ]

    operations = [
        migrations.RunPython(
            seed_departments,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
