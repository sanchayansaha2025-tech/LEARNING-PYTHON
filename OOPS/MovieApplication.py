class Movie:
    '''Movie class for python demo purpose'''
    def __init__ (self,name,hero,heroine):
        self.name=name
        self.hero=hero
        self.heroine=heroine

    def display(self):
        print(f'Movie name: {self.name}')
        print(f'Hero name : {self.hero}')
        print(f'Heroine name:{self.heroine}')

    list_of_movies=[]
    while True:
        name=input('Enter Movie Name: ')
        hero=input('Enter hero name:')
        heroine= input('Enter heroine name:')

        m= Movie(name,hero,heroine)
        list_of_movies.append(m)
        print(f'Movie added to the list successfully')
        option=input('Do you want to add one more movie[Yes/no]')
        if option.lower() =='no':
            break
    print('All Movie Information')
    print('#'*40)
    for movie in list_of_movies:
        movie.display()
        print()
