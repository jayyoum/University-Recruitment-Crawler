#!/usr/bin/env python3
"""
Combine all university results into a single Excel file
"""
import argparse
import json
import logging
import sys
from pathlib import Path
import pandas as pd

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def setup_logging():
    """Setup logging."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def combine_results(input_dir: Path, output_file: Path):
    """
    Combine all JSON result files into a single Excel file.
    
    Args:
        input_dir: Directory containing university JSON files
        output_file: Output Excel file path
    """
    logger = logging.getLogger(__name__)
    
    combined = []
    json_files = list(input_dir.glob("*.json"))
    
    if not json_files:
        logger.warning(f"No JSON files found in {input_dir}")
        return False
    
    logger.info(f"Found {len(json_files)} JSON files")
    
    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    combined.extend(data)
                    logger.info(f"Loaded {len(data)} items from {json_file.name}")
                else:
                    logger.warning(f"Skipping {json_file.name}: not a list")
        except Exception as e:
            logger.error(f"Error reading {json_file}: {e}")
    
    if not combined:
        logger.warning("No data to combine")
        return False
    
    # Convert to DataFrame
    df = pd.DataFrame(combined)
    
    # Ensure output directory exists
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Save to Excel
    try:
        df.to_excel(output_file, index=False, engine='openpyxl')
        logger.info(f"Combined {len(combined)} items into {output_file}")
        return True
    except Exception as e:
        logger.error(f"Error saving Excel file: {e}")
        return False


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Combine university crawl results into Excel"
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default="data/raw",
        help="Directory containing JSON result files"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default="data/combined/university_recruitment.xlsx",
        help="Output Excel file path"
    )
    
    args = parser.parse_args()
    
    setup_logging()
    logger = logging.getLogger(__name__)
    
    input_dir = Path(args.input_dir)
    if not input_dir.exists():
        logger.error(f"Input directory does not exist: {input_dir}")
        return 1
    
    success = combine_results(input_dir, args.output)
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())

