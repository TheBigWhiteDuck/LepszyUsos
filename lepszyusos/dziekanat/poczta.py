"""Wysyłka wiadomości do dziekanatu e-mailem (SMTP Ethereal albo konsola)."""
import logging
import smtplib

from django.conf import settings
from django.core.mail import EmailMessage

log = logging.getLogger(__name__)


def zbuduj_email(wiadomosc):
    u = wiadomosc.nadawca
    dane = [
        f'Nadawca: {u.get_full_name() or u.username} ({u.username})',
        f'E-mail: {u.email or "-"}',
    ]
    if u.nr_albumu:
        dane.append(f'Numer albumu: {u.nr_albumu}')
    dane.append(f'Powód kontaktu: {wiadomosc.get_powod_display()}')
    tresc = '\n'.join(dane) + '\n\n' + wiadomosc.tresc + '\n\n-- \nWysłano z LepszyUSOS'
    return EmailMessage(
        subject=wiadomosc.temat_maila,
        body=tresc,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.DZIEKANAT_EMAIL],
        reply_to=[u.email] if u.email else None,
    )


def wyslij_do_dziekanatu(wiadomosc):
    """Wysyła e-mail. Zwraca True, jeśli serwer przyjął wiadomość."""
    try:
        zbuduj_email(wiadomosc).send(fail_silently=False)
        return True
    except (smtplib.SMTPException, OSError) as exc:
        log.warning('Nie udało się wysłać wiadomości do dziekanatu: %s', exc)
        return False
