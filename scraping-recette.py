import requests
from bs4 import BeautifulSoup

url = "https://codeavecjonathan.com/scraping/recette_js/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

def get_text_if_none (e):
    if e:
        return e.text.strip()
    return None 

response = requests.get(url,headers = HEADERS)


# FORCER manuellement l'encodage correct
response.encoding = 'utf-8'  # Très important ici

if response.status_code == 200:
    html = response.text

    with open("recette.html", "w", encoding="utf-8") as f:
        f.write(html)
    f.close()

    print("Fichier enregistré avec succès")

    soup = BeautifulSoup(html, 'html5lib')

    titre = soup.find("h1").text
    print (titre)

    description = get_text_if_none (soup.find_("p", class_="description2"))
    print(description)

    #ingrédients
    div_ingredients = soup.find("div", class_="ingredients")
    e_ingredients =div_ingredients.find_all("p")
    for e_ingredient in e_ingredients:
        print( "INGREDIENT", e_ingredient) 

    #etapes
    div_preparation = soup.find("div", class_ = "preparation")
    e_preparations = div_preparation.find_all ("td", class_="prepation_etape") 
    for e_preparation in e_preparations :
        print ("Preparation", e_preparation)

else:
    print("ERREUR", response.status_code)

print("fin")
