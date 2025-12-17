# -*- coding: utf-8 -*-
"""
Modul for sikkerhetskopiering av filer
Kopierer viktige filer til en backup-mappe

@av: Segni Birru
@prosjekt: Autmatisert Filhåndteringsverktøy 
"""

import os
import shutil
import logging
from datetime import datetime
from pathlib import Path

def lag_backup(source, backup_dest, dry_run=True):
    """
    Lager sikkerhetskopi av alle filer fra en kildemappe
    
    Args:
        source (str): Mappe å ta backup av
        backup_dest (str): Destinasjonsmappe for backup
        dry_run (bool): Hvis True, bare vis hva som ville skjedd
    """
    source_path = Path(source)
    backup_dest_path = Path(backup_dest)
    
    logging.info(f"Starter backup fra '{source_path}' til '{backup_dest_path}'")
    
    # Sjekk at kildemappe eksisterer
    if not source_path.exists():
        logging.warning(f"Kildemappe '{source_path}' finnes ikke (hopper over backup)")
        print(f"INFO: Kildemappe '{source_path}' finnes ikke - ingen backup å ta")
        return
    
    # Lag backup-mappe med tidsstempel
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_folder = backup_dest_path / f"backup_{timestamp}"
    
    # Tell filer og størrelse
    files_backed_up = 0
    total_size = 0
    
    if dry_run:
        # Test-modus: Bare tell og vis
        print(f"[DRY RUN] Ville opprettet backup-mappe: {backup_folder}")
        logging.info(f"[DRY RUN] Ville opprettet '{backup_folder}'")
        
        # Gå gjennom kildemappe rekursivt (inkludert undermapper)
        for root, dirs, files in os.walk(source_path):
            for filename in files:
                filepath = Path(root) / filename
                try:
                    file_size = filepath.stat().st_size
                    file_size_mb = file_size / (1024 * 1024)
                    
                    # Beregn relativ sti
                    rel_path = filepath.relative_to(source_path)
                    
                    print(f"[DRY RUN] Ville kopiert: {rel_path} ({file_size_mb:.2f} MB)")
                    logging.info(f"[DRY RUN] Ville kopiert '{rel_path}'")
                    
                    files_backed_up += 1
                    total_size += file_size
                except Exception as e:
                    logging.error(f"Kunne ikke lese '{filename}': {e}")
    else:
        # Ekte kjøring: Kopier filer
        try:
            # Opprett backup-mappe
            backup_folder.mkdir(parents=True, exist_ok=True)
            print(f"Oppretter backup-mappe: {backup_folder}")
            logging.info(f"Opprettet backup-mappe '{backup_folder}'")
            
            # Kopier hele mappestrukturen
            for root, dirs, files in os.walk(source_path):
                for filename in files:
                    filepath = Path(root) / filename
                    
                    try:
                        # Beregn relativ sti og destinasjon
                        rel_path = filepath.relative_to(source_path)
                        dest_path = backup_folder / rel_path
                        
                        # Opprett undermapper hvis nødvendig
                        dest_path.parent.mkdir(parents=True, exist_ok=True)
                        
                        # Kopier filen
                        shutil.copy2(filepath, dest_path)  # copy2 bevarer metadata
                        
                        file_size = filepath.stat().st_size
                        file_size_mb = file_size / (1024 * 1024)
                        
                        print(f"Kopiert: {rel_path} ({file_size_mb:.2f} MB)")
                        logging.info(f"Kopiert '{rel_path}' til backup")
                        
                        files_backed_up += 1
                        total_size += file_size
                        
                    except Exception as e:
                        logging.error(f"Kunne ikke kopiere '{filename}': {e}")
                        print(f"FEIL ved kopiering av {filename}: {e}")
            
        except Exception as e:
            logging.error(f"Kunne ikke opprette backup-mappe: {e}")
            print(f"FEIL ved oppretting av backup-mappe: {e}")
            return
    
    # Oppsummering
    total_size_mb = total_size / (1024 * 1024)
    print(f"\nOppsummering backup:")
    print(f"   Filer sikkerhetskopiert: {files_backed_up}")
    print(f"   Total størrelse: {total_size_mb:.2f} MB")
    if not dry_run:
        print(f"   Backup-plassering: {backup_folder}")
    
    logging.info(f"Backup fullført: {files_backed_up} filer, {total_size_mb:.2f} MB")