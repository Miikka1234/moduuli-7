#Kirjoita ohjelma, joka kysyy käyttäjältä kuukauden numeron,
# jonka jälkeen ohjelma tulostaa sitä vastaavan vuodenajan
# (kevät, kesä, syksy, talvi). Tallenna ohjelmassasi kuukausia vastaavat vuodenajat merkkijonoina monikkotietorakenteeseen.
# Määritellään kukin vuodenaika kolmen kuukauden mittaiseksi siten, että joulukuu on ensimmäinen talvikuukausi.
Talvi = (12, 1, 2)
Kevät = (3, 4, 5)
Kesä = (6, 7, 8)
Syksy = (9, 10, 11)


kk = int(input("Anna kuukauden numero: "))
if kk in Talvi:
    print("Talvi")
elif kk in Kevät:
    print("Kevät")
elif kk in Kesä:
    print("Kesä")
elif kk in Syksy:
    print("Syksy")




