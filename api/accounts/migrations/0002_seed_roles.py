from django.db import migrations


def seed_roles(apps, schema_editor):
    RoleModel = apps.get_model("accounts", "Role")
    database = schema_editor.connection.alias

    for name in ("admin", "manager", "employee"):
        RoleModel.objects.using(database).get_or_create(name=name)


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            seed_roles,
            reverse_code=migrations.RunPython.noop,
        ),
    ]