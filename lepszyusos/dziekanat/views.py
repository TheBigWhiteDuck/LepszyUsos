from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import WiadomoscForm
from .models import WiadomoscDoDziekanatu
from .poczta import wyslij_do_dziekanatu


@login_required
def napisz(request):
    form = WiadomoscForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        wiadomosc = form.save(commit=False)
        wiadomosc.nadawca = request.user
        wiadomosc.save()
        wiadomosc.wyslano = wyslij_do_dziekanatu(wiadomosc)
        wiadomosc.save(update_fields=['wyslano'])
        if wiadomosc.wyslano:
            messages.success(request, 'Wiadomość została wysłana do dziekanatu.')
        else:
            messages.warning(request, 'Wiadomość zapisano, ale nie udało się jej wysłać e-mailem. Spróbuj później.')
        return redirect('dziekanat_szczegoly', pk=wiadomosc.pk)
    return render(request, 'dziekanat/napisz.html', {'form': form})


@login_required
def lista(request):
    wiadomosci = WiadomoscDoDziekanatu.objects.filter(nadawca=request.user)
    return render(request, 'dziekanat/lista.html', {'wiadomosci': wiadomosci})


@login_required
def szczegoly(request, pk):
    # każdy widzi tylko swoje wiadomości, cudza daje 404
    wiadomosc = get_object_or_404(WiadomoscDoDziekanatu, pk=pk, nadawca=request.user)
    return render(request, 'dziekanat/szczegoly.html', {'w': wiadomosc})
