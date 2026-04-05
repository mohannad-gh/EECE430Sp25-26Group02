from django.shortcuts import render, get_object_or_404, redirect
from .models import VolleyPlayer

def player_list(request):
    players = VolleyPlayer.objects.all()
    return render(request, 'volleyapp/player_list.html', {'players': players})

def player_detail(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    return render(request, 'volleyapp/player_detail.html', {'player': player})

def player_create(request):
    if request.method == 'POST':
        VolleyPlayer.objects.create(
            name=request.POST['name'],
            dateJoined=request.POST['dateJoined'],
            position=request.POST['position'],
            salary=request.POST['salary'],
            contactPerson=request.POST['contactPerson'],
        )
        return redirect('player_list')
    return render(request, 'volleyapp/player_form.html', {'action': 'Add'})

def player_update(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        player.name = request.POST['name']
        player.dateJoined = request.POST['dateJoined']
        player.position = request.POST['position']
        player.salary = request.POST['salary']
        player.contactPerson = request.POST['contactPerson']
        player.save()
        return redirect('player_list')
    return render(request, 'volleyapp/player_form.html', {'action': 'Update', 'player': player})

def player_delete(request, pk):
    player = get_object_or_404(VolleyPlayer, pk=pk)
    if request.method == 'POST':
        player.delete()
        return redirect('player_list')
    return render(request, 'volleyapp/player_confirm_delete.html', {'player': player})