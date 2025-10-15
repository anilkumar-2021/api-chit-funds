import json

class SATResults:
    def __init__(self):
        self.data = {}
        self.file_name = 'sat_results.json'
        self.load_data()
    
    def save_data(self):
        with open(self.file_name, 'w') as file:
            json.dump(self.data, file, indent=4)
    
    def load_data(self):
        try:
            with open(self.file_name, 'r') as file:
                self.data = json.load(file)
        except FileNotFoundError:
            self.data = {}
    
    def insert_data(self):
        name = input("Enter Name: ")
        if name in self.data:
            print("Record with this name already exists.")
            return
        
        address = input("Enter Address: ")
        city = input("Enter City: ")
        country = input("Enter Country: ")
        pincode = input("Enter Pincode: ")
        sat_score = float(input("Enter SAT score: "))
        passed = "Pass" if sat_score > 30 else "Fail"
        
        self.data[name] = {
            'Address': address,
            'City': city,
            'Country': country,
            'Pincode': pincode,
            'SAT Score': sat_score,
            'Passed': passed
        }
        
        self.save_data()
        print("Data inserted successfully.")
    
    def view_all_data(self):
        print(json.dumps(self.data, indent=4))
    
    def get_rank(self):
        name = input("Enter Name to get rank: ")
        if name not in self.data:
            print("Record not found.")
            return
        
        sorted_data = sorted(self.data.items(), key=lambda item: item[1]['SAT Score'], reverse=True)
        for rank, (candidate_name, details) in enumerate(sorted_data, start=1):
            if candidate_name == name:
                print(f"{name} is ranked {rank}.")
                return
        
        print("Rank not found.")
    
    def update_score(self):
        name = input("Enter Name to update score: ")
        if name not in self.data:
            print("Record not found.")
            return
        
        new_score = float(input("Enter new SAT score: "))
        self.data[name]['SAT Score'] = new_score
        self.data[name]['Passed'] = "Pass" if new_score > 30 else "Fail"
        
        self.save_data()
        print("Score updated successfully.")
    
    def delete_record(self):
        name = input("Enter Name to delete record: ")
        if name not in self.data:
            print("Record not found.")
            return
        
        del self.data[name]
        self.save_data()
        print("Record deleted successfully.")
    
    def calculate_average_score(self):
        if not self.data:
            print("No data available to calculate average.")
            return
        
        total_score = sum(details['SAT Score'] for details in self.data.values())
        average_score = total_score / len(self.data)
        print(f"Average SAT score is: {average_score:.2f}")
    
    def filter_by_status(self):
        status = input("Enter Pass/Fail to filter by status: ").capitalize()
        if status not in ["Pass", "Fail"]:
            print("Invalid status.")
            return
        
        filtered_data = {name: details for name, details in self.data.items() if details['Passed'] == status}
        print(json.dumps(filtered_data, indent=4))

def main():
    sat_results = SATResults()
    
    while True:
        print("\nMenu:")
        print("1. Insert data")
        print("2. View all data")
        print("3. Get rank")
        print("4. Update score")
        print("5. Delete one record")
        print("6. Calculate Average SAT Score")
        print("7. Filter records by Pass/Fail Status")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            sat_results.insert_data()
        elif choice == '2':
            sat_results.view_all_data()
        elif choice == '3':
            sat_results.get_rank()
        elif choice == '4':
            sat_results.update_score()
        elif choice == '5':
            sat_results.delete_record()
        elif choice == '6':
            sat_results.calculate_average_score()
        elif choice == '7':
            sat_results.filter_by_status()
        elif choice == '8':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()
