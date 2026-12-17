from django.http import HttpResponse


# Create your views here.
def acerca(request):
    return HttpResponse(
        "<h1> Acerca </h1> <h3>Bienvenido a nuestra Biblioteca: un espacio cultural y educativo dedicado a fomentar la lectura, con un catálogo seleccionado de literatura clásica y contemporánea en español.</h3>"
    )


def horario(request):
    return HttpResponse(
        "<h1> Horarios </h1> <h3>Horario de apertura: de lunes a viernes, de 09:00 a 14:00 y de 16:30 a 20:00. Sábados y domingos: cerrado.</h3>"
    )
