# -*- coding: utf-8 -*-
"""
Modul for sortering av filer basert på filtype
Flytter filer til egne mapper basert på filendelse

@av: Segni Birru
@prosjekt: Autmatisert Filhåndteringsverktøy 
"""

import shutil
import logging
from pathlib import Path

def get_file_category(filename, categories):
    """
    Finner hvilken kategori en fil tilhører basert på filendelse
    
    Args:
        filename (str): Filnavnet som skal sjekkes
        categories (dict): Dictionary med kategorier og filendelser
    
    Returns:
        str: Kategorinavn, eller 'Andre' hvis ingen match
    """
    file_ext = Path(filename).suffix.lower()
    
    for category, extensions in categories.items():
        if file_ext in extensions:
            return category
    
    return 'Andre'  # Hvis filtypen ikke matcher noen kategori

def sorter_filer(source, destination_base, categories, dry_run=True):
    """
    Sorterer filer fra en kildemappe til kategoriserte mapper
    
    Args:
        source (Path): Kildemappe å sortere fra
        destination_base (str): Basismappe for sorterte filer
        categories (dict): Filtype-kategorier
        dry_run (bool): Hvis True, bare vis hva som ville skjedd
    """
    source_path = Path(source)
    dest_base_path = Path(destination_base)
    
    logging.info(f"Starter filsortering fra '{source_path}'")
    
    # Sjekk at kildemappe eksisterer
    if not source_path.exists():
        logging.error(f"Kildemappe '{source_path}' finnes ikke!")
        print(f"FEIL: Kildemappe '{source_path}' finnes ikke!")
        return
    
    # Tell antall filer som behandles
    files_moved = 0
    files_skipped = 0
    
    # Gå gjennom alle filer i kildemappen
    for filepath in source_path.iterdir():
        
        # Hopp over mapper
        if filepath.is_dir():
            continue
        
        # Finn kategori for filen
        category = get_file_category(filepath.name, categories)
        
        # Lag destinasjonsmappe
        dest_folder = dest_base_path / category
        dest_path = dest_folder / filepath.name
        
        # Sjekk om fil allerede eksisterer på destinasjonen
        if dest_path.exists():
            logging.warning(f"Fil eksisterer allerede: {filepath.name} (hopper over)")
            print(f"Eksisterer allerede: {filepath.name}")
            files_skipped += 1
            continue
        
        if dry_run:
            # Test-modus: Vis bare hva som ville skjedd
            print(f"[DRY RUN] Ville flyttet: {filepath.name} → {category}/")
            logging.info(f"[DRY RUN] Ville flyttet '{filepath.name}' til '{category}/'")
        else:
            # Ekte kjøring: Flytt filen
            try:
                # Opprett destinasjonsmappe hvis den ikke finnes
                dest_folder.mkdir(parents=True, exist_ok=True)
                
                # Flytt filen
                shutil.move(str(filepath), str(dest_path))
                
                print(f"Flyttet: {filepath.name} → {category}/")
                logging.info(f"Flyttet '{filepath.name}' til '{category}/'")
                files_moved += 1
                
            except Exception as e:
                logging.error(f"Kunne ikke flytte '{filepath.name}': {e}")
                print(f"FEIL ved flytting av {filepath.name}: {e}")
    
    # Oppsummering
    print(f"\nOppsummering sortering:")
    print(f"   Filer flyttet: {files_moved}")
    print(f"   Filer hoppet over: {files_skipped}")
    
    logging.info(f"Sortering fullført: {files_moved} flyttet, {files_skipped} hoppet over")