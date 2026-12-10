from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("gamification", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(name="UserAchievement"),
        migrations.DeleteModel(name="Achievement"),
    ]
