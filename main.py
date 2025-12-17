# -*- coding: utf-8 -*-
"""
#hovedskript 
Created on Thu des 10 22:35:15 2025

@av: Segni Birru
@prosjekt: Autmatisert Filhåndteringsverktøy 
"""

import logging
from datetime import datetime
import configparser
from pathlib import Path

# HER MØTES FILENE! Import funksjoner fra de andre filene
from fil_organisator import sorter_filer
from fil_rydder import slett_gamle_filer
from sikkerhetskopi_behandler import lag_backup

# ==================== LAST KONFIGURASJON ====================

def load_config(filename="config.ini"):
    """Laster innstillinger fra en .ini-fil"""
    config = configparser.ConfigParser()
    
    config_path = Path(filename)
    if not config_path.exists():
        raise FileNotFoundError(f"Konfigurasjonsfilen '{filename}' ble ikke funnet.")
    
    config.read(config_path, encoding='utf-8')
    
    # Hent generelle innstillinger
    dry_run = config.getboolean('General', 'DryRun')
    
    # Hent mapper
    source_folder = config.get('Folders', 'SourceFolder')
    destination_base = config.get('Folders', 'DestinationBase')
    backup_folder = config.get('Folders', 'BackupFolder')
    
    # Hent regler
    delete_after_days = config.getint('Rules', 'DeleteAfterDays')
    
    # Hent filkategorier
    file_categories = {}
    for category, extensions in config.items('FileCategories'):
        file_categories[category.capitalize()] = [ext.strip() for ext in extensions.split(',')]
        
    return {
        "dry_run": dry_run,
        "source_folder": source_folder,
        "destination_base": destination_base,
        "backup_folder": backup_folder,
        "delete_after_days": delete_after_days,
        "file_categories": file_categories,
    }

# ==================== LOGGING OPPSETT ====================

def setup_logging():
    """Setter opp logging til fil"""
    logging.basicConfig(
        filename='filoperasjoner.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        encoding='utf-8'
    )
    
    # Legg også til konsoll-output
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    formatter = logging.Formatter('%(levelname)s - %(message)s')
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)

# ==================== HOVEDPROGRAM ====================

def main():
    """Hovedfunksjon som kjører alle operasjoner"""
    
    # Sett opp logging
    setup_logging()
    
    try:
        # Last innstillinger fra config.ini
        config = load_config()
        
        # Vis oppstartmelding
        print("=" * 60)
        print("       AUTOMATISK FILHÅNDTERING - STARTER")
        print("=" * 60)
        print(f"Tidspunkt: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Modus: {'DRY RUN (Test-modus)' if config['dry_run'] else 'LIVE MODUS'}")
        print(f"Kildemappe: {config['source_folder']}")
        print("=" * 60)
        
        logging.info("=" * 60)
        logging.info("FILHÅNDTERING STARTET")
        logging.info(f"Modus: {'DRY RUN' if config['dry_run'] else 'LIVE'}")
        logging.info("=" * 60)
        
        # Sjekk at kildemappe eksisterer
        source_path = Path(config['source_folder'])
        if not source_path.exists():
            print(f"\nFEIL: Mappen '{source_path}' finnes ikke!")
            print(f"Opprett mappen først eller endre SOURCE_FOLDER i koden.")
            logging.error(f"Kildemappe '{source_path}' finnes ikke!")
            return

        # ==================== 1. SORTER FILER ====================
        print("\n[1/3] SORTERER FILER...")
        print("-" * 60)
        sorter_filer(   
            source=source_path,
            destination_base=config['destination_base'],
            categories=config['file_categories'],
            dry_run=config['dry_run']
        )
        
        # ==================== 2. SLETT GAMLE FILER ====================
        print("\n[2/3] SLETTER GAMLE FILER...")
        print("-" * 60)
        slett_gamle_filer(
            source=source_path,
            days=config['delete_after_days'],
            dry_run=config['dry_run']
        )
        
        # ==================== 3. LAG BACKUP ====================
        print("\n[3/3] LAGER BACKUP...")
        print("-" * 60)
        lag_backup(
            source=config['destination_base'],
            backup_dest=config['backup_folder'],
            dry_run=config['dry_run']
        )
        
        # ==================== FERDIG ====================
        print("\n" + "=" * 60)
        print("FILHÅNDTERING FULLFØRT!")
        print("=" * 60)
        print(f"Sjekk 'filoperasjoner.log' for detaljer")
        
        if config['dry_run']:
            print("\nTIPS: Sett 'DryRun = false' i config.ini for å kjøre på ordentlig")
        
        logging.info("=" * 60)
        logging.info("FILHÅNDTERING FULLFØRT")
        logging.info("=" * 60)
        
    except (FileNotFoundError, configparser.Error) as e:
        print(f"\nKONFIGURASJONSFEIL: {e}")
        logging.error(f"Konfigurasjonsfeil: {e}")
    except Exception as e:
        print(f"\nKRITISK FEIL: {e}")
        logging.error(f"Kritisk feil: {e}", exc_info=True)

# ==================== START PROGRAMMET ====================

if __name__ == "__main__":
    main()