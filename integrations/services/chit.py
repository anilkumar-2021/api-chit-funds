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
                noOfInstallments=no_of_installments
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
        all_chits = ChitFund.objects.all()
        all_chits = list(all_chits.values())
        return all_chits


