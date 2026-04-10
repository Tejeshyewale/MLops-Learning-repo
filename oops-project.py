class chatbook:
    def __init__(self):
        self.username =" "
        self.password =" "
        self.loggedin =False
        self.menu()




    def menu(self):
        user_input =input(""" Welcome to Chatbook!! How Would You Like To Proceed?
                          1. Press 1 To Sign Up
                          2. Press 2 To Log In
                          3. Press 3 To Write an Post
                          4. Press 4 To Message a Friend
                          5. Press 5 To Log Out
                          """)  

        if user_input == "1":
            self.sign_up()
        elif user_input == "2":
            self.log_in()    
        elif user_input == "3": 
            pass    
        elif user_input == "4":
            pass    
        else:
            exit()
    
    def sign_up(self):
        email = input("Enter Your email: ")
        pwd = input("Enter Your Password: ")
        self.username = email
        self.password = pwd
        print("Sign Up Successful!!")
        print("\n")
        self.menu()


    def log_in(self):
        email = input("Enter Your email: ")
        pwd = input("Enter Your Password: ")
        if email == self.username and pwd == self.password:
            self.loggedin = True
            print("Log In Successful!!")
            print("\n")
            self.menu()
        else:
            print("Invalid email or password!!")
            self.menu()

obj = chatbook()  
