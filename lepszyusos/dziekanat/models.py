from django.conf import settings
from django.db import models


class WiadomoscDoDziekanatu(models.Model):
    """Wiadomość wysłana przez zalogowanego użytkownika do dziekanatu."""

    class Powod(models.TextChoices):
        TOK_STUDIOW = 'tok_studiow', 'Sprawy toku studiów (urlop, wznowienie, powtarzanie)'
        ZASWIADCZENIA = 'zaswiadczenia', 'Zaświadczenia i legitymacja'
        STYPENDIA = 'stypendia', 'Stypendia i opłaty'
        OCENY = 'oceny', 'Oceny i zaliczenia (wpisy, korekty)'
        PLAN = 'plan', 'Plan zajęć i zapisy na kursy'
        INNE = 'inne', 'Inne'

    nadawca = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
        related_name='wiadomosci_do_dziekanatu', verbose_name='nadawca',
    )
    powod = models.CharField('powód kontaktu', max_length=20, choices=Powod.choices)
    temat = models.CharField('temat', max_length=150)
    tresc = models.TextField('treść')
    data_wyslania = models.DateTimeField('data wysłania', auto_now_add=True)
    wyslano = models.BooleanField('wysłano e-mail', default=False)

    class Meta:
        ordering = ['-data_wyslania']
        verbose_name = 'wiadomość do dziekanatu'
        verbose_name_plural = 'wiadomości do dziekanatu'

    def __str__(self):
        return f'{self.temat} ({self.nadawca})'

    @property
    def temat_maila(self):
        return f'[{self.get_powod_display()}] {self.temat}'
