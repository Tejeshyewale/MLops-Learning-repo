class chatbook:
    def __init__(self):
        self.name ="default-user"
        self.id = chatbook.__user_id
        chatbook.__user_id +=1
        self.username =" "
        self.password =" "
        self.loggedin =False

    def get_name(self):
        return self.name
    
    def set_name(self,value):
        self.name = value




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
            self.my_post() 
        elif user_input == "4":
            self.sendmsg()  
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

    def my_post(self):
        if self.loggedin:
            post = input("Write Your Post: ")
            print("Your Post Has Been Published!!")
            print("\n")
            self.menu()
        else:
            print("You Need To Log In To Write A Post!!")
            self.menu()
  

    def sendmsg(self):
        if self.loggedin:
            friend = input("Enter Your Friend's Name: ")
            msg = input("Enter Your Message: ")
            print(f"Your Message Has Been Sent To {friend}!!")
            print("\n")
            self.menu()
        else:
            print("You Need To Log In To Send A Message!!")
            self.menu()

    def log_out(self):
        if self.loggedin:
            self.loggedin = False
            print("You Have Been Logged Out!!")
            print("\n")
            self.menu()
        else:
            print("You Are Not Logged In!!")
            self.menu()
obj = chatbook()  
