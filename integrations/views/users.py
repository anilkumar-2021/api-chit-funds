from django.http import JsonResponse, HttpResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from integrations.services.user import CreateUserService

import json
import logging
from datetime import datetime


@method_decorator(csrf_exempt, name="dispatch")
class CreateUser(View):
    """
        Creating a User. By all the Required fields.
    """

    @staticmethod
    def post(self, request):
        try:
            body = json.loads(request.body)
            user = CreateUserService(body).create_user()
            return JsonResponse(
                {
                    "status": True,
                    "message": "User Created Successfully",
                    "data": user
                },
                safe=True,
                status=200
            )
        except Exception as error:
            logging.error("Error while Fetching chits from the database : {}".format(error))
            return JsonResponse(
                {
                    "status": False,
                    "message": error
                },
                safe=False,
                status=401
            )
