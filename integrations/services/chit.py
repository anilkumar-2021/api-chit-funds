import logging
from integrations.models import ChitFund


class CreateChitService:

    def __init__(self, chit_details):
        self.chit_details = chit_details

    def create_chit(self):
        try:
            name = self.chit_details["name"]
            start_date = self.chit_details["start_date"]
            end_date = self.chit_details["end_date"]
            amount = self.chit_details["amount"]
            no_of_installments = self.chit_details["noOfInstallments"]
            chit = ChitFund(
                name=name,
                start_date=start_date,
                end_date=end_date,
                amount=amount,
                noOfInstallments=no_of_installments,
                completed_installments=0
            )
            chit.save()
            self.chit_details["createdAt"] = chit.createdAt
            self.chit_details["updatedAt"] = chit.updatedAt
            return self.chit_details
        except Exception as error:
            logging.error("Error occured while creating Chit. {}".format(error))
            return error


class GetChits:

    def __init__(self, paylaod):
        self.payload = paylaod

    def all_chits(self):
        try:
            all_chits = ChitFund.objects.all()
            all_chits = list(all_chits.values())
            return all_chits
        except Exception as error:
            logging.error("Error occured while fetching Chits. {}".format(error))
            return error


class UpdateChit:

    def __init__(self, paylaod):
        self.payload = paylaod

    def update_chit(self):
        try:
            chit = ChitFund.objects\
                .filter(id=self.payload["id"])\
                .update(
                    name=self.payload["name"],
                    start_date=self.payload["start_date"],
                    end_date=self.payload["end_date"],
                    amount=self.payload["amount"],
                    noOfInstallments=self.payload["noOfInstallments"],
                    completed_installments=self.payload["completed_installments"]
                )
            return chit
        except Exception as error:
            logging.error("Error occured while Updating Chit. {}".format(error))
            return error


class DeleteChit:

    def __init__(self, payload):
        self.payload = payload

    def delete_chit(self):
        try:
            chit = ChitFund.objects\
                .filter(id=self.payload["id"])\
                .delete()
            return chit
        except Exception as error:
            logging.error("Error occured while Deleting Chit. {}".format(error))
            return error
