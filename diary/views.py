from django.shortcuts import render, get_object_or_404, redirect
from .models import DiaryEntry
from .forms import DiaryEntryForm
def entry_list(request):
    entries = DiaryEntry.objects.order_by('-created_at')
    return render(request, 'diary/entry_list.html', {'entries': entries})

def entry_detail(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk)
    return render(request, 'diary/entry_detail.html', {'entry': entry})

def entry_create(request):
    if request.method == 'POST':
        form = DiaryEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('entry_list')
    else:
        form = DiaryEntryForm()
    return render(request, 'diary/entry_form.html', {'form': form})

def entry_update(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk)
    if request.method == 'POST':
        form = DiaryEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('entry_detail', pk=pk)
    else:
        form = DiaryEntryForm(instance=entry)
    return render(request, 'diary/entry_form.html', {'form': form})

def entry_delete(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk)
    if request.method == 'POST':
        entry.delete()
        return redirect('entry_list')
    return render(request, 'diary/entry_confirm_delete.html', {'entry': entry})