from django.http import JsonResponse
from config.paths import *
from services.handlers.data_handler import process_inputs
def test(request):
    return JsonResponse({
        "project_root": str(PROJECT_ROOT),
        "data_dir": str(DATA_DIR),
        "ghi_dir": str(GHI_DIR),
        "ws80_dir": str(WS80_DIR),
    })
def query(request):

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    # Validación
    if lat is None or lon is None:
        return JsonResponse({
            "error": "Debe enviar lat y lon",
            "ejemplo": "/solar/query/?lat=-16.5&lon=-68.15"
        }, status=400)

    try:
        lat = float(lat)
        lon = float(lon)

        result, df = process_inputs(
            lat,
            lon,
            "Irradiación Solar",
            "manual"
        )

        ghi = df.iloc[0, 0:12].tolist()
        dni = df.iloc[0, 12:24].tolist()
        dif = df.iloc[0, 24:36].tolist()
        tmp = df.iloc[0, 36:48].tolist()

        return JsonResponse({
            "lat": lat,
            "lon": lon,

            "ghi": ghi,
            "dni": dni,
            "dif": dif,
            "tmp": tmp,

            "ghi_avg": round(sum(ghi) / len(ghi), 2),
            "dni_avg": round(sum(dni) / len(dni), 2),
            "tmp_avg": round(sum(tmp) / len(tmp), 2),
        })

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)