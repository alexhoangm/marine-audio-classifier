from django.shortcuts import render
from django.core.files import File
import sklearn.preprocessing
from app.models import Document
from django.http import HttpResponse
from django.template import loader
from django.contrib.auth.decorators import login_required





#================================= DEMO UPLOAD FILES =================================
def Document_save(request):
    if request.method=="POST" and 'audio' in request.FILES:
        audio = request.FILES["audio"]
        audio_file = Document.objects.create(name=audio.name,file=audio)
        audio_path = audio_file.file.url

        waveplot_path = waveplot(audio)
        waveplot_path = waveplot_path.split('audio')[-1]

        return render(request, "demo.html", {"audio_path":audio_path, "waveplot_path": waveplot_path})
    else:
        return render(request, "demo.html")





#================================ UPLOAD UPLOAD FILES ================================
@login_required(login_url="/login/")
def Document_save_upload(request):
    if request.method=="POST" and 'audio' in request.FILES:
        audio = request.FILES["audio"]
        audio_file = Document.objects.create(name=audio.name,file=audio)
        audio_path = audio_file.file.url

        waveplot_path = waveplot(audio)
        waveplot_path = waveplot_path.split('audio')[-1]

        spectrogram_path = spectrogram(audio).split('audio')[-1]
        logmel_spectrogram_path = logmel_spectrogram(audio).split('audio')[-1]
        spectral_centroids_path = spectral_centroids(audio).split('audio')[-1]
        spectral_rolloff_path = spectral_rolloff(audio).split('audio')[-1]
        spectral_bandwidth_path = spectral_bandwidth(audio).split('audio')[-1]
        zero_crossing_rate_path = zero_crossing_rate(audio).split('audio')[-1]
        chroma_frequencies_path = chroma_frequencies(audio).split('audio')[-1]
        mfcc_path = mfcc(audio).split('audio')[-1]

        prediction = preprocess(audio)
        pred_table = '<table style="width: 100%; border-collapse: collapse; margin-bottom: 30px;">'
        pred_table += '<tr><th style="background-color: #f2f2f2; text-align: left; padding: 10px;">Species</th><th style="background-color: #f2f2f2; text-align: left; padding: 10px;">Likelihood (%)</th></tr>'
        for k, v in prediction.items():
            likelihood = v * 100
            pred_table += f'<tr><td style="padding: 10px; border-bottom: 1px solid #ddd;">{k}</td><td style="padding: 10px; border-bottom: 1px solid #ddd;">{likelihood:.2f}</td></tr>'
        pred_table += '</table>'
                
 
        return render(request, "upload.html", {"audio_path":audio_path,
                                                "waveplot_path": waveplot_path,
                                                "spectrogram_path": spectrogram_path,
                                                "logmel_spectrogram_path": logmel_spectrogram_path,
                                                "spectral_centroids_path": spectral_centroids_path,
                                                "spectral_rolloff_path": spectral_rolloff_path,
                                                "spectral_bandwidth_path": spectral_bandwidth_path,
                                                "zero_crossing_rate_path": zero_crossing_rate_path,
                                                "chroma_frequencies_path": chroma_frequencies_path,
                                                "mfcc_path": mfcc_path,
                                                "pred_table": pred_table,
                                                })
    else:
        return render(request, "upload.html")





#================================== GENERATE PLOTS ==================================
import librosa
import numpy as np
import matplotlib.pyplot
matplotlib.use('agg')
from audio import settings
import os

def waveplot(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)

    audio_data, sample_rate = librosa.load(audio_path)
    matplotlib.pyplot.figure(figsize=(15,3))
    librosa.display.waveshow(audio_data, sr=sample_rate)

    waveplot_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_waveplot.png'))
    matplotlib.pyplot.savefig(waveplot_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return waveplot_path

def spectrogram(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)

    audio_data, sample_rate = librosa.load(audio_path)
    matplotlib.pyplot.figure(figsize=(15,3))
    spectrogram = np.abs(librosa.stft(audio_data))
    spectrogram_db = librosa.amplitude_to_db(spectrogram, ref=np.max)
    librosa.display.specshow(spectrogram_db, sr=sample_rate)

    spectrogram_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_spectrogram.png'))
    matplotlib.pyplot.savefig(spectrogram_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return spectrogram_path

def logmel_spectrogram(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)

    audio_data, sample_rate = librosa.load(audio_path)
    matplotlib.pyplot.figure(figsize=(15,3))
    S = librosa.feature.melspectrogram(y=audio_data, sr=sample_rate, n_mels=64)
    D = librosa.power_to_db(S, ref=np.max)
    librosa.display.specshow(D, sr=sample_rate);

    logmel_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_logmel.png'))
    matplotlib.pyplot.savefig(logmel_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return logmel_path





#================================ AUDIO FEATURES ================================
import sklearn

def normalize(x, axis=0):
    return sklearn.preprocessing.minmax_scale(x, axis=0)

def spectral_centroids(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)

    spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=sample_rate)[0]

    # Computing the time variable for visualization
    frames = range(len(spectral_centroids))

    # Converts frame counts to time (seconds)
    t = librosa.frames_to_time(frames)

    #Plotting the Spectral Centroid along the waveform
    matplotlib.pyplot.figure(figsize=(15,3))
    librosa.display.waveshow(y=audio_data, sr=sample_rate, alpha=0.4)
    matplotlib.pyplot.plot(t, normalize(spectral_centroids))

    spectral_centroids_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_spectral_centroids.png'))
    matplotlib.pyplot.savefig(spectral_centroids_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return spectral_centroids_path

def spectral_rolloff(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)

    spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=sample_rate)[0]
    frames = range(len(spectral_centroids))
    t = librosa.frames_to_time(frames)

    spectral_rolloff = librosa.feature.spectral_rolloff(y=audio_data+0.01, sr=sample_rate)[0]

    #Plotting the Spectral Rolloff along the waveform
    matplotlib.pyplot.figure(figsize=(15,3))
    librosa.display.waveshow(y=audio_data, sr=sample_rate, alpha=0.4)
    matplotlib.pyplot.plot(t, normalize(spectral_rolloff))

    spectral_rolloff_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_spectral_rolloff.png'))
    matplotlib.pyplot.savefig(spectral_rolloff_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return spectral_rolloff_path

from matplotlib.patches import Patch

def spectral_bandwidth(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)

    spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=sample_rate)[0]
    frames = range(len(spectral_centroids))
    t = librosa.frames_to_time(frames)

    spectral_bandwidth_2 = librosa.feature.spectral_bandwidth(y=audio_data+0.01, sr=sample_rate)[0]
    spectral_bandwidth_3 = librosa.feature.spectral_bandwidth(y=audio_data+0.01, sr=sample_rate, p=3)[0]
    spectral_bandwidth_4 = librosa.feature.spectral_bandwidth(y=audio_data+0.01, sr=sample_rate, p=4)[0]
    
    #Plotting the Spectral Bandwidth along the waveform
    matplotlib.pyplot.figure(figsize=(15, 3))
    librosa.display.waveshow(audio_data, sr=sample_rate, alpha=0.4)
    matplotlib.pyplot.plot(t, normalize(spectral_bandwidth_2), color='r')
    matplotlib.pyplot.plot(t, normalize(spectral_bandwidth_3), color='g')
    matplotlib.pyplot.plot(t, normalize(spectral_bandwidth_4), color='y')
    legend_handles = [
        Patch(color='r', label='p = 2'),
        Patch(color='g', label='p = 3'),
        Patch(color='y', label='p = 4')
    ]
    matplotlib.pyplot.legend(loc='upper left', handles=legend_handles, ncol=len(legend_handles))

    spectral_bandwidth_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_spectral_bandwidth.png'))
    matplotlib.pyplot.savefig(spectral_bandwidth_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return spectral_bandwidth_path

def zero_crossing_rate(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)

    zero_crossing = librosa.zero_crossings(audio_data, pad=False)
    totzcrs = sum(zero_crossing)
    zcrs = librosa.feature.zero_crossing_rate(audio_data)
    matplotlib.pyplot.figure(figsize=(15,3))
    matplotlib.pyplot.plot(zcrs[0])

    zero_crossing_rate_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_zero_crossing_rate.png'))
    matplotlib.pyplot.legend(['total = {}'.format(totzcrs)], loc='upper left')
    matplotlib.pyplot.savefig(zero_crossing_rate_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return zero_crossing_rate_path

def chroma_frequencies(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)
    # Increase or decrease hop_length to change how granular the data is
    hop_length = 5000

    # Chromogram
    chromagram = librosa.feature.chroma_stft(y=audio_data, sr=sample_rate, hop_length=hop_length)

    matplotlib.pyplot.figure(figsize=(15,3))
    librosa.display.specshow(chromagram, x_axis='time', y_axis='chroma', hop_length=hop_length)

    chroma_frequencies_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_chroma_frequencies.png'))
    matplotlib.pyplot.savefig(chroma_frequencies_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return chroma_frequencies_path

def mfcc(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)
    audio_data, sample_rate = librosa.load(audio_path)

    mfccs = librosa.feature.mfcc(y=audio_data, sr=sample_rate)

    matplotlib.pyplot.figure(figsize=(15,3))
    librosa.display.specshow(mfccs, sr=sample_rate)

    mfcc_path =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_mfcc.png'))
    matplotlib.pyplot.savefig(mfcc_path, bbox_inches='tight')
    matplotlib.pyplot.close()

    return mfcc_path





#================================ AUDIO CLASSIFICATION MODEL ================================
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet import preprocess_input

def preprocess(audio):
    audio_path = os.path.join(settings.MEDIA_ROOT, audio.name)

    fig = matplotlib.pyplot.figure()
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

    y, sr = librosa.load(audio_path)
    ms = librosa.feature.melspectrogram(y=y, sr=sr)
    log_ms = librosa.power_to_db(ms, ref=np.max)
    librosa.display.specshow(log_ms, sr=sr)
    
    model_path_img =  os.path.join(settings.MEDIA_ROOT, audio.name.replace('.wav', '_model.png'))
    matplotlib.pyplot.savefig(model_path_img)
    matplotlib.pyplot.close(fig)

    data = image.load_img(model_path_img, target_size=(224, 224))

    data = image.img_to_array(data)
    data = preprocess_input(data)
    data = np.expand_dims(data, axis=0)

    base_model = tf.keras.models.load_model('model.h5')
    # model = tf.keras.models.load_model('model_MobileNetV2.h5')

    base_pred = base_model.predict(data)
    # print(base_pred)

    # Get possible predictions
    dictpred = {0: 'Gray Seal', 1: 'Long-Beaked (Pacific) Common Dolphin', 
                2: 'Pantropical Spotted Dolphin',
                3: 'Ross Seal',
                4: "Grampus Risso's Dolphin", 
                5: 'White-Beaked Dolphin',
                6: 'Finless Porpoise',
                7: 'Weddell Seal',
                8: 'Short-Finned (Pacific) Pilot Whale',
                9: 'New Zealand Fur Seal',
                10: 'Spotted Seal',
                11: 'Southern Right Whale',
                12: 'Leopard Seal',
                13: 'Irawaddy Dolphin',
                14: 'Melon-Headed Whale',
                15: 'False Killer Whale',
                16: 'Minke Whale',
                17: "Commerson's Dolphin",
                18: 'Steller Sea Lion',
                19: 'Clymene Dolphin',
                20: 'Spinner Dolphin',
                21: 'Gray Whale',
                22: 'Ringed Seal',
                23: 'Bowhead Whale',
                24: 'Beluga-White Whale',
                25: 'Rough-Toothed Dolphin',
                26: 'Tucuxi Dolphin',
                27: 'Long-Finned Pilot Whale',
                28: 'Dusky Dolphin',
                29: 'Common Dolphin',
                30: 'Narwhal',
                31: 'Humpback Whale',
                32: 'Killer Whale',
                33: 'Sea Otter',
                34: 'Striped Dolphin',
                35: 'White-sided Dolphin',
                36: 'Ribbon Seal',
                37: 'Juan Fernandez Fur Seal',
                38: 'Harbour Seal',
                39: 'Northern Right Whale',
                40: 'Sperm Whale',
                41: 'Boutu-Amazon River Dolphin',
                42: 'Hooded Seal',
                43: "Dall's Porpoise",
                44: 'Walrus',
                45: 'Finback Whale',
                46: 'West Indian Manatee',
                47: "Heaviside's Dolphin",
                48: 'Atlantic Spotted Dolphin',
                49: 'Harbor Porpoise',
                50: 'Blue Whale',
                51: 'Bottlenose Dolphin',
                52: 'Harp Seal',
                53: "Fraser's Dolphin",
                54: 'Bearded Seal'}
    
    sorted_dict = {dictpred[k]: base_pred[0, k] for k in sorted(dictpred.keys(), key=lambda x: base_pred[0, x], reverse=True) if base_pred[0, k] > 0}

    print(sorted_dict)

    return sorted_dict





#================================ PAGE REDIRECTION ================================
def index(request):
    context = {'segment': 'index'}

    html_template = loader.get_template('index.html')
    return HttpResponse(html_template.render(context, request))

def demo(request):
    context = {'segment': 'demo'}

    html_template = loader.get_template('demo.html')
    return HttpResponse(html_template.render(context, request))

@login_required(login_url="/login/")
def dashboard(request):
    context = {'active_tab': 'dashboard'}

    return render(request, 'dashboard.html', context)

@login_required(login_url="/login/")
def upload(request):
    context = {'active_tab': 'upload'}

    return render(request, 'upload.html', context)

@login_required(login_url="/login/")
def history(request):
    documents = Document.objects.all()
    context = {'active_tab': 'history', 'documents': documents}
    return render(request, 'history.html', context)

@login_required(login_url="/login/")
def labelstudio(request):
    context = {'active_tab': 'profile'}

    return render(request, 'labelstudio.html', context)





#================================ AUTHENTICATION ================================
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from app.forms import LoginForm, SignUpForm

def login_view(request):
    form = LoginForm(request.POST or None)

    msg = None

    if request.method == "POST":

        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("/")
            else:
                msg = 'Invalid credentials'
        else:
            msg = 'Error validating the form'

    return render(request, "login.html", {"form": form, "msg": msg})

def register_user(request):
    msg = None
    success = False

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get("username")
            raw_password = form.cleaned_data.get("password1")
            user = authenticate(username=username, password=raw_password)

            msg = 'User created - please <a href="/login">login</a>.'
            success = True

            return redirect('/login')

        else:
            msg = 'Form is not valid'
    else:
        form = SignUpForm()

    return render(request, "register.html", {"form": form, "msg": msg, "success": success})

def logout_view(request):
    return render(request, 'index.html')





#================================ LABEL STUDIO ================================
def labelstudio_view(request):
    return render(request, 'labelstudio.html')