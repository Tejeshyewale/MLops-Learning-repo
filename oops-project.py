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
            pass
        elif user_input == "2":
            pass       
        elif user_input == "3": 
            pass    
        elif user_input == "4":
            pass    
        else:
            exit()


obj = chatbook()  
