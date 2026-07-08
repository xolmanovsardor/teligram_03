import requests
from bs4 import BeautifulSoup
import random

BACKUP_MOVIES = {
    "comedy": [
        {"title": "The Hangover (2009)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Mashhur klassika"},
        {"title": "Superbad (2007)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Yoshlarbop kulgu"},
        {"title": "Step Brothers (2008)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Sevimli va ommabop"},
        {"title": "Home Alone (1990)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Yangi yil klassikasi"},
        {"title": "The Mask (1994)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Jim Kerri shousi"},
        {"title": "Rush Hour (1998)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Jeki Chan va Kris Taker"},
        {"title": "Johnny English (2003)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Mister Bin josuslikda"},
        {"title": "Free Guy (2021)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: O'yin olami haqida"},
        {"title": "Ted (2012)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Tirik ayiqcha sarguzashti"},
        {"title": "Due Date (2010)", "img": "https://vfl.ru", "info": "Janr: Komediya | Holati: Yo'ldagi sarguzashtlar"}
    ],
    "drama": [
        {"title": "The Shawshank Redemption (1994)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: IMDb №1 film"},
        {"title": "The Godfather (1972)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Afsonaviy mafiya"},
        {"title": "Forrest Gump (1994)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Ta'sirli hayotiy yo'l"},
        {"title": "The Green Mile (1999)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Dunyo tan olgan mo'jiza"},
        {"title": "Interstellar (2014)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Kosmos va vaqt sayohati"},
        {"title": "Inception (2010)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Tushlar olami siri"},
        {"title": "Fight Club (1999)", "img": "llhttps://vfl.ru", "info": "Janr: Drama | Holati: Shaxsiyat bo'linishi"},
        {"title": "The Matrix (1999)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Sun'iy intellekt va haqiqat"},
        {"title": "Gladiator (2000)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Rim imperiyasi qahramoni"},
        {"title": "The Pianist (2002)", "img": "https://vfl.ru", "info": "Janr: Drama | Holati: Urush davridagi taqdir"}
    ],
    "action": [
        {"title": "John Wick (2014)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Shiddatli janglar"},
        {"title": "Mad Max: Fury Road (2015)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Sahrodagi poygalar"},
        {"title": "Die Hard (1988)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Bryus Uillis klassikasi"},
        {"title": "The Equalizer (2014)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Denzel Vashington ijrosi"},
        {"title": "Casino Royale (2006)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Jeyms Bond qadri"},
        {"title": "Avengers: Endgame (2019)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Marvel superqahramonlari"},
        {"title": "Terminator 2 (1991)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Shvarsenegger eng zo'r roli"},
        {"title": "Avatar (2009)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Pandora sayyorasi go'zalligi"},
        {"title": "Mission: Impossible (1996)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Tom Kruzning xavfli tryuklari"},
        {"title": "Fast & Furious 5 (2011)", "img": "https://vfl.ru", "info": "Janr: Jangari | Holati: Rio-de-Janeyrodagi poygalar"}
    ]
}

def get_kinogo_movies(genre_name):
    genres = {"comedy": "komedii", "drama": "dramy", "action": "boeviki"}
    slug = genres.get(genre_name, "komedii")
    page = random.randint(1, 10)
    url = f"https://kinogo.biz{slug}/page/{page}/"
    
    try:
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            items = soup.find_all('div', class_='shortstory') or soup.find_all('article', class_='shortstory')
            
            movies_list = []
            for item in items:
                title = item.find('h2').text.strip() if item.find('h2') else "Kino nomi"
                img_tag = item.find('img')
                img = img_tag.get('src') if img_tag else ""
                if img and not img.startswith('http'):
                    img = 'https://kinogo.biz' + img
                info = item.find('div', class_='shortinfo').text.strip() if item.find('div', class_='shortinfo') else "Kinogo tarjima kino"
                
                movies_list.append({"title": title, "img": img, "info": info})
                if len(movies_list) >= 10:
                    break
            
            if len(movies_list) == 10:
                return movies_list

        backup = BACKUP_MOVIES.get(genre_name, [])
        random.shuffle(backup)
        return backup[:10]
        
    except:
        backup = BACKUP_MOVIES.get(genre_name, [])
        random.shuffle(backup)
        return backup[:10]

ABOUT_TEXT = "Bu bot Kinogo saytidan jonli ravishda kinolarni olib beradi! Egasi: Xolmanov Sardor"
