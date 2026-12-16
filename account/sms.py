from kavenegar import KavenegarAPI, APIException, HTTPException
from django.conf import settings


def send_sms(phone, sms_code):
    try:
        api = KavenegarAPI('394D7A7A42434B363765485A34665857616B3970594536344672794F775972636F7235703457734776364D3D')

        params = {
            'sender': '9981600274',
            'receptor': phone,
            'message': f'کد تایید شما: {sms_code}'
        }

        response = api.sms_send(params)
        return response

    except APIException as e:
        print(e)

    except HTTPException as e:
        print(e)

    return None