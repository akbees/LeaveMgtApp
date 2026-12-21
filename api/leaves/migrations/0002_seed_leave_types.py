from django.db import migrations


def seed_leave_types(apps, schema_editor):
    LeaveTypesModel = apps.get_model("leaves", "LeaveType")
    database = schema_editor.connection.alias

    leave_types = [
        {
            "name": "Annual Leave",
            "permitted_days_per_year": 20,
            "description": "Paid annual leave.",
        },
        {
            "name": "Sick Leave",
            "permitted_days_per_year": 15,
            "description": "Leave for illness or medical reasons.",
        },
        {
            "name": "Unpaid Leave",
            "permitted_days_per_year": 10,
            "description": "Leave without salary payment.",
        },
    ]

    for leave_type in leave_types:
        LeaveTypesModel.objects.using(database).get_or_create(
            name=leave_type["name"],
            defaults={
                "permitted_days_per_year": leave_type["permitted_days_per_year"],
                "description": leave_type["description"],
            },
        )


class Migration(migrations.Migration):
    dependencies = [
        ("leaves", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            seed_leave_types,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
