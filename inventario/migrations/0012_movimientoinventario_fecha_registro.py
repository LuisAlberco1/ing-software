from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("inventario", "0011_productoimagen"),
    ]

    operations = [
        migrations.AddField(
            model_name="movimientoinventario",
            name="fecha_registro",
            field=models.DateTimeField(auto_now_add=True),
        ),
    ]
