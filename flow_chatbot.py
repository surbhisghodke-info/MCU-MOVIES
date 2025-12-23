
import pandas as pd

def flow_chatbot():
    print('Welcome to MCU Movie Flow Chatbot!')
    name = input('What is your name? ')
    genre = input('Favorite MCU genre (Action/Comedy/Sci-Fi)? ')
    year = input('Preferred release year after? ')
    df = pd.read_csv('mcu_movies_expanded.csv')
    # Flow: filter by year
    try:
        year = int(year)
        filtered = df[df['year'] >= year]
    except:
        filtered = df
    movies = ', '.join(filtered['title'].tolist())
    print(f'Hey {name}, based on your preferences movies are: {movies}')
    return filtered
if __name__ == '__main__':
    flow_chatbot()
