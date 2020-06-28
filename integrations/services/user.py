from integrations.models import User
import logging

class CreateUserService:

    def __init__(self, payload):
        self.payload = payload

    def create_user(self):
        try:
            name = self.payload["name"]
            image = self.payload["image"]
            age = self.payload["age"]
            gender = self.payload["gender"]
            mobile = self.payload["mobile"]
            email = self.payload["email"]
            city = self.payload["city"]
            address = self.payload["address"]
            chit = User(
                name=name,
                image=image,
                age=age,
                gender=gender,
                mobile=mobile,
                email=email,
                city=city,
                address=address
            )
            chit.save()
            self.chit_details["createdAt"] = chit.createdAt
            self.chit_details["updatedAt"] = chit.updatedAt
            return self.chit_details
        except Exception as error:
            logging.error("Error occured while creating User. {}".format(error))
            return error


class AddUserToChitService:

    def __init__(self, payload):
        self.payload = payload

    def add_user_to_chit(self):
        try:
            chit_id = self.payload["chit_id"]
            user_id = self.payload["user_id"]
            total_installments = 0
            paid_installments = 0
            chit_withdrawn = self.payload["chit_withdrawn"]
            chit = User(
                chit_id=chit_id,
                user_id=user_id,
                total_installments=total_installments,
                paid_installments=paid_installments,
                chit_withdrawn=chit_withdrawn
            )
            chit.save()
            self.payload["createdAt"] = chit.createdAt
            self.payload["updatedAt"] = chit.updatedAt
            return self.payload
        except Exception as error:
            logging.error("Error occured while Adding chit to the user. {}".format(error))
            return error