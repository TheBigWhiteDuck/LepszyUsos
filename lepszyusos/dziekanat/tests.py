from unittest import mock

from django.core import mail
from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from .models import WiadomoscDoDziekanatu


class DziekanatTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            'student', password='x', email='jan@example.com',
            first_name='Jan', last_name='Kowalski', nr_albumu='123456')
        self.inny = User.objects.create_user('inny', password='x', email='inny@example.com', nr_albumu='654321')
        self.dane = {'powod': 'stypendia', 'temat': 'Stypendium rektora',
                     'tresc': 'Dzień dobry, chciałbym zapytać o termin wypłaty stypendium.'}

    def test_wymaga_logowania(self):
        for nazwa in ('dziekanat_napisz', 'dziekanat_lista'):
            r = self.client.get(reverse(nazwa))
            self.assertEqual(r.status_code, 302)
            self.assertIn(reverse('login'), r.url)

    def test_wyslanie_wiadomosci(self):
        self.client.login(username='student', password='x')
        r = self.client.post(reverse('dziekanat_napisz'), self.dane)
        w = WiadomoscDoDziekanatu.objects.get()
        self.assertRedirects(r, reverse('dziekanat_szczegoly', args=[w.pk]))
        self.assertEqual(w.nadawca, self.student)
        self.assertTrue(w.wyslano)
        self.assertEqual(len(mail.outbox), 1)
        m = mail.outbox[0]
        self.assertEqual(m.subject, '[Stypendia i opłaty] Stypendium rektora')
        self.assertEqual(m.to, ['dziekanat@lepszyusos.pl'])
        self.assertEqual(m.reply_to, ['jan@example.com'])
        self.assertIn('123456', m.body)

    def test_nadawca_z_konta_nie_z_formularza(self):
        self.client.login(username='student', password='x')
        self.client.post(reverse('dziekanat_napisz'), {**self.dane, 'nadawca': self.inny.pk})
        self.assertEqual(WiadomoscDoDziekanatu.objects.get().nadawca, self.student)

    def test_walidacja(self):
        self.client.login(username='student', password='x')
        for zle in ({'powod': ''}, {'powod': 'zly'}, {'temat': 'abc'}, {'tresc': 'za krotko'}):
            with self.subTest(zle=zle):
                r = self.client.post(reverse('dziekanat_napisz'), {**self.dane, **zle})
                self.assertEqual(r.status_code, 200)
        self.assertFalse(WiadomoscDoDziekanatu.objects.exists())
        self.assertEqual(len(mail.outbox), 0)

    def test_lista_tylko_swoje(self):
        WiadomoscDoDziekanatu.objects.create(nadawca=self.student, powod='inne', temat='Moja sprawa', tresc='x' * 20)
        WiadomoscDoDziekanatu.objects.create(nadawca=self.inny, powod='inne', temat='Cudza sprawa', tresc='x' * 20)
        self.client.login(username='student', password='x')
        r = self.client.get(reverse('dziekanat_lista'))
        self.assertContains(r, 'Moja sprawa')
        self.assertNotContains(r, 'Cudza sprawa')

    def test_cudza_wiadomosc_404(self):
        cudza = WiadomoscDoDziekanatu.objects.create(nadawca=self.inny, powod='inne', temat='Cudza', tresc='x' * 20)
        self.client.login(username='student', password='x')
        self.assertEqual(self.client.get(reverse('dziekanat_szczegoly', args=[cudza.pk])).status_code, 404)

    def test_blad_serwera_poczty(self):
        self.client.login(username='student', password='x')
        with mock.patch('dziekanat.poczta.EmailMessage.send', side_effect=OSError('brak sieci')):
            self.client.post(reverse('dziekanat_napisz'), self.dane)
        self.assertFalse(WiadomoscDoDziekanatu.objects.get().wyslano)

