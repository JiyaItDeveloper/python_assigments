class Bank:
    bankname ="Habib bank"

    @classmethod
    def change_bank_name(cls,name):
        cls.bankname = name

if __name__ == "__main__":
    user1 =Bank()
    user2 =Bank()

    print('Before changing bank name:')
    print(f'User1 bank name: {user1.bankname}')
    print(f'User2 bank name: {user2.bankname}')

    Bank.change_bank_name('Bank Alfalah')
    print('\nAfter changing bank name:')
    print(f'User1 bank name: {user1.bankname}')
    print(f'User2 bank name: {user2.bankname}')

    