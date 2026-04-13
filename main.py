import json
import os
from datetime import datetime

class Staff:
    def __init__(self,name,role,department):
        self.name = name
        self.role = role
        self.department = department
        self.date_added = datetime.now().strftime('%d/%m/%Y %H:%M:%S')


    def to_dict(self):   #converts object to dictionary so we can save it to JSON
            return {
                'name':self.name,
                'role':self.role,
                'department':self.department,
                'date_added':self.date_added
            }
    
FILENAME = 'staff.json'  # one place to control the filename

def load_staff():  #load existing records or returns an empty list
    if os.path.exists(FILENAME):  #checks if the file exists
        with open(FILENAME, 'r') as file:
            return json.load(file)
    return []
    
def save_staff(staff_list):  # saves all records to JSON
    with open(FILENAME, 'w') as file:
        json.dump(staff_list, file, indent=4)
    print('Staff Records Saved')

def add_staff():
    print('\n ---ADD NEW STAFF MEMBER ---')
    name=input('Enter name: ').strip().title()
    role=input('Enter role: ').strip().title()
    department=input('Enter department: ').strip().title()

    staff = Staff(name,role,department)
    staff_list = load_staff()
    staff_list.append(staff.to_dict())
    save_staff(staff_list)

    print(f'\n {name} has been added successfully!')


def view_staff():
    print('\n ---ALL STAFF MEMBERS---')
    staff_list = load_staff()
    if not staff_list:
        print('Not a staff!!')
        return
    
    for i, staff in enumerate(staff_list, 1):
        print(f'\n {i}. {staff['name']}')
        print(f'    Role: {staff['role']}')
        print(f'\n  Department: {staff['department']}')
        print(f'    Date_added: {staff['date_added']}')

def search_staff():
    print('\n ========SEARCH STAFF======')
    query = input('Enter name to search: ').strip().title()
    staff_list = load_staff()
    found = False

    for staff in staff_list:
        if query in staff['name']:
            print(f'\nName: {staff['name']}')
            print(f'\nRole: {staff['role']}')
            print(f'\nDepartment: {staff['department']}')
            print(f'\nDate Added: {staff['date_added']}')
            found = True
    if not found:
        print(f"No staff member found with name '{query}'")

def delete_staff():
    print(f'\n ===Delete staff member===')
    query = input('Enter name to delete: ').strip().title()
    staff_list = load_staff()
    new_list = [s for s in staff_list if query not in s['name']]

    if len(new_list) == len(staff_list):
        print(f"No staff member found with name '{query}'")
    else:
        save_staff(new_list)
        print(f'{query} has been deleted! ')

def main():
    print('=' * 45)
    print( 'NAIROBI COUNTY STAFF MANAGEMENT SYSTEM')
    print('=' * 45)

    while True:
        print('\n1. Add Staff')
        print('2. View All Staff')
        print('3. Search Staff')
        print('4. Delete Staff')
        print('6. Exit')

        choice = input('\nEnter choice (1-5): ').strip()

        if choice == '1':
            add_staff()
        elif choice == '2':
            view_staff()
        elif choice == '3':
            search_staff()
        elif choice == '4':
            delete_staff()
        elif choice == '5':
            print('Kwaheri')
            break
        else:
            print('Invalid Choice! Try Again')

main()





    