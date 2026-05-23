from django.shortcuts import render
from django.http import HttpResponse
from PIL import Image
import io
# Create your views here.
def tela (request):
    if request.method == 'POST':
        imagem = request.FILES['imagem']

        if not imagem.content_type.startswith('image'):
            return HttpResponse("apenas imagem")

        img = Image.open(imagem)

        
        if img.mode == 'RGBA':
            img = img.convert('RGB')


        pdf_bytes = io.BytesIO()

        img.save(pdf_bytes, format='PDF')

        pdf_bytes.seek(0)

        response = HttpResponse(pdf_bytes, content_type='application/pdf' )
        response['Content-Disposition'] = 'attachment; filename="solo.pdf"'

        return response


    return render(request, 'tela.html')





