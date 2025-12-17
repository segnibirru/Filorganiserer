# -*- coding: utf-8 -*-
"""
Modul for sletting av gamle filer
Fjerner filer som er eldre enn et gitt antall dager

@av: Segni Birru
@prosjekt: Autmatisert Filhåndteringsverktøy 
"""

import logging
from datetime import datetime, timedelta
from pathlib import Path

def get_file_age_days(filepath):
    """
    Beregner hvor mange dager siden en fil ble sist endret
    
    Args:
        filepath (Path): Full sti til filen
    
    Returns:
        int: Antall dager siden filen ble endret
    """
    # Hent tidspunkt for siste endring
    modified_time = filepath.stat().st_mtime
    modified_date = datetime.fromtimestamp(modified_time)
    
    # Beregn forskjell i dager
    age = datetime.now() - modified_date
    return age.days

def is_file_old(filepath, days):
    """
    Sjekker om en fil er eldre enn et gitt antall dager
    
    Args:
        filepath (Path): Full sti til filen
        days (int): Aldersgrense i dager
    
    Returns:
        bool: True hvis filen er eldre enn grensen
    """
    return get_file_age_days(filepath) > days

def slett_gamle_filer(source, days, dry_run=True):
    """
    Sletter filer som er eldre enn et gitt antall dager
    
    Args:
        source (Path): Mappe å sjekke for gamle filer
        days (int): Slett filer eldre enn dette antall dager
        dry_run (bool): Hvis True, bare vis hva som ville blitt slettet
    """
    source_path = Path(source)
    
    logging.info(f"Starter sletting av filer eldre enn {days} dager fra '{source_path}'")
    
    # Sjekk at mappe eksisterer
    if not source_path.exists():
        logging.warning(f"Mappe '{source_path}' finnes ikke (hopper over sletting)")
        print(f"INFO: Mappe '{source_path}' finnes ikke")
        return
    
    # Tell antall filer
    files_deleted = 0
    files_kept = 0
    total_size_deleted = 0  # Bytes
    
    # Gå gjennom alle filer
    for filepath in source_path.iterdir():
        
        # Hopp over mapper
        if filepath.is_dir():
            continue
        
        # Sjekk filens alder
        try:
            file_age = get_file_age_days(filepath)
            
            if file_age > days:
                # Filen er for gammel - slett den
                file_size = filepath.stat().st_size
                file_size_mb = file_size / (1024 * 1024)
                
                if dry_run:
                    # Test-modus: Vis bare hva som ville skjedd
                    print(f"[DRY RUN] Ville slettet: {filepath.name} ({file_age} dager gammel, {file_size_mb:.2f} MB)")
                    logging.info(f"[DRY RUN] Ville slettet '{filepath.name}' ({file_age} dager)")
                else:
                    # Ekte kjøring: Slett filen
                    filepath.unlink()
                    print(f"Slettet: {filepath.name} ({file_age} dager gammel, {file_size_mb:.2f} MB)")
                    logging.info(f"Slettet '{filepath.name}' ({file_age} dager gammel)")
                    total_size_deleted += file_size
                
                files_deleted += 1
            else:
                # Filen er ny nok - behold den
                files_kept += 1
                
        except Exception as e:
            logging.error(f"Kunne ikke behandle '{filepath.name}': {e}")
            print(f"FEIL ved behandling av {filepath.name}: {e}")
    
    # Oppsummering
    total_size_mb = total_size_deleted / (1024 * 1024)
    print(f"\nOppsummering sletting:")
    print(f"   Filer slettet: {files_deleted}")
    print(f"   Filer beholdt: {files_kept}")
    if not dry_run and files_deleted > 0:
        print(f"   Plass frigjort: {total_size_mb:.2f} MB")
    
    logging.info(f"Sletting fullført: {files_deleted} slettet, {files_kept} beholdt")