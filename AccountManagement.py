import pandas as pd
import os

#the file path
file_path = "accounts.csv"

#checks whether a file path exists or not
if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=["Username", "Password", "Role"])
    
# where admin temporarily holds the accounts created
accounts = {}
proceed = True    

while proceed is True:
    # shows at the beginning of the program
    admin = input("Username: ")
    admin_password = input("Password: ")
         
    if admin in df["Username"].values:
        if admin_password in df["Password"].values:
            role = df.loc[df["Username"] == admin, "Role"].values[0]
            if len(role) > 0: 
                if role != "Admin":
                    print("\n\n+================================================+")
                    print("Only Admins are allowed to operate the system")
                elif len(role) == 0:
                    print("\n\n+================================================+")
                    print("System Message: The account is not a registered administrator!")
                else:
                    print(f"Welcome, {admin}! \n\n\n")
                    print("+================================================+")
                    break
        else:
            print("\n\n+================================================+")
            print("System Message: Username or password might be incorrect!")
    else:
        print("\n\n+================================================+")
        print(f"No username such as {admin} exists!")
        continue

# continues the program if true
while proceed is True:
    print("\t \n"
        "[1] Create accounts \n"
        "[2] View accounts \n"
        "[3] Edit accounts \n"
        "[4] Delete accounts \n"
        "[0] Exit\n"      
    )
    try:
        choice = int(input("Enter action: "))
        match choice:
            #creates an account
            case 1:
                print("+================================================+")
                username = input("Enter username: ")
                if username in df["Username"].values:
                    print("System Message: Username already exists")
                    continue
                else:
                    password = input("Enter password: ")
                    if len(password) < 4:
                        print("System Message: Password too short! It must be at least 4 characters long")
                        continue
                    else:
                        role = input("Enter user status: ")
                        if role not in ["Admin", "User"]:
                            print("Only two statuses are allowed: Admin/ User")
                        else:
                            #Panda codes of creating a new user
                            accounts = {"Username": username , "Password": password, "Role": role }
                            df.loc[len(df)] = accounts                        
                            df.to_csv(file_path, index = False)
        
            #views all available accounts
            case 2:
                print("+================================================+")
                if len(df) == 0:
                    print("System Message: No accounts exist!")
                else:
                    for index, row in df.iterrows():
                        print(f"{row["Username"]} | {row["Password"]} | {row["Role"]}")
                            
            
            #edits account             
            case 3: 
                print("+================================================+")
                if len(df) == 0:
                    print("System Message: No accounts exist!")
                else:
                    for index, row in df.iterrows():
                        print(f"{row['Username']} | {row['Password']}")
                    username = input("Choose an account to modify: ")
                    if not username in df["Username"].values:
                        print(f"System Message: An account with the username {choice} doesn't exist in the system!")
                    else:
                        print("What to modify:\n"
                              "[1] Username\n"
                              "[2] Password\n"
                              )
                        try:
                            choice = int(input("Enter action: "))
                            match choice:
                                case 1:
                                    #code for replacing the username
                                    old_username = username
                                    new_username = input("Enter new username: ")
                                    df["Username"] = df["Username"].replace(old_username, new_username)
                                    print(f"System Message: {username} was successfully edited!")
                                    
                                case 2:
                                    new_password = input("Enter new password: ")
                                    if len(new_password) < 4:
                                        print("System Message: New password too short! It must be at least 4 characters long!")
                                    else:
                                    #Pandas code for editing an existing account   
                                        #code for accessing a specific password given a location in the df         
                                        current_password = df.loc[df["Username"] == choice, "Password"].values[0]
                                        print(f"old password is: {current_password}")
                                        
                                        #code for replacing the password
                                        df["Password"] = df["Password"].replace(current_password, new_password)  
                                        print(f"System Message: {choice} was successfully edited!")
                        except ValueError:
                            print("System Message: Your input isn't a number!")   

            #deletes an account               
            case 4: 
                print("+================================================+")
                if df.empty:
                    print("System Message: No accounts exist!")
                else:
                    for index, row in df.iterrows():
                        print(f"{row["Username"]} | {row["Password"]}") 
                    choice = input("System Message: Account to delete: ")
                    if choice in df["Username"].values:
                        row_to_del = df.loc[df["Username"] == choice].index
                        df = df.drop(row_to_del)
                        df.to_csv(file_path, index = False)
                        print(f"System Message: {choice} was successfully deleted!")
                    else:
                        print(f"System Message: account with the username: {choice} does not exist!")
                        
            #exits the system
            case 0:
                print("+================================================+")
                proceed = False
                print("Bye!")
                         
    except ValueError:
        print("System Message: Your input isn't a number!")                
    

