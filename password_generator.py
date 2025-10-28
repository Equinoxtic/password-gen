import random
import os
import subprocess

MAX_LENGTH = 512

SAVED_PASSWORDS_DIR = "saved_passwords"

def init():

    subprocess.run(['mkdir', SAVED_PASSWORDS_DIR], shell=True, capture_output=True)
    
    #os.system(f'mkdir {SAVED_PASSWORDS_DIR}')

def printBanner():
    
    text = [
        '',
        '==== VERTIC\'S PASSWORD GENERATOR ====',
        '',
        ' * Generate passwords that are strong, built-in with the ability to input the length and how obfuscated it is =)',
        f' * Maximum length only goes up to {MAX_LENGTH}',
        ' * Level 1 Obfuscation only generates letters',
        ' * Level 2 Obfuscation adds numbers',
        ' * Level 3 Obfuscation adds both numbers and symbols [RECOMMENDED]'
    ]
    
    for i, v in enumerate(text):
        print(f'{v}')

def writeFile(filename: str, content: str):
    
    formatted_filename: str = f'{filename}.txt'
    path: str = f'{SAVED_PASSWORDS_DIR}/{formatted_filename}'
    
    with open(path, 'w') as file:
        file.write(content)
    
    print(f'\n[!]: Saved & wrote Password @ {formatted_filename}'
          + '\n[!]: Save this to somewhere else, thank you! =)')

def savePassword(password: str, tag: str):
    
    writeFile(tag, password)

def main():

    init()

    BIG_LETTERS: str = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    SMALL_LETTERS: str = 'abcdefghijklmnopqrstuvwxyz'
    NUMBERS: str = '0123456789'
    SYMBOLS: str = '~!@#$%^&*()[]-_=+\\/;:\'\".,<>{}'
    
    printBanner()
    
    length: int = int(input('\n[!]: Password length: '))
    level: int = int(input('[!]: Level of Obfuscation: '))
    
    if length >= MAX_LENGTH: # Prevent generating like a billion letters?
        length = MAX_LENGTH
    
    formatted: str = BIG_LETTERS + SMALL_LETTERS
    
    if level == 2:
        formatted += NUMBERS
    elif level >= 3:
        formatted += NUMBERS + SYMBOLS
    
    generated_password: str = ""
    
    for i in range(length):
        generated_password += formatted[random.randint(0, (len(formatted)-1))]
    
    print(f'\n* Generated Password: {generated_password}')
    
    saveOption: str = input('\n[?]: Save Password? [Y/N]: ')[0]
    
    if saveOption.lower() == 'y':
        saveTag: str = input('[!]: Input Filename (excluding .txt): ')
        if saveTag is None or saveTag == '':
            saveTag = 'Password'
        savePassword(generated_password, saveTag)
    else:           
        print("\n[!]: Goodbye =(")

if __name__ == "__main__":
    main()
