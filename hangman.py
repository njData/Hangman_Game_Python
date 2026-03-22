import random

words = [
    'input', 'logic', 'array', 'bytes', 'cache', 'mouse', 'stack', 'error', 'debug',
    'script', 'object', 'method', 'cookie', 'kernel', 'buffer', 'branch', 'module', 'window', 'backup',
    'network', 'storage', 'monitor', 'compile', 'digital', 'version', 'decoder', 'command', 'console', 'desktop',
    'syntax', 'binary', 'button', 'client', 'driver', 'editor', 'filter', 'format', 'google', 'handle',
    'hosted', 'laptop', 'layout', 'memory', 'mobile', 'output', 'python', 'router', 'server', 'widget'
]

hangman_stages = [r"""
   +---+
   O   |
  /|\  |
  / \  |
      ===""", r'''
   +---+
   O   |
  /|\  |
  /    |
      ===''', r'''
   +---+
   O   |
  /|\  |
       |
      ===''', '''
   +---+
   O   |
  /|   |
       |
      ===''', '''
   +---+
   O   |
   |   |
       |
      ===''', '''
   +---+
   O   |
       |
       |
      ===''', '''
   +---+
       |
       |
       |
      ===''',]

chosen_word = random.choice(words)

word_display = ['_' for i in chosen_word]

attempts = 6

print("Welcome to Hangman!")

def display_state():
    print(f"\nAttempts: {attempts}")
    print(hangman_stages[attempts])
    print('   '.join(word_display))


while attempts > 0 and '_' in word_display:
    display_state()
    guess = input("\nGuess a letter: ").lower()

    if guess in chosen_word:
        for index, letter in enumerate(chosen_word):
            if guess == letter:
                if word_display[index] == '_':
                    word_display[index] = guess

    else:
        print("Incorrect letter. Try again.")
        attempts -= 1

if '_' not in word_display:
    display_state()
    print(f"\nCongratulations. You won!\nThe word was {chosen_word}")

if attempts == 0:
    display_state()
    print(f"\nSorry. You lost. The word was: {chosen_word}")
