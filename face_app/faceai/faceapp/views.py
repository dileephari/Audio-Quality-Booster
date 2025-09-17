import os
from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from .form import AudioUploadForm
from .models import AudioFile
from pydub import AudioSegment
from pydub.effects import normalize
from pydub.effects import speedup, normalize, low_pass_filter, high_pass_filter
from .models import AudioFile, ProcessedAudio
import librosa
import soundfile as sf
import numpy as np
import noisereduce as nr
from faceapp.form import CustomUserForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout




def home(request):
    return render(request, 'index.html')





# ---------- Utility ----------
def professional_audio_enhance(input_path, output_path, effect="normal", noise_level="full"):
    y, sr = librosa.load(input_path, sr=None)

    # ---------------- Noise Reduction ---------------- #
    if noise_level != "none":
        import noisereduce as nr
        prop_decrease = 0.5  # default light reduction
        if noise_level == "full":
            prop_decrease = 0.9
        elif noise_level == "light":
            prop_decrease = 0.5
        y = nr.reduce_noise(y=y, sr=sr, prop_decrease=prop_decrease)

    # ---------------- Normalization ---------------- #
    y = y / np.max(np.abs(y))
    rms = np.sqrt(np.mean(y**2))
    target_rms = 0.1
    y = y * (target_rms / (rms + 1e-6))

    # ---------------- Effects ---------------- #
    if effect == "fast":
        y = librosa.effects.time_stretch(y, rate=1.3)
    elif effect == "slow":
        y = librosa.effects.time_stretch(y, rate=0.8)
    elif effect == "robot":
        y = librosa.effects.pitch_shift(y, n_steps=-3, sr=sr)
        y = librosa.effects.time_stretch(y, rate=1.1)
    elif effect == "deep":
        y = librosa.effects.pitch_shift(y, n_steps=-5, sr=sr)
    elif effect == "highpitch":
        y = librosa.effects.pitch_shift(y, n_steps=5, sr=sr)

    # ---------------- Save WAV ---------------- #
    sf.write(output_path, y, sr, subtype='PCM_24')

    # ---------------- Optional MP3 ---------------- #
    audio_segment = AudioSegment.from_wav(output_path)
    audio_segment = audio_segment.high_pass_filter(80)
    audio_segment = audio_segment.low_pass_filter(15000)
    audio_segment.export(output_path.replace(".wav",".mp3"), format="mp3", bitrate="320k")





def upload_audio(request):
    if request.method == "POST":
        form = AudioUploadForm(request.POST, request.FILES)
        if form.is_valid():
            audio_instance = form.save()

            input_path = audio_instance.file.path
            processed_dir = os.path.join(settings.MEDIA_ROOT, "processed_audios")
            os.makedirs(processed_dir, exist_ok=True)

            filename_base = os.path.splitext(os.path.basename(input_path))[0]
            output_path = os.path.join(processed_dir, f"{filename_base}_processed.wav")

            effect = form.cleaned_data['effect']

            # Process high-quality audio
            professional_audio_enhance(input_path, output_path, effect)

            # Save processed audio
            processed_instance = ProcessedAudio.objects.create(
                original_file=audio_instance,
                processed_file=f'processed_audios/{os.path.basename(output_path)}'
            )

            return redirect('result', pk=processed_instance.id)
    else:
        form = AudioUploadForm()

    return render(request, "upload.html", {"form": form})


def result(request, pk):
    processed_instance = get_object_or_404(ProcessedAudio, pk=pk)
    return render(request, "result.html", {"audio": processed_instance})



def register(request):
    form=CustomUserForm()
    if request.method=='POST':
        form=CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Registarion Success You can Login Now..!")
            return redirect('/login')
    return render(request,"register.html",{'form':form})


def logout_view(request):
  if request.user.is_authenticated:
    logout(request)
    messages.success(request,"Loged out Successfully")
  return redirect("/")



def login_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('home')  # Replace 'home' with your desired redirect URL
        else:
            messages.error(request, 'Incorrect username or password.')
    
    return render(request, 'login.html')    

