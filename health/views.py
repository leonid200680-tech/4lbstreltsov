import json
from django.conf import settings
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponseRedirect, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .forms import RecordForm, HealthRecordForm
from .models import HealthRecord
from .validators import validate_json_bytes, ValidationError
from . import utils


# ---------- ГЛАВНАЯ ----------
def index(request):
    """Две вкладки: файлы и БД. AJAX-поиск работает по БД."""
    files = utils.list_data_files()
    file_records = []
    for f in files:
        file_records.extend(utils.read_records(f))

    keys, rows = utils.flatten_records(file_records)

    db_records = HealthRecord.objects.all()

    return render(request, 'health/index.html', {
        'files': files,
        'files_exist': bool(files),
        'keys': keys,
        'rows': rows,
        'db_records': db_records,
    })


# ---------- ДОБАВЛЕНИЕ (выбор источника) ----------
def add_record(request):
    """source = 'file' или 'db' — из формы."""
    source = request.POST.get('source') or request.GET.get('source') or 'file'

    if request.method == 'POST':
        if source == 'db':
            form = HealthRecordForm(request.POST)
            if form.is_valid():
                data = form.cleaned_data
                if HealthRecord.exists_duplicate(data):
                    messages.error(request, 'Такая запись уже есть в БД.')
                else:
                    form.save()
                    messages.success(request, 'Запись сохранена в БД.')
                    return HttpResponseRedirect(reverse('index') + '?tab=db')
        else:
            form = RecordForm(request.POST)
            if form.is_valid():
                utils.save_record_as_file(form.cleaned_data)
                messages.success(request, 'Запись сохранена в JSON-файл.')
                return HttpResponseRedirect(reverse('index') + '?tab=files')
    else:
        form = HealthRecordForm() if source == 'db' else RecordForm()

    return render(request, 'health/add.html', {'form': form, 'source': source})


# ---------- РЕДАКТИРОВАНИЕ (только БД) ----------
def edit_record(request, pk):
    record = get_object_or_404(HealthRecord, pk=pk)
    if request.method == 'POST':
        form = HealthRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись обновлена.')
            return HttpResponseRedirect(reverse('index') + '?tab=db')
    else:
        form = HealthRecordForm(instance=record)
    return render(request, 'health/edit.html', {'form': form, 'record': record})


# ---------- УДАЛЕНИЕ (только БД, через AJAX) ----------
def delete_record(request, pk):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)
    record = get_object_or_404(HealthRecord, pk=pk)
    record.delete()
    return JsonResponse({'ok': True})


# ---------- AJAX-ПОИСК ПО БД ----------
def search_records(request):
    """
    Поиск по текстовым полям: full_name, gender.
    Возвращает JSON-массив для рендера на клиенте.
    """
    q = request.GET.get('q', '').strip()
    qs = HealthRecord.objects.all()
    if q:
        qs = qs.filter(Q(full_name__icontains=q) | Q(gender__icontains=q))

    data = [
        {
            'id': r.id,
            'full_name': r.full_name,
            'age': r.age,
            'gender': r.get_gender_display(),
            'weight': r.weight,
            'height': r.height,
            'heart_rate': r.heart_rate,
            'blood_sugar': r.blood_sugar,
            'saturation': r.saturation,
            'edit_url': reverse('edit_record', args=[r.pk]),
        }
        for r in qs
    ]
    return JsonResponse({'results': data})


# ---------- ЗАГРУЗКА ФАЙЛА (без изменений) ----------
def upload_file(request):
    if request.method == 'POST':
        uploaded = request.FILES.get('file')
        if not uploaded:
            messages.error(request, 'Файл не выбран.')
            return HttpResponseRedirect(reverse('upload_file'))
        if uploaded.size > settings.MAX_UPLOAD_SIZE:
            messages.error(request, 'Файл больше 5 МБ.')
            return HttpResponseRedirect(reverse('upload_file'))
        raw = uploaded.read()
        try:
            validate_json_bytes(raw)
        except ValidationError as e:
            messages.error(request, f'Файл невалиден и удалён: {e}')
            return HttpResponseRedirect(reverse('upload_file'))
        path = utils.save_uploaded_file(raw)
        messages.success(request, f'Файл загружен: {path.name}')
        return HttpResponseRedirect(reverse('index') + '?tab=files')
    return render(request, 'health/upload.html')