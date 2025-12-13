import os
import ast
#load data from txt file
def load_data():
  if os.path.exists('data.txt'):
    with open('data.txt', 'r') as file:
      return [ast.literal_eval(line) for line in file if line.strip()]
  return []

#save the data in the file
def save_data(data):
  with open('data.txt', 'w') as file:
    for item in data:
      file.write(f"{str(item)}\n")
#Function for add students
def add_data(data):
  rollno=int(input("Enter the rollno: "))
  for i in data:
    if i['rollno'] == rollno:
        print("Roll number already exists!")
        return
  name=input("Enter the name: ").strip()
  if name=="":
    print("Name cannot be empty")
    return
  age=int(input("Enter the age: "))
  if age<=0:
    print("Invalid age")
    return
  dept=input("Enter the department: ").strip()
  record={'rollno':rollno,'name':name,'age':age,'dept':dept}
  data.append(record)
  save_data(data)

#Function for viwe list of students
def view_data(data):
  print("\n--- Student Record ---")
  if not data:
    print("No data found.")
    return
  for r in data:
    print(f"Name: {r['name']}, Roll No: {r['rollno']}, Age: {r['age']}, Department: {r['dept']}")

#Function for search data from the file
def search_data(data):
  search=input("Enter the rollno, name, or department to search: ")
  found=False
  for i in data:
    if str(i["rollno"])==search or i["name"].lower()==search.lower() or i["dept"].lower()==search.lower():
      print(f"Name: {i['name']}, Roll No: {i['rollno']}, Age: {i['age']}, Department: {i['dept']}")
      found=True
      if str(i["rollno"])==search or i["name"]==search:
        break
  if not found:
    print(f"No data found for: {search}")

#Function for update the detials of students
def update_data(data):
  roll=int(input("Enter the rollno to update: "))
  for i in data:
    if i["rollno"]==roll:
      print("Enter the updated details:")
      name=input("Enter the name: ").strip()
      if name=="":
        print("Name cannot be empty")
        return
      age=int(input("Enter the age: "))
      if age<=0:
        print("Invalid age")
        return
      dept=input("Enter the department: ").strip()
      i["name"]=name
      i["age"]=age
      i["dept"]=dept
      save_data(data)
      print(f"Data updated for rollno: {roll}")
      break
  else:
    print(f"No data found for rollno: {roll}")

#Function for delete data from file
def delete_data(data):
  roll=int(input("Enter the rollno to delete: "))
  for i in data:
    if i["rollno"]==roll:
      con=input("Are you sure?(y/n:)")
      if con=="y":
        data.remove(i)
        save_data(data)
        print(f"Data deleted for rollno: {roll}")
        break
    else:
      print("Delete Cancelled")
  print(f"No data found for rollno: {roll}")

#Main function
def main():
  data=load_data()
  while True:
    print("\n--- Student Management System ---")
    print("1. Add Data\n2. View Data\n3. Search Data\n4. Update Data\n5. Delete Data\n6. Exit")
    choice=input("Enter your choice: ")
    if choice=='1':
      add_data(data)
    elif choice=='2':
      view_data(data)
    elif choice=='3':
      search_data(data)
    elif choice=='4':
      update_data(data)
    elif choice=='5':
      delete_data(data)
    elif choice=='6':
      print("Exiting the program.")
      break
    else:
      print("Invalid choice. Please try again.")

#Call the main function
if __name__=='__main__':
  main()
