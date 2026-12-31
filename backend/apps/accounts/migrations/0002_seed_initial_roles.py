from django.db import migrations


def seed_roles(apps, schema_editor):
    Role = apps.get_model("accounts", "Role")
    initial_roles = [
        ("donor", "Donor", "Financial contributor to BaHam initiatives."),
        ("volunteer", "Volunteer", "Non-financial contributor offering skills, time, or resources."),
        (
            "organization_representative",
            "Organization Representative",
            "Representative of a charitable or Jihadi organization.",
        ),
    ]
    for code, name, description in initial_roles:
        Role.objects.get_or_create(
            code=code,
            defaults={"name": name, "description": description, "is_active": True},
        )


def unseed_roles(apps, schema_editor):
    Role = apps.get_model("accounts", "Role")
    Role.objects.filter(
        code__in=["donor", "volunteer", "organization_representative"]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_roles, unseed_roles),
    ]
