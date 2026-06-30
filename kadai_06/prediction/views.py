from django.shortcuts import render
from .forms import ImageUploadForm
from django.conf import settings
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img
from tensorflow.keras.preprocessing.image import img_to_array

# kazu henko S
from tensorflow.keras.applications.vgg16 import preprocess_input
from tensorflow.keras.applications.vgg16 import decode_predictions
# kazu henko E

from io import BytesIO
import os


def predict(request):
    if request.method == 'GET':
        form = ImageUploadForm()
        return render(request, 'home.html', {'form': form})
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            img_file = form.cleaned_data['image']
            img_file = BytesIO(img_file.read())
# kazu henko S
#            img = load_img(img_file, target_size=(256, 256))
            img = load_img(img_file, target_size=(224, 224))
# kazu henko S

            img_array = img_to_array(img)
# kazu henko S
#            img_array = img_array.reshape((1, 256, 256, 3))
#            img_array = img_array/255
#            model_path = os.path.join(settings.BASE_DIR, 'prediction', 'models', 'model.h5')
            img_array = img_array.reshape((1, 224, 224, 3))
            img_array = preprocess_input(img_array)
            model_path = os.path.join(settings.BASE_DIR, 'prediction', 'models', 'vgg16.h5')
# kazu henko E
            # model = load_model(model_path)
            model = load_model(model_path, compile=False)
            result = model.predict(img_array)
# kazu henko S
            #prediction = decode_predictions(result)
            predictions = decode_predictions(result, top=5)[0]
#            if result[0][0] > result[0][1]:
#                prediction = '猫'
#            else:
#                prediction = '犬'
#            return render(request, 'home.html', {'form': form, 'predictions': predictions})
            img_data = request.POST.get('img_data')
            return render(request, 'home.html', {'form': form, 'predictions': predictions, 'img_data': img_data})
# kazu henko E
        else:
            form = ImageUploadForm()
            return render(request, 'home.html', {'form': form})