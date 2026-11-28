def createAccount(accNo,AccHolderName,accType="Savings",balance=25000):
    print("Account Details")
    print("---------------")
    print("Account Number:",accNo)
    print("Account Holder Name:",AccHolderName)
    print("Account Type:",accType)
    print("Account Balance:",balance)

createAccount("ACC001","John")
createAccount("AC002","Emma","Current")
createAccount("AC003","David",balance=5000)