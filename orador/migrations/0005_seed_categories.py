from django.db import migrations

def seed_categories(apps, schema_editor):
    Category = apps.get_model('orador', 'Category')
    default_categories = ["Variado", "Romance", "Documento", "Filosofia"]
    for cat_name in default_categories:
        Category.objects.get_or_create(name=cat_name)

def remove_categories(apps, schema_editor):
    Category = apps.get_model('orador', 'Category')
    default_categories = ["Variado", "Romance", "Documento", "Filosofia"]
    Category.objects.filter(name__in=default_categories).delete()

class Migration(migrations.Migration):
    dependencies = [
        ('orador', '0004_category_pdfdocument_is_public_pdfdocument_category'),
    ]

    operations = [
        migrations.RunPython(seed_categories, remove_categories),
    ]
