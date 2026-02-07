import datetime
class std_login:
    def __init__(self, name, std_id):
        self.name = name
        self.std_id = std_id

    def login(self):
        n = input('Enter Your Name: ')
        if n == self.name:
            stud = input('Enter Student ID: ')
            if stud == self.std_id:
                print('Login Successful!')
                return True
            else:
                print('Invalid Student ID!')
                return False
        else:
            print('Student Not Found!')
            return False


class facilities(std_login):
    def options(self):
        if self.login():
            print(f'Welcome {self.name}')
            print('What do you want to do?')
            print('1. Courses')
            print('2. Library Membership')
            print('3. Fee Payment')

            option = int(input('Enter option (1/2/3): '))

            if option == 1:
                self.courses()
                
            elif option == 2:
                self.library()
                
            elif option == 3:
                print('Redirecting to Fee Payment...')
                self.payment()
                
                
            else:
                print('Invalid option!')

    def courses(self):
        print('Available Courses:')
        print('1. Data Analytics')
        print('2. Web Development')
        print('3. AI & ML')

        crs = int(input('Select an option (1/2/3): '))

        if crs == 1:
            print(f'Great choice {self.name}!')
            print('Syllabus: SQL, Python, Power BI, Excel')
            print(f'{self.name}, we can see you as a Data Analyst!')
            
        elif crs == 2:
            print(f'Great choice {self.name}!')
            print('Syllabus: HTML, CSS, JavaScript, Java, JDBC')
            print(f'{self.name}, we can see you as a  Java Developer!')
            
        elif crs == 3:
            print(f'Great choice {self.name}!')
            print('Syllabus: Python, AI Basics, Machine Learning, Deep Learning')
            print(f'{self.name}, we can see you as an Expert in AI!')
            
        else:
            print('Invalid course option!')
            
        ans=input('Anything else You want to do? (Yes/NO): ')
        if ans== 'yes':
            print('What else you wan to do?')
            print('1. Courses')
            print('2. Library Membership')
            print('3. Fee Payment')

            option = int(input('Enter option (1/2/3): '))

            if option == 1:
                self.courses()
                
            elif option == 2:
                self.library()
                
            elif option == 3:
                print('Redirecting to Fee Payment...')
                self.payment()
                
                
            else:
                print('Invalid option!')

        else:
            print('Thank You for visiting Us!')
            

    def library(self):
        print('Activating Membership...')
        nm=input('Enter Your Name: ')
        duration=input('Enter Duration: ')
        print(f'Congratulations {nm} Your {duration} Membership is Activated from {datetime.date.today()}!')

        ans=input('Anything else You want to do? (Yes/NO): ')
        if ans== 'yes':
            print('What else you wan to do?')
            print('1. Courses')
            print('2. Library Membership')
            print('3. Fee Payment')

            option = int(input('Enter option (1/2/3): '))

            if option == 1:
                self.courses()
                
            elif option == 2:
                self.library()
                
            elif option == 3:
                print('Redirecting to Fee Payment...')
                self.payment()
                
                
            else:
                print('Invalid option!')

        else:
            print('Thank You for visiting Us!')
            


    def payment(self):
        print('Available Payment Modes')
        print('1.Cash')
        print('2.Credit Card')
        print('3.UPI')
        mode=input('Select Payment Mode: ')
        amnt=input('Enter Amount: ')
        print(f'{self.name} has paid {amnt} via {mode} on {datetime.date.today()}')


        ans=input('Anything else You want to do? (Yes/NO): ')
        if ans== 'yes':
            print('What else you wan to do?')
            print('1. Courses')
            print('2. Library Membership')
            print('3. Fee Payment')

            option = int(input('Enter option (1/2/3): '))

            if option == 1:
                self.courses()                
            elif option == 2:
                self.library()                
            elif option == 3:
                print('Redirecting to Fee Payment...')
                self.payment()                                
            else:
                print('Invalid option!')

        else:
            print('Thank You for visiting Us!')
            

f = facilities('Azka', '01')
f1=facilities('Riya', '02')
f2=facilities('Jhon','03')
f.options()
##f1.options()
##f2.options()
