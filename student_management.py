import os
def load_data():
  if os.path.exists('data.txt'):
    with open('data.txt', 'r') as file:
      return [eval(line) for line in file if line.strip()]
  return []

def save_data(data):
  with open('data.txt', 'w') as file:
    for item in data:
      file.write(f"{str(item)}\n")

def add_data(data):
  rollno=int(input("Enter the rollno: "))
  for i in data:
    if i['rollno'] == rollno:
        print("Roll number already exists!")
        return
  name=input("Enter the name: ")
  age=int(input("Enter the age: "))
  dept=input("Enter the department: ")
  record={'rollno':rollno,'name':name,'age':age,'dept':dept}
  data.append(record)
  save_data(data)

def view_data(data):
  print("\n--- Student Record ---")
  if not data:
    print("No data found.")
    return
  for r in data:
    print(f"Name: {r['name']}, Roll No: {r['rollno']}, Age: {r['age']}, Department: {r['dept']}")

def search_data(data):
  roll=int(input("Enter the rollno to search: "))
  for i in data:
    if i["rollno"]==roll:
      print(f"Name: {i['name']}, Roll No: {i['rollno']}, Age: {i['age']}, Department: {i['dept']}")
      break
  else:
    print(f"No data found for rollno: {roll}")

def update_data(data):
  roll=int(input("Enter the rollno to update: "))
  for i in data:
    if i["rollno"]==roll:
      print("Enter the updated details:")
      name=input("Enter the name: ")
      age=int(input("Enter the age: "))
      dept=input("Enter the department: ")
      i["name"]=name
      i["age"]=age
      i["dept"]=dept
      save_data(data)
      print(f"Data updated for rollno: {roll}")
      break
  else:
    print(f"No data found for rollno: {roll}")

def delete_data(data):
  roll=int(input("Enter the rollno to delete: "))
  for i in data:
    if i["rollno"]==roll:
      data.remove(i)
      save_data(data)
      print(f"Data deleted for rollno: {roll}")
      break
  else:
    print(f"No data found for rollno: {roll}")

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

if __name__=='__main__':
  main()