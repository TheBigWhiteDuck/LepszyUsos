import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='WiadomoscDoDziekanatu',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('powod', models.CharField(choices=[('tok_studiow', 'Sprawy toku studiów (urlop, wznowienie, powtarzanie)'), ('zaswiadczenia', 'Zaświadczenia i legitymacja'), ('stypendia', 'Stypendia i opłaty'), ('oceny', 'Oceny i zaliczenia (wpisy, korekty)'), ('plan', 'Plan zajęć i zapisy na kursy'), ('inne', 'Inne')], max_length=20, verbose_name='powód kontaktu')),
                ('temat', models.CharField(max_length=150, verbose_name='temat')),
                ('tresc', models.TextField(verbose_name='treść')),
                ('data_wyslania', models.DateTimeField(auto_now_add=True, verbose_name='data wysłania')),
                ('wyslano', models.BooleanField(default=False, verbose_name='wysłano e-mail')),
                ('nadawca', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wiadomosci_do_dziekanatu', to=settings.AUTH_USER_MODEL, verbose_name='nadawca')),
            ],
            options={
                'verbose_name': 'wiadomość do dziekanatu',
                'verbose_name_plural': 'wiadomości do dziekanatu',
                'ordering': ['-data_wyslania'],
            },
        ),
    ]
