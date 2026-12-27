# Boty odpowiadające na Bluesky

<p align="left">
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-blue?style=flat-square" alt="English"></a>
  <a href="README_SV.md"><img src="https://img.shields.io/badge/Språk-Svenska-blue?style=flat-square" alt="Svenska"></a>
  <a href="README_DE.md"><img src="https://img.shields.io/badge/Sprache-Deutsch-blue?style=flat-square" alt="Deutsch"></a>
</p>

## Przegląd
Powyższe repozytorium zawiera całość kodu dla:
- Whimsy Miku Bot (whimsy.pikachannel.xyz)
- Evil Teto Bot (evil.pikachannel.xyz)

---

## Tabela treści
- [Przegląd](#przegląd)
- [Boty!](#boty)
  - [Obecna funkcjonalność](#obecna-funkcjonalność)
  - [Poradnik użycia](#poradnik-użycia)
  - [System filtrowania treści](#system-filtrowania-treści)
    - [System filtrów](#system-filtrów)
    - [Usuwanie postów](#usuwanie-postów)
  - [Ustawienia](#ustawienia)
    - [Synchronizacja ustawień](#synchronizacja-ustawień)
    - [Własny nick](#własny-nick)
    - [Prawdopodobieństwo postów](#prawdopodobieństwo-postów)
    - [Odstęp między postami](#odstęp-między-postami)
    - [Pomiń posty](#pomiń-posty)
    - [Język](#język)
- [Polityka prywatności](#polityka-prywatności)
  - [Zbieranie, wykorzystanie, przechowywanie i bezpieczeństwo danych](#zbieranie-wykorzystanie-przechowywanie-i-bezpieczeństwo-danych)
  - [Usunięcie danych](#usunięcie-danych)
- [Licencja](#licencja)

--- 

## Boty!
Whimsy Miku (Śmieszna Miku) odpowiada na twoje posty pozytywnymi hasłami!

Evil Teto (Zła Teto) odpowiada na twoje posty zabawnymi, wrednymi hasłami!

### Obecna funkcjonalność
1. **Losowo wybrane dostępne hasła**, w tym:
   - wsparcie dla wielu języków,
   - odpowiedzi zawierające imię użytkownika.
2. **System filtrowania treści**, w tym:
   - system filtrowania postów,
   - umożliwienie użytkownikom usunięcia odpowiedzi pod ich postami, odpisując pod nimi "delete".
3. **Własne nicki**: Użytkownicy mogą ustawić własne nicki zamiast ich domyślnych nazw wyświetlanych przez Bluesky.
4. **Prawdopodobieństwo postów**: Użytkownicy mogą zmienić szansę na utworzenie odpowiedzi pod ich postami.
5. **Odstęp między postami**: Użytkownicy mogą zmienić ilość czasu między umieszczeniem osobnych odpowiedzi pod ich postami. Wobec wszystkich postów obowiązuje przerwa trwająca co najmniej 60 sekund.
6. **Pomiń posty**: Użytkownicy mogą zmienić liczbę postów między umieszczeniem osobnych odpowiedzi pod nimi.
7. **Słowo dnia**: Evil Teto będzie codziennie publikowała losowe słowo.
8. **Wybór języka**: Użytkownicy mogą ustawić ich wybrany język dla odpowiedzi bota, obecnie obejmując:
   - angielski (EN)
   - szwedzki (SV)
   - niemiecki (DE)
   - polski (PL)

### Poradnik użycia
1. Zaobserwuj bota na Bluesky
   - Jeżeli odobserwujesz lub zablokujesz bota, może zająć do 5 minut, aby uległo to zarejestrowaniu, a odpowiedzi zaprzestały.

### System filtrowania treści

#### System filtrów
System ten pomija odpowiedzi, kiedy którykolwiek z kolejnych warunków zostanie spełniony:

**Kontrola treści postu:**
1. Wykrywa, czy post zawiera zpredefiniowane słowa klucze,
2. Wykrywa, czy post zawiera link lub stronę zamiesczoną,
3. Dokonuje analizy sentymentów na poście użytkownika i determinuje, czy są negatywne.

**Kontrola na poziomie konta:**
1. Sprawdza, czy konto użytkownika zostało oflagowane przez moderację Bluesky.

**Kontrola poza treścią:**
1. Wykrywa etykiety postu Bluesky, łącznie z:
   - etykietami samodzielnie nałożone,
   - etykietami moderacji Bluesky.

#### Usuwanie postów
1. Znajdź odpowiedź pod jednym ze swoich postów.
2. Odpowiedz pod nim słowem "delete", a zostanie natychmiastowo usunięty.

### Ustawienia
Możesz skonfigurować ustawienia botów! Zmieniasz je, wysyłając jedną z odpowiednich komend w wiadomościach prywatnych botów, które opisane są poniżej. 

Bot sprawdza komendy co 5 minut. Możesz wysłać do 10 komend per check, a one zostaną przeprocesowane w kolejności otrzymania.

Aby zobaczyć wszystkie ustawienia:
1. Wyślij botowi wiadomość prywatną w formacie:
   - `!settings`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Synchronizacja ustawień
1. Wyślij botowi wiadomość prywatną w formacie:
   - **Zsynchronizuj ustawienia obecnego bota z innym botem:** `!sync <@adres_innego_bota>`
   - **Zsynchronizuj ustawienia pozostałych botów z tym obecnym:** `!sync <@adres_obecngo_bota>`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Własny nick
1. Wyślij botowi wiadomość prywatną w formacie:
   - **Ustaw nicka:** `!nickname <nick>` (twój nick może mieć maksymalnie 20 znaków)
   - **Resetuj nicki:** `!nickname`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Prawdopodobieństwo postów
1. Wyślij botowi wiadomość prywatną w formacie:
  - **Ustaw szansę:** `!chance <szansa>` (musi być liczbą między 0 i 100)
  - **Resetuj szansę:** `!chance`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Odstęp między postami
1. Wyślij botowi wiadomość prywatną w formacie:
  - **Ustaw odstęp stały:** `!interval <odstęp>` (musi być liczbą między 60 i 3600)
  - **Ustaw odstęp zmienny:** `!interval <dolna_granica-górna_granica>` (obie liczby muszą znajdować się w przedziale między 60 i 3600)
  - **Resetuj odstęp:** `!interval`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Pomiń posty
1. Wyślij botowi wiadomość prywatną w formacie:
   - **Ustaw odstęp stały:** `!skip <odstęp>` (musi być liczbą całkowitą między 0 i 50)
   - **Ustaw odstęp zmienny:** `!skip <dolna_granica-górna_granica>` (obie liczby muszą być całkowite i w przedziale między 0 i 50)
   - **Resetuj odstęp:** `!skip`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

#### Język
1. Wyślij botowi wiadomość prywatną w formacie:
   - **Ustaw język:** `!language <język>` (np. `!language sv` lub `!language english`)
   - **Resetuj język:** `!language`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

## Polityka prywatności

### Zbieranie, wykorzystanie, przechowywanie i bezpieczeństwo danych
Boty zbierają i korzystają z poniższych danych:

**Posty obserwujących:**  
  - Treść i metadane postów pochodzących z kont obserwujących bota.  
  - Informacje o postach **nigdy nie są przechowywane permanentnie** i przetrzymywane są wyłącznie tymczasowo w pamięci podręcznej bota.

**Metadane użytkownika:**  
  - Informacje dostępne publicznie, jak np. nazwy użytkownika oraz detale profilowe.  
  - Jedyną informacją przechowywaną jest DID użytkownika (forma identyfikatora użytkowników na Bluesky).

**Ustawnienia użytkownika:**  
  - Ustawnienia skonfigurowane przez użytkownika, jak np. nicki.
  - Informacja o nich przechowywana jest **razem z DID**.

**Ochrona i użycie:**  
- Żadne z danych nie są dzielone z osobami trzecimi.  
- Żadne z danych nie są wykorzystywane przez modele AI.

### Usunięcie danych
Jeżeli życzysz o usunięcie danych z bota, są dwie opcje:

**Usunięcie automatyczne:**  
1. Wyślij botowi wiadomość prywatną w formacie:
   - **Usunięcie indywidualnie dla bota:** `!delete`
   - **Usunięcie globalnie:** `!delete all`
2. Poczekaj, aż bot odpowie.
   - Odpowiedzi mogą zająć do 5 minut.

**Usunięcie ręczne:**  
  1. Skontaktuj się z Pikachannel przez:  
     - Bluesky: [pikachannel.xyz](https://bsky.app/profile/pikachannel.xyz)  
     - Email: pikachannel.dev@gmail.com  
  2. Poczekaj na potwierdzenie, że twoje dane zostały usunięte z pamięci bota.

## Licencja
Repozytorium zawiera otwarty kod źródłowy i zostało wydane za pomocą licencji MIT.

O szczegóły zajrzyj do [LICENSE](LICENSE) (po angielsku).
