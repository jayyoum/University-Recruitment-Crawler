#!/usr/bin/env python3
"""
Helper script to archive old code structure
"""
import shutil
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def archive_old_structure():
    """Move old code structure to archive directory."""
    base_dir = Path(__file__).parent.parent
    old_dir = base_dir / "1_채용공고크롤링"
    archive_dir = base_dir / "archive" / "legacy"
    
    if not old_dir.exists():
        logger.warning(f"Old directory not found: {old_dir}")
        return
    
    # Create archive directory
    archive_dir.mkdir(parents=True, exist_ok=True)
    
    # Move old directory
    if archive_dir.exists() and (archive_dir / old_dir.name).exists():
        logger.warning(f"Archive already exists: {archive_dir / old_dir.name}")
        return
    
    logger.info(f"Archiving {old_dir} to {archive_dir}")
    shutil.move(str(old_dir), str(archive_dir / old_dir.name))
    logger.info("Archive complete")
    
    # Also archive old root files
    old_files = ["combine.py", "scheduler.py", "university_recruitment.xlsx"]
    for old_file in old_files:
        old_path = base_dir / old_file
        if old_path.exists():
            logger.info(f"Archiving {old_file}")
            shutil.move(str(old_path), str(archive_dir / old_file))


if __name__ == "__main__":
    archive_old_structure()

