from integrations.models import User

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
            logging.error("Error occured while creating Chit. {}".format(error))
            return error
