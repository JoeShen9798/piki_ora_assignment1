from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Doctor, AppointmentSlot, Appointment
from .forms import RegisterForm, DoctorForm, SlotForm
def home(request):
    return render(request, 'appointments/home.html')


def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'appointments/doctor_list.html', {'doctors': doctors})


def slot_list(request):
    slots = AppointmentSlot.objects.filter(is_booked=False)
    return render(request, 'appointments/slot_list.html', {'slots': slots})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, 'Registration successful.')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'appointments/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Login successful.')
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'appointments/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')

@login_required
def book_appointment(request, slot_id):
    slot = get_object_or_404(AppointmentSlot, id=slot_id)

    if slot.is_booked:
        messages.error(request, 'This appointment slot is already booked.')
        return redirect('slot_list')

    if request.method == 'POST':
        Appointment.objects.create(
            patient=request.user,
            slot=slot
        )
        slot.is_booked = True
        slot.save()

        messages.success(request, 'Appointment booked successfully.')
        return redirect('my_appointments')

    return render(request, 'appointments/book_appointment.html', {'slot': slot})


@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(patient=request.user)
    return render(request, 'appointments/my_appointments.html', {'appointments': appointments})


@login_required
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, patient=request.user)

    if request.method == 'POST':
        slot = appointment.slot
        slot.is_booked = False
        slot.save()

        appointment.delete()

        messages.success(request, 'Appointment cancelled successfully.')
        return redirect('my_appointments')

    return render(request, 'appointments/cancel_appointment.html', {'appointment': appointment})

@login_required
def edit_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, patient=request.user)

    old_slot = appointment.slot
    available_slots = AppointmentSlot.objects.filter(is_booked=False)

    if request.method == 'POST':
        new_slot_id = request.POST.get('slot')
        new_slot = get_object_or_404(AppointmentSlot, id=new_slot_id)

        old_slot.is_booked = False
        old_slot.save()

        new_slot.is_booked = True
        new_slot.save()

        appointment.slot = new_slot
        appointment.save()

        messages.success(request, 'Appointment updated successfully.')
        return redirect('my_appointments')

    return render(request, 'appointments/edit_appointment.html', {
        'appointment': appointment,
        'available_slots': available_slots
    })

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    doctors = Doctor.objects.all()
    slots = AppointmentSlot.objects.all()
    appointments = Appointment.objects.all()

    return render(request, 'appointments/admin_dashboard.html', {
        'doctors': doctors,
        'slots': slots,
        'appointments': appointments
    })


@login_required
def admin_doctors(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    doctors = Doctor.objects.all()
    return render(request, 'appointments/admin_doctors.html', {'doctors': doctors})


@login_required
def admin_add_doctor(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    if request.method == 'POST':
        form = DoctorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor added successfully.')
            return redirect('admin_doctors')
    else:
        form = DoctorForm()

    return render(request, 'appointments/admin_doctor_form.html', {'form': form})


@login_required
def admin_edit_doctor(request, doctor_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)

        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor updated successfully.')
            return redirect('admin_doctors')
    else:
        form = DoctorForm(instance=doctor)

    return render(request, 'appointments/admin_doctor_form.html', {'form': form})


@login_required
def admin_delete_doctor(request, doctor_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        doctor.delete()
        messages.success(request, 'Doctor deleted successfully.')
        return redirect('admin_doctors')

    return render(request, 'appointments/admin_delete_doctor.html', {'doctor': doctor})

@login_required
def admin_slots(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    slots = AppointmentSlot.objects.all()
    return render(request, 'appointments/admin_slots.html', {'slots': slots})


@login_required
def admin_add_slot(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    if request.method == 'POST':
        form = SlotForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment slot added successfully.')
            return redirect('admin_slots')
    else:
        form = SlotForm()

    return render(request, 'appointments/admin_slot_form.html', {'form': form})


@login_required
def admin_edit_slot(request, slot_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    slot = get_object_or_404(AppointmentSlot, id=slot_id)

    if request.method == 'POST':
        form = SlotForm(request.POST, instance=slot)

        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment slot updated successfully.')
            return redirect('admin_slots')
    else:
        form = SlotForm(instance=slot)

    return render(request, 'appointments/admin_slot_form.html', {'form': form})


@login_required
def admin_delete_slot(request, slot_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    slot = get_object_or_404(AppointmentSlot, id=slot_id)

    if request.method == 'POST':
        slot.delete()
        messages.success(request, 'Appointment slot deleted successfully.')
        return redirect('admin_slots')

    return render(request, 'appointments/admin_delete_slot.html', {'slot': slot})

@login_required
def admin_appointments(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    appointments = Appointment.objects.all()
    return render(request, 'appointments/admin_appointments.html', {'appointments': appointments})


@login_required
def admin_cancel_appointment(request, appointment_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    appointment = get_object_or_404(Appointment, id=appointment_id)

    if request.method == 'POST':
        slot = appointment.slot
        slot.is_booked = False
        slot.save()

        appointment.delete()

        messages.success(request, 'Appointment cancelled successfully.')
        return redirect('admin_appointments')

    return render(request, 'appointments/admin_cancel_appointment.html', {'appointment': appointment})

@login_required
def admin_users(request):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    users = User.objects.all()
    return render(request, 'appointments/admin_users.html', {'users': users})


@login_required
def admin_delete_user(request, user_id):
    if not request.user.is_staff:
        messages.error(request, 'You are not allowed to access this page.')
        return redirect('home')

    user = get_object_or_404(User, id=user_id)

    if user == request.user:
        messages.error(request, 'You cannot delete your own account.')
        return redirect('admin_users')

    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('admin_users')

    return render(request, 'appointments/admin_delete_user.html', {'user_account': user})