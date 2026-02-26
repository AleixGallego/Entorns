# Botiga: Calculadora de Preus

Aquest projecte és una eina per calcular el preu final de productes en una botiga, aplicant automàticament les regles de negoci actuals.


## Descripció del Projecte

El programa permet introduir un preu base, un tipus de producte i l'edat del client per obtenir el cost final.
Les regles aplicades són:
* **Roba:** S'aplica un descompte del 10%.
* **Electrònica:** S'aplica un recàrrec del 15%.
* **Xec Jove:** Es descompten 5€ si el client és menor de 18 anys.

## Millores de Refactorització (Clean Code)

Eliminació de Magic Numbers: S'han substituït els números (0.9, 1.15) per constants com DESCOMPTE_ROBA per facilitar la lectura i el manteniment.

Extracció de Mètodes: S'ha creat la funció obtenir_factor_preu per separar la lògica dels descomptes del càlcul principal.

Renomenat: Variables com p, t i e ara són preu_base, tipus i edat.

Documentació: S'han afegit Docstrings i comentaris explicatius.

## Com s'executa

Per fer servir el programa, executa la següent comanda a la terminal:

```bash
python botiga.py