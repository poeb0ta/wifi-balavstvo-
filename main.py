import subprocess

def extract_wifi_passwords():
    profiles_data = subprocess.check_output('netsh wlan show profiles').decode('CP866').split('\n')

    profiles = [i.split(':')[1].strip() for i in profiles_data if 'Все профили пользователей' in i]
    print(profiles)

    for profile in profiles:
        profile_info = subprocess.check_output(f'netsh wlan show profile {profile} key=clear').decode('CP866').split('\n')
        try:
            password = [i.split(':')[1].strip() for i in profile_info if 'Содержимое ключа' in i]
        except:
            password = None
        print(password)


extract_wifi_passwords()
input("")