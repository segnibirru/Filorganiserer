Filorganiserer

Dette er et Python-script for å organisere, rydde og sikkerhetskopiere filer i henhold til konfigurerbare regler.

Funksjoner

*   Organiserer filer: Flytter filer til mapper basert på filtypen deres (f.eks. bilder, dokumenter, videoer).
*   Rydder filer: Sletter tomme mapper og filer som samsvarer med bestemte mønstre.
*   Sikkerhetskopiering: Oppretter sikkerhetskopier av spesifiserte mapper.
*   Logging: Logger alle filoperasjoner til en loggfil.
*   Konfigurerbar: Tilpass innstillinger for mapper og filtyper i `config.ini`.

Installasjon

1.  Klone repositoriet:
    ```bash
    git clone https://github.com/segnibirru/Filorganiserer.git
    cd ditt-repo
    ```

2.  Installer avhengigheter:
    Dette prosjektet bruker kun standard Python-biblioteker og krever ingen eksterne avhengigheter.

## Bruk

Kjør hovedskriptet fra terminalen:

```bash
python main.py
```

Skriptet vil utføre følgende operasjoner basert på innstillingene i `config.ini`:
1.  Organisere filer i kildemappen.
2.  Rydde opp i den angitte mappen.
3.  Opprette en sikkerhetskopi.

Konfigurasjon

Alle innstillinger administreres i `config.ini`-filen. Her kan du spesifisere:

*   **Mapper:** Stier for kilde-, destinasjons- og backup-mapper.
*   **Filtyper:** Hvilke filtyper som skal flyttes til hvilke mapper (f.eks. `jpg`, `png` til `Bilder`).
*   **Ryddeinnstillinger:** Mønstre for filer som skal slettes.

Filstruktur

*   `main.py`: Hovedskriptet som kjører programmet.
*   `fil_organisator.py`: Inneholder logikken for å organisere filer.
*   `fil_rydder.py`: Inneholder logikken for å rydde opp i filer og mapper.
*   `sikkerhetskopi_behandler.py`: Håndterer opprettelse av sikkerhetskopier.
*   `config.ini`: Konfigurasjonsfil for å tilpasse skriptets oppførsel.
*   `filoperasjoner.log`: Loggfil som registrerer alle handlinger utført av skriptet.
*   `rapporten.md`: En rapport generert av skriptet (antatt funksjon).
*   `test_filer/`: En mappe for testfiler.

Bidra

Bidrag er velkomne! Hvis du vil forbedre dette prosjektet, kan du gjerne forke repositoriet og sende en pull request.

1.  Fork repositoriet.
2.  Opprett en ny branch (`git checkout -b feature/min-nye-funksjon`).
3.  Gjør endringene dine.
4.  Commit endringene dine (`git commit -am 'Legg til ny funksjon'`).
5.  Push til branchen (`git push origin feature/min-nye-funksjon`).
6.  Opprett en ny Pull Request.
