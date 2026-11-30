# Meme Generator

Preprosta spletna aplikacija za ustvarjanje memov. Nalozis sliko, vneses zgornje in spodnje besedilo ter kliknes "Ustvari meme"

Aplikacija je napisana v Pythonu. 
- Flask sprejme sliko in besedilo, 
- Pillow narise besedilo na sliko, 
- nato pa Flask vrne koncni PNG v brskalnik.

## Zagon z Dockerom

V mapi projekta zazeni:

docker build -t meme-generator .
docker run --rm -p 5000:5000 meme-generator

V brskalniku odpres http://localhost:5000

V drugem terminalu lahko z ukazom "docker ps" preveris, ali vsebnik tece. Za ustavitev pritisni `Ctrl+C` v terminalu, kjer si zagnal aplikacijo.