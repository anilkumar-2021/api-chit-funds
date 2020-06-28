from django.http import JsonResponse, HttpResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from integrations.services.chit import (CreateChitService, GetChits, UpdateChit, DeleteChit)

import json
import logging
from datetime import datetime


@method_decorator(csrf_exempt, name="dispatch")
class CreateChit(View):
    """
        Creating a chit. By all the Required fields.
    """

    @staticmethod
    def post(request):
        try:
            logging.info("Request body {}".format(request.body))
            body = json.loads(request.body)
            chit = CreateChitService(body).create_chit()
            logging.info("Chit Created Successfully {}".format(chit))
            return JsonResponse(
                {
                    "status": True,
                    "message": "Chit Created Successfully",
                    "chit_details": chit
                },
                safe=False,
                status=200
            )
        except Exception as error:
            logging.error("Error while adding new Chit to the database : {}".format(error))
            return JsonResponse(
                {
                    "status": False,
                    "message": "Error while creating the data."
                },
                safe=False,
                status=401
            )


@method_decorator(csrf_exempt, name="dispatch")
class GetChitFunds(View):

    def __init__(self):
        pass

    @staticmethod
    def post(request):
        try:
            if request.body:
                body = json.loads(request.body)
            else:
                body = request.body
            chits = GetChits(body).all_chits()
            return JsonResponse(
                {
                    "status": True,
                    "message": "Chits Fetched Successfully",
                    "count": len(chits),
                    "data": chits
                },
                safe=False,
                status=200
            )
        except Exception as error:
            logging.error("Error while Fetching chits from the database : {}".format(error))
            return JsonResponse(
                {
                    "status": False,
                    "message": "Error while fetching chits data."
                },
                safe=False,
                status=401
            )


@method_decorator(csrf_exempt, name="dispatch")
class UpdateChitFund(View):

    @staticmethod
    def post(request):
        try:
            if request.body:
                body = json.loads(request.body)
            else:
                body = request.body
            chit = UpdateChit(body).update_chit()
            print("Chit Updated Successfully {}".format(chit))
            return JsonResponse(
                {
                    "status": True,
                    "message": "Chit Updated Successfully"
                },
                safe=False,
                status=200
            )
        except Exception as error:
            logging.error("Error while Updating chit in the database : {}".format(error))
            return JsonResponse(
                {
                    "status": False,
                    "message": "Error Updating the Chit"
                },
                safe=False,
                status=401
            )


@method_decorator(csrf_exempt, name="dispatch")
class DeleteChitFund(View):

    @staticmethod
    def post(request):
        try:
            if request.body:
                body = json.loads(request.body)
            else:
                body = request.body
            chit_id = DeleteChit(body).delete_chit()
            print("Chit Deleted Successfully {}".format(chit_id))
            return JsonResponse(
                {
                    "status": True,
                    "message": "Chit Deleted Successfully"
                },
                safe=False,
                status=200
            )
        except Exception as error:
            logging.error("Error while Updating chit in the database : {}".format(error))
            return JsonResponse(
                {
                    "status": False,
                    "message": "Error Updating the Chit"
                },
                safe=False,
                status=401
            )
